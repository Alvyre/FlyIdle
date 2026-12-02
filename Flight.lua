-- FlyIdle, Copyright (C) 2026 Romain
-- This program is free software: you can redistribute it and/or modify it under the terms of
-- the GNU General Public License as published by the Free Software Foundation, either version 3
-- of the License, or (at your option) any later version. It comes WITHOUT ANY WARRANTY.
-- See the LICENSE file.

-- FlyIdle: taxi flight detection, timer and duration estimate.
--
-- The estimation logic (learned time per route = median of the last 5 flights, reverse route,
-- sum of the legs, otherwise straight-line distance x learned speed) and the detection
-- (PLAYER_CONTROL_LOST then UnitOnTaxi checked several times) are taken and simplified from
-- the Frequent Flyer 1.5 addon.
--   Frequent Flyer, Copyright (c) 2026 ForeverAppalachia, MIT license.
--   Full license text: LICENSE-FrequentFlyer.txt
--
-- The default duration table (DefaultTimes.lua) and the "Frequent Flier" perk factor
-- (Flight.SpeedFactor) come from the InFlight addon. Like InFlight, FlyIdle stores durations
-- without speed bonus and applies the character's factor when displaying.
--   InFlight, Copyright (c) 2009-2024 TotalPackage, 2022 Deranjata, 2025-2026 LudiusMaximus,
--   MIT license. Full license text: LICENSE-InFlight.txt

local ADDON, NS = ...
local L = NS.L

local Flight = NS.RegisterModule({})
NS.Flight = Flight

Flight.DEFAULT_RATE = 0.0425              -- s/yard before any learned flight (FrequentFlyer: Stormwind > Sentinel Hill, 80 s / 1880 yd)
Flight.RECENT_MAX = 5                     -- flights kept per route; we take the median
Flight.MIN_SECS, Flight.MAX_SECS = 10, 1800
Flight.TAXI_CHECKS = { 0, 0.5, 1, 2, 3 }  -- the "taxi" flag arrives 0.5 s or more after control is lost
Flight.LAND_CHECKS = { 0.25, 0.5, 1 }
Flight.PENDING_TIMEOUT = 10

Flight.state = "idle"                     -- "idle" | "pending" | "flying"

local pending, slots, currentKey
local checkToken, ticker, offTaxiTicks = 0, nil, 0
local testTimer

---------------------------------------------------------------------------
-- Flight map: node keys and world positions
---------------------------------------------------------------------------
local CONTINENT_TYPE = Enum and Enum.UIMapType and Enum.UIMapType.Continent or 2

local function ContinentOf(mapID)
	for _ = 1, 10 do
		local info = mapID and C_Map.GetMapInfo(mapID)
		if not info then return nil end
		if info.mapType == CONTINENT_TYPE then return info.mapID end
		mapID = info.parentMapID
	end
end

local function NodeKey(nodeID, continent, name)
	if nodeID then return string.format("n%d", nodeID) end
	return string.format("x:%s:%s", tostring(continent), tostring(name))
end

local function WorldPos(continent, pos)
	if not (continent and pos and pos.x) then return nil end
	local _, world = C_Map.GetWorldPosFromMapPos(continent, CreateVector2D(pos.x, pos.y))
	if world and world.x then return world.x, world.y end
end

-- Zone (uiMapID of Zone type) under a position of the continent map, or nil.
local ZONE_TYPE = Enum and Enum.UIMapType and Enum.UIMapType.Zone or 3
local function ZoneAt(continent, pos)
	if not (continent and pos and pos.x and C_Map.GetMapInfoAtPosition) then return nil end
	local info = C_Map.GetMapInfoAtPosition(continent, pos.x, pos.y)
	for _ = 1, 10 do
		if not info then return nil end
		if info.mapType == ZONE_TYPE then return info.mapID end
		if info.mapType < ZONE_TYPE then return nil end
		info = info.parentMapID and C_Map.GetMapInfo(info.parentMapID)
	end
end

