-- FlyIdle, Copyright (C) 2026 Romain
-- This program is free software: you can redistribute it and/or modify it under the terms of
-- the GNU General Public License as published by the Free Software Foundation, either version 3
-- of the License, or (at your option) any later version. It comes WITHOUT ANY WARRANTY.
-- See the LICENSE file.

-- FlyIdle: the flight scene, paper-theatre style, with no frame: a plank laid over the world.
-- Cut-out figurines on sticks cross the plank as the flight goes on:
-- the one fleeing in front, its chaser(s) behind. A random duo for each flight.

local ADDON, NS = ...
local L = NS.L

local Anim = NS.RegisterModule({})
NS.Anim = Anim

local MEDIA = "Interface\\AddOns\\FlyIdle\\Media\\"

local W, H = 340, 130
local BOARD_H = 14                   -- wooden plank: the "floor" hiding the bottom of the sticks
local BOARD_INSET = 12               -- the plank is a bit narrower than the scene
local ACTOR = 64                     -- figurine display size
local STICK_W, STICK_H = 3, 40

local frame, hideTimer

-- Duos: the one fleeing (lead) and the one chasing it (chaser). One random duo per flight.
-- count = number of chasers, size = their size, fly = they fly (longer stick).
-- leadSize = size of the lead (ACTOR by default), for small races.
-- zones = uiMapIDs of the zones where the duo is "at home" (CHECK IN GAME).
-- say = text key (Locale.lua): speech bubble above the lead.
-- kind = "mage": separate scene, the mage walks and shoots mobs down with spells.
Anim.DUOS = {
	{ key = "hemet",   lead = "hunter",      chaser = "raptor",  zones = { 1434 } },                     -- Stranglethorn
	{ key = "leeroy",  lead = "leeroy",      chaser = "whelp", count = 2, size = 40, fly = true,
	  zones = { 1428, 1427, 1445 } },     -- Burning Steppes, Searing Gorge (Blackrock Spire), Dustwallow (Onyxia)
	{ key = "hogger",  lead = "peasant",     chaser = "hogger",  zones = { 1429, 1436 } },               -- Elwynn, Westfall
	{ key = "candle",  lead = "candlethief", chaser = "kobold",  zones = { 1429, 1436, 1431, 1433 } },   -- + Duskwood, Redridge
	{ key = "murloc",  lead = "murloc",      chaser = "natpagle", zones = { 1445, 1437, 1439 } },        -- Dustwallow Marsh, Wetlands, Darkshore
	{ key = "sheep",   lead = "sheep",       chaser = "mage",    zones = { 1453, 1416, 1424 } },         -- Stormwind, Alterac, Hillsbrad Foothills
	{ key = "peon",    lead = "peon",        chaser = "grunt",   zones = { 1411, 1454 } },               -- Durotar, Orgrimmar
	{ key = "gnome",   lead = "gnome",       chaser = "goblin",  leadSize = 44, zones = { 1446, 1413, 1434 } },         -- Tanaris, Barrens, Booty Bay
	{ key = "tauren",  lead = "tauren",      chaser = "kodo",    zones = { 1412, 1456, 1443 } },         -- Mulgore, Thunder Bluff, Desolace
	{ key = "leg",     lead = "leg",         chaser = "forsaken", leadSize = 52, zones = { 1420, 1421, 1458 } },        -- Tirisfal Glades, Silverpine, Undercity
	{ key = "dwarf",   lead = "dwarf",       chaser = "bear",    zones = { 1426, 1455, 1432 } },         -- Dun Morogh, Ironforge, Loch Modan
	{ key = "mage",    kind = "mage",        lead = "mage" },

	-- Zone scenes: one nod per zone (Classic uiMapIDs, CHECK IN GAME).
	{ key = "stitches",  lead = "guard",    chaser = "stitches",  size = 76, zones = { 1431 } },     -- Duskwood
	{ key = "bellygrub", lead = "guard",    chaser = "bellygrub", size = 72, zones = { 1433 } },     -- Redridge
	{ key = "defias",    lead = "defias",   chaser = "guard",     zones = { 1436 } },                -- Westfall
	{ key = "croco",     lead = "dwarf",    chaser = "croco",     size = 72, zones = { 1437 } },     -- Wetlands
	{ key = "tarren",    lead = "guard",    chaser = "grunt",     zones = { 1424 } },                -- Hillsbrad: Tarren Mill against Southshore
	{ key = "yeti",      lead = "ogre",     chaser = "yeti",      size = 72, zones = { 1416 } },     -- Alterac Mountains
	{ key = "gryphon",   lead = "troll",    chaser = "gryphon",   fly = true, zones = { 1425 } },    -- The Hinterlands
	{ key = "trogg",     lead = "dwarf",    chaser = "trogg",     zones = { 1418 } },                -- Badlands
	{ key = "infernal",  lead = "guard",    chaser = "infernal",  size = 76, zones = { 1419 } },     -- Blasted Lands: Legion invasion
	{ key = "mandokir",  lead = "candlethief", chaser = "mandokir", size = 76, zones = { 1434 } },   -- Stranglethorn: Zul'Gurub
	{ key = "ghoul",     lead = "peasant",  chaser = "ghoul",     count = 2, zones = { 1422, 1423 } }, -- Plaguelands
	{ key = "mankrik",   lead = "mankrik",  chaser = "quilboar",  say = "MANKRIK", zones = { 1413 } }, -- Barrens
	{ key = "race",      lead = "gnomecar", chaser = "goblincar", zones = { 1441 } },                -- Thousand Needles: Mirage Raceway
	{ key = "devilsaur", lead = "hunter",   chaser = "devilsaur", size = 84, zones = { 1449 } },     -- Un'Goro Crater
	{ key = "sentinel",  lead = "peon",     chaser = "sentinel",  zones = { 1440 } },                -- Ashenvale
	{ key = "shredder",  lead = "druid",    chaser = "shredder",  size = 72, zones = { 1442 } },     -- Stonetalon Mountains
	{ key = "gordunni",  lead = "druid",    chaser = "ogre",      size = 72, zones = { 1444 } },     -- Feralas
	{ key = "silithid",  lead = "druid",    chaser = "silithid",  zones = { 1451 } },                -- Silithus
	{ key = "satyr",     lead = "furbolg",  chaser = "satyr",     zones = { 1448 } },                -- Felwood
	{ key = "frostsaber", lead = "goblin",  chaser = "frostsaber", zones = { 1452 } },               -- Winterspring
	{ key = "spiders",   lead = "druid",    chaser = "spider",    count = 2, size = 44, zones = { 1438, 1457 } }, -- Teldrassil, Darnassus
	{ key = "auction",   lead = "goblin",   chaser = "grunt",     zones = { 1454 } },                -- Orgrimmar: angry customer at the auction house
}
Anim.HOME_CHANCE = 0.66   -- chance of picking an "at home" duo when the destination allows it