-- Snapshot of the open flight map: one record per slot.
local function Snapshot()
	local continent = ContinentOf(C_Map.GetBestMapForUnit("player"))
	local byIndex = {}
	local all = continent and C_TaxiMap and C_TaxiMap.GetAllTaxiNodes and C_TaxiMap.GetAllTaxiNodes(continent)
	if type(all) == "table" then
		for _, info in ipairs(all) do
			if info.slotIndex then byIndex[info.slotIndex] = info end
		end
	end
	slots, currentKey = {}, nil
	for i = 1, NumTaxiNodes() do
		local name = TaxiNodeName(i)
		local info = byIndex[i]
		local nodeID, pos
		if info and info.name == name then nodeID, pos = info.nodeID, info.position end
		local wx, wy = WorldPos(continent, pos)
		local slot = { key = NodeKey(nodeID, continent, name), name = name, type = TaxiNodeGetType(i), wx = wx, wy = wy,
			zone = ZoneAt(continent, pos) }
		slots[i] = slot
		if slot.type == "CURRENT" then currentKey = slot.key end
	end
	NS.Debug("map: %d slots, start %s", #slots, tostring(currentKey))
end

local function Dist(a, b)
	return math.sqrt((a.wx - b.wx) ^ 2 + (a.wy - b.wy) ^ 2)
end

-- Legs of the route to a slot: { { src, dst, yards }, ... }
local function Legs(slot)
	if not slots or not GetNumRoutes then return nil end
	local hops = GetNumRoutes(slot)
	if not hops or hops < 1 then return nil end
	local legs = {}
	for hop = 1, hops do
		local a = slots[TaxiGetNodeSlot(slot, hop, true)]
		local b = slots[TaxiGetNodeSlot(slot, hop, false)]
		if not (a and b) then return nil end
		legs[hop] = { src = a.key, dst = b.key, yards = (a.wx and b.wx) and Dist(a, b) or nil }
	end
	return legs
end

local function HopYards(legs)
	if not legs then return nil end
	local total = 0
	for _, leg in ipairs(legs) do
		if not leg.yards then return nil end
		total = total + leg.yards
	end
	return total
end

---------------------------------------------------------------------------
-- Estimate
---------------------------------------------------------------------------
local function RouteKey(src, dst)
	return string.format("%s>%s", tostring(src), tostring(dst))
end

local function Median(list)
	local t = {}
	for i, v in ipairs(list) do t[i] = v end
	table.sort(t)
	local n = #t
	if n == 0 then return 0 end
	if n % 2 == 1 then return t[(n + 1) / 2] end
	return (t[n / 2] + t[n / 2 + 1]) / 2
end

function Flight.Rate()
	local sp = NS.db.speed
	if sp.hopYards > 0 and sp.secs > 0 then return sp.secs / sp.hopYards end
	return Flight.DEFAULT_RATE
end

---------------------------------------------------------------------------
-- WoW Forever "Frequent Flier" perk (taken from InFlight, MIT): node 110300 of the
-- Legacy Adventure tree (spell 1225490), flights 20% faster. Bought per character.
---------------------------------------------------------------------------
Flight.FREQUENT_FLIER_NODE = 110300

function Flight.SpeedFactor()
	local legacy = Constants and Constants.LegacyConsts
	if not (legacy and legacy.LEGACY_TREE_ADVENTURE_ID and C_Traits) then return 1 end
	local ok, active = pcall(function()
		local configID = C_Traits.GetConfigIDByTreeID(legacy.LEGACY_TREE_ADVENTURE_ID)
		local node = configID and C_Traits.GetNodeInfo(configID, Flight.FREQUENT_FLIER_NODE)
		return node and node.activeRank and node.activeRank > 0
	end)
	if ok and active then return 1 / 1.2 end
	return 1
end

-- All durations below are "base" durations, without speed bonus.
local function Learned(src, dst)
	local r = src and dst and NS.db.routes[RouteKey(src, dst)]
	if r and (r.samples or 0) >= 1 and (r.avg or 0) > 0 then return r.avg end
end

-- Duration from the InFlight table, for "n<nodeID>" keys.
local function TableTime(src, dst)
	local a = type(src) == "string" and tonumber(src:match("^n(%d+)$"))
	local b = type(dst) == "string" and tonumber(dst:match("^n(%d+)$"))
	local faction = UnitFactionGroup("player")
	local times = a and b and NS.DEFAULT_TIMES and NS.DEFAULT_TIMES[faction]
	local t = times and times[a] and times[a][b]
	if t and t > 0 then return t end
end

-- Your own flights first, then the table.
local function Known(src, dst)
	local t = Learned(src, dst)
	if t then return t, "learned" end
	t = TableTime(src, dst)
	if t then return t, "table" end
end

-- Base duration: returns seconds, source ("learned" | "table" | "reverse" | "legs" | "distance"), or nil.
function Flight.ExpectedBase(src, dst, hopYards, legs)
	local secs, how = Known(src, dst)
	if secs then return secs, how end
	secs = Known(dst, src)
	if secs then return secs, "reverse" end
	if legs and #legs > 1 then
		local total, known = 0, 0
		for _, leg in ipairs(legs) do
			local t = Known(leg.src, leg.dst) or Known(leg.dst, leg.src)
			if t then
				known = known + 1
			elseif leg.yards then
				t = leg.yards * Flight.Rate()
			else
				total = nil
				break
			end
			total = total + t
		end
		if total and known > 0 then return total, "legs" end
	end
	if hopYards and hopYards > 0 then return hopYards * Flight.Rate(), "distance" end
end

-- Expected duration for this character (speed bonus included).
function Flight.Expected(src, dst, hopYards, legs, factor)
	local base, how = Flight.ExpectedBase(src, dst, hopYards, legs)
	if base then return base * (factor or Flight.SpeedFactor()), how end
end

local function Learn(live, measured)
	local secs = measured / (live.factor or 1)   -- durations are learned without speed bonus
	local key = RouteKey(live.src, live.dst)
	local r = NS.db.routes[key] or { samples = 0, avg = 0, recent = {} }
	NS.db.routes[key] = r
	-- A flight far off the learned time (less than half or more than double) is set aside.
	-- If the next flight repeats it (within 10%), the route changed: start over from it.
	if r.samples >= 2 and r.avg > 0 and (secs < 0.5 * r.avg or secs > 2 * r.avg) then
		if r.odd and math.abs(secs - r.odd) <= 0.1 * r.odd then
			r.recent, r.odd = { r.odd }, nil
		else
			r.odd = secs
			NS.Debug("flight of %.1f s set aside (learned: %.1f s)", secs, r.avg)
			return
		end
	end
	r.odd = nil
	r.recent[#r.recent + 1] = math.floor(secs * 10 + 0.5) / 10
	while #r.recent > Flight.RECENT_MAX do table.remove(r.recent, 1) end
	r.avg, r.samples = Median(r.recent), r.samples + 1
	if live.hopYards and live.hopYards > 0 then
		NS.db.speed.secs = NS.db.speed.secs + secs
		NS.db.speed.hopYards = NS.db.speed.hopYards + live.hopYards
	end
	NS.Debug("learned: %s = %.1f s (%d flights), speed %.4f s/yd", key, r.avg, r.samples, Flight.Rate())
end

---------------------------------------------------------------------------
-- Elapsed / remaining time (read by the animation every frame)
---------------------------------------------------------------------------
function Flight.Elapsed()
	local live = NS.db.live
	if not live then return 0 end
	if live.startAt and not live.resumed then return GetTime() - live.startAt end
	return time() - live.wallStart
end

-- Returns remaining, expected, source. remaining = nil when there is no estimate.
function Flight.Remaining()
	local live = NS.db.live
	if not live or not live.expected then return nil end
	return math.max(0, live.expected - Flight.Elapsed()), live.expected, live.how
end

---------------------------------------------------------------------------
-- State machine
---------------------------------------------------------------------------
local function SetState(new, why)
	if Flight.state ~= new then
		NS.Debug("state %s -> %s (%s)", Flight.state, new, why)
		Flight.state = new
	end
end

function Flight:OnInit()
	hooksecurefunc("TakeTaxiNode", function(slot) NS.SafeCall(Flight.OnTakeTaxiNode, slot) end)
end

function Flight:TAXIMAP_OPENED()
	Snapshot()
end

-- The player clicks a destination: note the route, the flight starts a moment later.
function Flight.OnTakeTaxiNode(slotIndex)
	if Flight.state == "flying" then return end
	local slot = slots and slots[slotIndex]
	if not slot then return end
	local legs = Legs(slotIndex)
	pending = { src = currentKey, dst = slot.key, dstName = slot.name, dstZone = slot.zone, legs = legs, hopYards = HopYards(legs) }
	if currentKey and slots then
		for _, s in pairs(slots) do
			if s.key == currentKey then pending.srcName = s.name end
		end
	end
	local token = pending
	C_Timer.After(Flight.PENDING_TIMEOUT, function()
		if Flight.state == "pending" and pending == token then
			pending = nil
			SetState("idle", "no takeoff")
		end
	end)
	SetState("pending", "destination picked")
end

function Flight:PLAYER_CONTROL_LOST()
	if Flight.state == "flying" then return end
	checkToken = checkToken + 1
	local token, started = checkToken, GetTime()
	local function Check(i)
		if token ~= checkToken or Flight.state == "flying" then return end
		if UnitOnTaxi("player") then
			Flight.Start(Flight.state == "pending" and pending or nil, started)
			return
		end
		local nextDelay = Flight.TAXI_CHECKS[i + 1]
		if nextDelay then
			C_Timer.After(nextDelay - Flight.TAXI_CHECKS[i], function() NS.SafeCall(Check, i + 1) end)
		elseif Flight.state == "pending" then
			pending = nil
			SetState("idle", "control lost without taxi")
		end
	end
	Check(1)
end

-- Flights started from a gossip option, without the flight map (so without TakeTaxiNode):
-- recognized by the departure zone. Base durations from InFlight's Classic table.
-- area = AreaTable ID (name localized by the client), zone = destination uiMapID.
Flight.GOSSIP_FLIGHTS = {
	{ area = 2361, src = "gNighthaven",                                  -- Nighthaven, Moonglade (druids)
	  Alliance = { dst = "gRuttheran",    dstArea = 702,  zone = 1438, secs = 152 },
	  Horde    = { dst = "gThunderBluff", dstArea = 1638, zone = 1456, secs = 543 } },
}

local function AreaName(id)
	local name = C_Map and C_Map.GetAreaInfo and C_Map.GetAreaInfo(id)
	if name and name ~= "" then return name end
end

-- Route of a gossip flight if we take off from one of these zones, otherwise nil.
function Flight.GossipFlight()
	local here = GetMinimapZoneText and GetMinimapZoneText()
	if not here or here == "" then return end
	for _, g in ipairs(Flight.GOSSIP_FLIGHTS) do
		local route = g[UnitFactionGroup("player")]
		if route and AreaName(g.area) == here then
			return { src = g.src, srcName = here, dst = route.dst, dstName = AreaName(route.dstArea),
			         dstZone = route.zone, base = route.secs }
		end
	end
end

-- p = route noted on click, or recognized gossip flight; nil for a flight started by a quest.
function Flight.Start(p, startedAt)
	p = p or Flight.GossipFlight()
	local late = startedAt and math.max(0, GetTime() - startedAt) or 0
	local live = { startAt = GetTime() - late, wallStart = time() - math.floor(late + 0.5) }
	if p then
		live.src, live.srcName, live.dst, live.dstName = p.src, p.srcName, p.dst, p.dstName
		live.hopYards, live.legs, live.dstZone = p.hopYards, p.legs, p.dstZone
		live.factor = Flight.SpeedFactor()
		live.expected, live.how = Flight.Expected(p.src, p.dst, p.hopYards, p.legs, live.factor)
		if not live.expected and p.base then live.expected, live.how = p.base * live.factor, "table" end
	else
		live.untracked = true
	end
	NS.db.live = live
	pending = nil
	SetState("flying", p and "on taxi" or "on taxi without click")
	NS.Debug("estimate: %s (%s)", live.expected and NS.Clock(live.expected) or "none", live.how or "-")
	Flight.StartTicker()
	NS.OnFlightStart(live)
end

-- Safety net: if PLAYER_CONTROL_GAINED never comes, 2 s off taxi = landed.
function Flight.StartTicker()
	if ticker then ticker:Cancel() end
	offTaxiTicks = 0
	ticker = C_Timer.NewTicker(1, function()
		if Flight.state ~= "flying" or NS.db.live and NS.db.live.test then return end
		if UnitOnTaxi("player") then
			offTaxiTicks = 0
		else
			offTaxiTicks = offTaxiTicks + 1
			if offTaxiTicks >= 2 then Flight.Land("off taxi for 2 s", GetTime() - 1.5) end
		end
	end)
end

function Flight:PLAYER_CONTROL_GAINED()
	if Flight.state ~= "flying" then return end
	local gainedAt = GetTime()
	if not UnitOnTaxi("player") then
		Flight.Land("control regained", gainedAt)
		return
	end
	-- The taxi flag can linger one second after control comes back.
	for _, delay in ipairs(Flight.LAND_CHECKS) do
		C_Timer.After(delay, function()
			if Flight.state == "flying" and not UnitOnTaxi("player") then Flight.Land("control regained", gainedAt) end
		end)
	end
end

function Flight.Land(why, landedAt)
	local live = NS.db.live
	if ticker then ticker:Cancel() ticker = nil end
	NS.db.live = nil
	SetState("idle", why)
	if not live then return end
	local secs
	if live.startAt and not live.resumed then
		secs = (landedAt or GetTime()) - live.startAt
	else
		secs = time() - live.wallStart
	end
	-- Only clean flights are learned: known route, no /reload, plausible duration.
	local clean = live.src and live.dst and not live.untracked and not live.resumed and not live.test
		and secs >= Flight.MIN_SECS and secs <= Flight.MAX_SECS
	if clean then Learn(live, secs) end
	if live.expected then
		NS.Debug("flight: %.1f s, estimated %.1f s (%s)", secs, live.expected, live.how)
	end
	NS.OnFlightEnd(live, secs)
end

-- After a /reload mid-flight, resume the saved flight (without learning from it).
function Flight:PLAYER_ENTERING_WORLD(isInitialLogin, isReloadingUi)
	local live = NS.db.live
	if not live then return end
	if isInitialLogin or live.test then
		NS.db.live = nil
		return
	end
	if isReloadingUi then
		C_Timer.After(1, function()
			if NS.db.live ~= live or Flight.state == "flying" then return end
			live.resumed = true
			if UnitOnTaxi("player") then
				SetState("flying", "resumed after /reload")
				Flight.StartTicker()
				NS.OnFlightStart(live)
			else
				Flight.Land("landed during /reload")
			end
		end)
	end
end

---------------------------------------------------------------------------
-- /flyidle test: a fake flight to see the animation without paying for the gryphon
---------------------------------------------------------------------------
function Flight.StartTest(secs)
	if Flight.state == "flying" then return end
	local live = { startAt = GetTime(), wallStart = time(), test = true, expected = secs, how = "test",
		srcName = L.TEST_SRC, dstName = L.TEST_DST }
	NS.db.live = live
	SetState("flying", "test")
	NS.OnFlightStart(live)
	testTimer = C_Timer.NewTimer(secs, function() Flight.Land("test over") end)
end

function Flight.StopTest()
	local live = NS.db.live
	if not (live and live.test) then return end
	if testTimer then testTimer:Cancel() testTimer = nil end
	Flight.Land("test stopped")
end