-- Mobs of the mage scene, and its spells
Anim.MOBS = { "boar", "wolf", "murloc", "kobold", "bear" }
Anim.SPELLS = { "fireball", "frostbolt" }
Anim.CAST_EVERY = 1.1     -- seconds between two spells
Anim.BOLT_TIME = 0.45     -- travel time of a spell
Anim.MOB_GAP = 110        -- distance from mage to mob

---------------------------------------------------------------------------
-- A figurine = a sprite + its stick
---------------------------------------------------------------------------
local function NewActor(parent, texture, size)
	local a = {}
	a.stick = parent:CreateTexture(nil, "ARTWORK", nil, 0)
	a.stick:SetColorTexture(0.45, 0.30, 0.15, 1)
	a.stick:SetSize(STICK_W, STICK_H)
	a.sprite = parent:CreateTexture(nil, "ARTWORK", nil, 1)
	a.sprite:SetTexture(texture)
	a.sprite:SetSize(size, size)
	a.size = size
	return a
end

-- x = figurine center in the scene, lift = height above the plank, tilt in radians.
local function PlaceActor(a, parent, x, lift, tilt)
	-- Feet float a little above the plank: you can see the stick holding them.
	local base = BOARD_H + 4 + lift
	a.sprite:ClearAllPoints()
	a.sprite:SetPoint("BOTTOM", parent, "BOTTOMLEFT", x, base)
	a.sprite:SetRotation(tilt)
	a.stick:ClearAllPoints()
	a.stick:SetPoint("TOP", parent, "BOTTOMLEFT", x, base + 16)
end

---------------------------------------------------------------------------
-- Set: just the plank, the bar and the figurines, laid over the world
---------------------------------------------------------------------------
local function Rect(parent, layer, sub, r, g, b, a)
	local t = parent:CreateTexture(nil, layer, nil, sub)
	t:SetColorTexture(r, g, b, a or 1)
	return t
end

local function SavePos(self)
	frame:StopMovingOrSizing()
	local p, _, rp, x, y = frame:GetPoint()
	NS.db.animPos = { p, rp, x, y }
end

local function PlaceFrame(f)
	local pos = NS.db.animPos
	f:ClearAllPoints()
	if pos then
		f:SetPoint(pos[1], UIParent, pos[2], pos[3], pos[4])
	else
		f:SetPoint("TOP", UIParent, "TOP", 0, -120)
	end
end

local function Create()
	-- No background or border: the window itself is invisible and ignores the mouse.
	local f = CreateFrame("Frame", "FlyIdleAnimFrame", UIParent)
	f:SetSize(W, H)
	f:SetFrameStrata("MEDIUM")
	PlaceFrame(f)
	f:SetMovable(true)
	f:SetClampedToScreen(true)

	f.title = f:CreateFontString(nil, "OVERLAY", "GameFontNormal")
	f.title:SetPoint("TOP", 0, 0)
	f.title:SetShadowOffset(1, -1)

	-- Scene: clipped at the bottom only, to hide the foot of the sticks under the plank
	local stage = CreateFrame("Frame", nil, f)
	stage:SetPoint("BOTTOMLEFT")
	stage:SetSize(W, H - 30)
	stage:SetClipsChildren(true)
	f.stage = stage

	f.flag = NewActor(stage, "Interface\\Icons\\INV_Misc_Map_01", 22)
	f.flag.sprite:SetTexCoord(0.08, 0.92, 0.08, 0.92)
	f.chasers = {}
	for i = 1, 3 do f.chasers[i] = NewActor(stage, MEDIA .. "raptor", ACTOR) end
	f.lead = NewActor(stage, MEDIA .. "hunter", ACTOR)
	f.bolt = NewActor(stage, MEDIA .. "fireball", 28)
	f.bolt.stick:Hide()

	-- Speech bubble (duo say field): cream paper outlined in pencil
	local bubble = CreateFrame("Frame", nil, f)
	bubble:SetFrameLevel(stage:GetFrameLevel() + 6)
	local edge = Rect(bubble, "BACKGROUND", 0, 0.24, 0.16, 0.10)
	edge:SetAllPoints()
	local paper = Rect(bubble, "BACKGROUND", 1, 0.96, 0.93, 0.86)
	paper:SetPoint("TOPLEFT", 1, -1)
	paper:SetPoint("BOTTOMRIGHT", -1, 1)
	bubble.text = bubble:CreateFontString(nil, "OVERLAY", "GameFontBlackSmall")
	bubble.text:SetPoint("CENTER")
	bubble:Hide()
	f.bubble = bubble

	-- The plank, above the figurines. It is the only part that reacts to the mouse:
	-- left drag to move, right click to hide until the next flight.
	local front = CreateFrame("Frame", nil, f)
	front:SetPoint("BOTTOMLEFT", BOARD_INSET, 0)
	front:SetSize(W - 2 * BOARD_INSET, BOARD_H)
	front:SetFrameLevel(stage:GetFrameLevel() + 5)
	front:EnableMouse(true)
	front:RegisterForDrag("LeftButton")
	front:SetScript("OnDragStart", function() if not NS.db.locked then frame:StartMoving() end end)
	front:SetScript("OnDragStop", SavePos)
	front:SetScript("OnMouseUp", function(_, button) if button == "RightButton" then frame:Hide() end end)
	local shadow = Rect(front, "BACKGROUND", 0, 0, 0, 0, 0.35)
	shadow:SetPoint("TOPLEFT", 2, -3)
	shadow:SetPoint("BOTTOMRIGHT", 2, -3)
	-- Wooden plank drawn by tools/plank.py (grain, two boards, nails)
	local board = front:CreateTexture(nil, "ARTWORK")
	board:SetTexture(MEDIA .. "plank")
	board:SetAllPoints()
	-- Progress bar styled after the game's cast bar (client textures, read at runtime),
	-- hanging under the plank, with the remaining time written inside. It spans the plank:
	-- the border is cut in three (end caps kept, middle stretched) so it can grow wider.
	local BAR_H = 15
	local BAR_W = W - 2 * BOARD_INSET - 24         -- the border caps stick out about 12 px per side
	local k = BAR_H / 13                           -- the original border is drawn for a 195x13 bar
	local bar = CreateFrame("StatusBar", nil, front)
	bar:SetSize(BAR_W, BAR_H)
	bar:SetPoint("TOP", front, "BOTTOM", 0, -10)
	bar:SetStatusBarTexture("Interface\\TargetingFrame\\UI-StatusBar")
	bar:SetStatusBarColor(1, 0.7, 0)
	bar:SetMinMaxValues(0, 1)
	bar:SetValue(0)
	local barBg = bar:CreateTexture(nil, "BACKGROUND")
	barBg:SetAllPoints()
	barBg:SetColorTexture(0, 0, 0, 0.5)
	-- Border texture: 256x64, the bar sits at x 30.5-225.5, 28 px from the top.
	local CAP = 40
	local function BorderPiece(left, right)
		local t = bar:CreateTexture(nil, "OVERLAY", nil, 0)
		t:SetTexture("Interface\\CastingBar\\UI-CastingBar-Border")
		t:SetTexCoord(left / 256, right / 256, 0, 1)
		t:SetHeight(64 * k)
		return t
	end
	local capL, mid, capR = BorderPiece(0, CAP), BorderPiece(CAP, 256 - CAP), BorderPiece(256 - CAP, 256)
	capL:SetWidth(CAP * k)
	capL:SetPoint("TOPLEFT", bar, "TOPLEFT", -30.5 * k, 28 * k)
	capR:SetWidth(CAP * k)
	capR:SetPoint("TOPRIGHT", bar, "TOPRIGHT", 30.5 * k, 28 * k)
	mid:SetPoint("TOPLEFT", capL, "TOPRIGHT")
	mid:SetPoint("TOPRIGHT", capR, "TOPLEFT")
	bar.spark = bar:CreateTexture(nil, "OVERLAY", nil, 1)
	bar.spark:SetTexture("Interface\\CastingBar\\UI-CastingBar-Spark")
	bar.spark:SetBlendMode("ADD")
	bar.spark:SetSize(32, 32 * k)
	f.bar = bar
	-- Time shows inside the bar, like a spell name
	f.time = bar:CreateFontString(nil, "OVERLAY", "GameFontHighlightSmall")
	f.time:SetDrawLayer("OVERLAY", 7)
	f.time:SetPoint("CENTER", bar, "CENTER", 0, 1)

	-- Small "Play" button on the line below the bar
	f.play = CreateFrame("Button", nil, front, "UIPanelButtonTemplate")
	f.play:SetSize(64, 20)
	f.play:SetPoint("TOP", bar, "BOTTOM", 0, -8)
	f.play:SetText(L.PLAY)
	f.play:SetScript("OnClick", function() NS.Game:Toggle() end)

	local acc = 0
	f:SetScript("OnUpdate", function(self, dt)
		acc = acc + dt
		self.phase = (self.phase or 0) + dt
		Anim:Place(self.phase)
		if acc >= 0.1 then
			acc = 0
			Anim:UpdateText()
		end
	end)
	f:Hide()
	return f
end

---------------------------------------------------------------------------
-- Movement
---------------------------------------------------------------------------
-- Progress from 0 to 1, or nil without an estimate (unknown flight, quest flight).
local function Progress()
	local remaining, expected = NS.Flight.Remaining()
	if remaining and expected and expected > 0 then return 1 - remaining / expected end
end

function Anim:Place(phase)
	local f = frame
	local p = Progress()
	local minX, maxX = 90, W - 80
	-- Without an estimate, the chase runs in place in the middle of the plank and the bar stays grey:
	-- its text gives the elapsed flight time.
	local x = p and (minX + (maxX - minX) * p) or (minX + maxX) / 2
	-- Without an estimate, full grey bar; on arrival, green like a successful cast.
	local bar = f.bar
	if p then
		bar:SetValue(p)
		if p >= 1 then bar:SetStatusBarColor(0, 1, 0) else bar:SetStatusBarColor(1, 0.7, 0) end
		bar.spark:SetShown(p < 1)
		bar.spark:SetPoint("CENTER", bar, "LEFT", bar:GetWidth() * p, 0)
	else
		bar:SetValue(1)
		bar:SetStatusBarColor(0.55, 0.55, 0.6)
		bar.spark:Hide()
	end

	-- Puppeteer's hand: small jerky hops and a back-and-forth sway.
	local hop = math.abs(math.sin(phase * 7)) * 5
	local tilt = math.sin(phase * 7) * 0.10
	PlaceActor(f.lead, f.stage, x, hop, tilt)
	if f.bubble:IsShown() then
		-- The bubble stays in the scene: right of the head, or left near the finish.
		f.bubble:ClearAllPoints()
		if x < W / 2 then
			f.bubble:SetPoint("BOTTOMLEFT", f.lead.sprite, "TOPRIGHT", -18, -20)
		else
			f.bubble:SetPoint("BOTTOMRIGHT", f.lead.sprite, "TOPLEFT", 18, -20)
		end
	end

	local duo = f.duo
	local dt = phase - (f.lastPhase or phase)
	f.lastPhase = phase
	if duo.kind == "mage" then
		Anim:PlaceFight(x, phase, dt)
	end

	-- Each chaser has its own pace; flyers glide higher, in waves.
	for i = 1, duo.kind == "mage" and 0 or (duo.count or 1) do
		local o = (i - 1) * 1.9
		local gap = 46 + (i - 1) * 30 + 16 * math.sin(phase * 1.7 + o)
		local rHop = math.abs(math.sin(phase * 8.5 + 1 + o)) * 7
		local rTilt = math.sin(phase * 8.5 + 1 + o) * 0.14
		if duo.fly then rHop = 14 + (i % 2) * 10 + math.sin(phase * 4 + o) * 5 end
		PlaceActor(f.chasers[i], f.stage, x - gap, rHop, rTilt)
	end

	-- The finish flag shakes a little, planted at the end of the scene.
	PlaceActor(f.flag, f.stage, W - BOARD_INSET - 26, 6, math.sin(phase * 3) * 0.08)
end

---------------------------------------------------------------------------
-- Mage scene: the mage moves with the flight and casts a spell every CAST_EVERY seconds at the
-- mob ahead. After 2 to 4 spells the mob tips over and falls under the plank, the next one comes in.
---------------------------------------------------------------------------
local function NewMob(fight)
	local mob = fight.mob
	fight.kind = Anim.MOBS[math.random(#Anim.MOBS)]
	mob.sprite:SetTexture(MEDIA .. fight.kind)
	mob.sprite:SetTexCoord(1, 0, 0, 1)          -- flipped: it faces the mage
	mob.sprite:SetAlpha(1)
	fight.hp = math.random(2, 4)
	fight.state, fight.t = "enter", 0
	fight.cast = 0.6
end

function Anim:PlaceFight(x, phase, dt)
	local fight = frame.fight
	local mob = fight.mob
	fight.t = fight.t + dt
	local mobX = math.min(x + Anim.MOB_GAP, W - 30)
	local mLift, mTilt = math.abs(math.sin(phase * 6)) * 3, math.sin(phase * 6) * 0.06

	if fight.state == "enter" then
		-- The mob slides in from the right edge of the scene
		local k = math.min(1, fight.t / 0.8)
		mobX = mobX + (1 - k) * (W - mobX + 40)
		if k >= 1 then fight.state, fight.t = "fight", 0 end
	elseif fight.state == "dying" then
		-- It tips backwards and sinks under the plank
		local k = math.min(1, fight.t / 0.7)
		mTilt = -k * 1.4
		mLift = -k * 50
		mob.sprite:SetAlpha(1 - k * 0.5)
		if k >= 1 then NewMob(fight) end
	end
	PlaceActor(mob, frame.stage, mobX, mLift, mTilt)

	-- Spells
	local bolt = frame.bolt
	if fight.state == "fight" then
		fight.cast = fight.cast - dt
		if not fight.boltT and fight.cast <= 0 then
			fight.boltT = 0
			fight.cast = Anim.CAST_EVERY
			bolt.sprite:SetTexture(MEDIA .. Anim.SPELLS[math.random(#Anim.SPELLS)])
		end
	end
	if fight.boltT then
		fight.boltT = fight.boltT + dt
		local k = fight.boltT / Anim.BOLT_TIME
		if k >= 1 then
			fight.boltT = nil
			bolt.sprite:Hide()
			fight.hp = fight.hp - 1
			if fight.hp <= 0 then fight.state, fight.t = "dying", 0 end
		else
			bolt.sprite:Show()
			local bx = x + 20 + (mobX - x - 30) * k
			PlaceActor(bolt, frame.stage, bx, 30 + math.sin(k * math.pi) * 10, 0)
		end
	else
		bolt.sprite:Hide()
	end
end

local function Short(name)
	if not name then return "?" end
	return (name:match("^([^,]+)")) or name
end

function Anim:UpdateText()
	local live = NS.db.live
	if not live then return end
	local remaining, _, how = NS.Flight.Remaining()
	if not remaining then
		frame.time:SetText(string.format(L.FLOWN, NS.Clock(NS.Flight.Elapsed())))
	elseif remaining <= 0 then
		frame.time:SetText(L.LANDING_NOW)
	elseif how == "learned" or how == "table" or how == "test" then
		frame.time:SetText(string.format(L.LANDING_IN, NS.Clock(remaining)))
	elseif remaining < 60 then
		frame.time:SetText(L.LANDING_UNDER_MIN)
	else
		frame.time:SetText(string.format(L.LANDING_ABOUT, math.floor(remaining / 60 + 0.5)))
	end
end

-- Duo pick: often an "at home" duo if the destination is in its zones,
-- otherwise any duo; never the same one twice in a row.
function Anim:PickDuo(zone)
	local last = NS.db.lastDuo
	local home, all = {}, {}
	for _, duo in ipairs(Anim.DUOS) do
		if duo.key ~= last then
			all[#all + 1] = duo
			for _, z in ipairs(duo.zones or {}) do
				if z == zone then home[#home + 1] = duo break end
			end
		end
	end
	-- sceneMode option: region = always a destination duo if there is one, random = never
	local chance = Anim.HOME_CHANCE
	if NS.db.sceneMode == "region" then chance = 1 elseif NS.db.sceneMode == "random" then chance = 0 end
	local pool = (#home > 0 and math.random() < chance) and home or all
	local duo = pool[math.random(#pool)]
	NS.db.lastDuo = duo.key
	return duo
end

-- For /flyidle test <duo>: picks a duo by key.
function Anim:DuoByKey(key)
	for _, duo in ipairs(Anim.DUOS) do
		if duo.key == key then return duo end
	end
end

function Anim:SetDuo(duo)
	frame.duo = duo
	frame.bolt.sprite:Hide()
	if duo.say then
		frame.bubble.text:SetText(L[duo.say])
		frame.bubble:SetSize(frame.bubble.text:GetStringWidth() + 12, frame.bubble.text:GetStringHeight() + 8)
		frame.bubble:Show()
	else
		frame.bubble:Hide()
	end
	frame.fight = nil
	if duo.kind == "mage" then
		-- The first "chaser" acts as the mob; the others stay hidden.
		for _, a in ipairs(frame.chasers) do a.sprite:Hide() a.stick:Hide() end
		local mob = frame.chasers[1]
		mob.sprite:Show() mob.stick:Show()
		mob.sprite:SetSize(ACTOR, ACTOR)
		mob.stick:SetHeight(STICK_H)
		frame.lead.sprite:SetTexture(MEDIA .. duo.lead)
		frame.lead.sprite:SetSize(ACTOR, ACTOR)
		frame.fight = { mob = mob, t = 0 }
		NewMob(frame.fight)
		return
	end
	frame.lead.sprite:SetTexture(MEDIA .. duo.lead)
	frame.lead.sprite:SetSize(duo.leadSize or ACTOR, duo.leadSize or ACTOR)
	for i, a in ipairs(frame.chasers) do
		local used = i <= (duo.count or 1)
		a.sprite:SetShown(used)
		a.stick:SetShown(used)
		if used then
			a.sprite:SetTexture(MEDIA .. duo.chaser)
			a.sprite:SetTexCoord(0, 1, 0, 1)
			a.sprite:SetAlpha(1)
			a.sprite:SetSize(duo.size or ACTOR, duo.size or ACTOR)
			a.stick:SetHeight(duo.fly and STICK_H + 40 or STICK_H)
		end
	end
end

function Anim:Show(live)
	frame = frame or Create()
	if hideTimer then hideTimer:Cancel() hideTimer = nil end
	if live.dstName then
		frame.title:SetText(string.format("%s  >  %s", Short(live.srcName), Short(live.dstName)))
	else
		frame.title:SetText(L.IN_FLIGHT)
	end
	frame.phase = 0
	Anim:SetDuo(Anim:PickDuo(live.dstZone))
	Anim:UpdateText()
	frame:Show()
end

-- For Edit Mode and the options: the window, created on demand, with a scene set up.
function Anim:GetFrame()
	frame = frame or Create()
	if not frame.duo then Anim:SetDuo(Anim.DUOS[1]) end
	return frame, SavePos
end

function Anim:ResetPosition()
	if frame then PlaceFrame(frame) end
end

function Anim:OnLanded(secs)
	if not (frame and frame:IsShown()) then return end
	frame.time:SetText(string.format(L.LANDED, NS.Clock(secs)))
	hideTimer = C_Timer.NewTimer(4, function() frame:Hide() end)
end
