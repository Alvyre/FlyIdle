-- FlyIdle, Copyright (C) 2026 Romain
-- This program is free software: you can redistribute it and/or modify it under the terms of
-- the GNU General Public License as published by the Free Software Foundation, either version 3
-- of the License, or (at your option) any later version. It comes WITHOUT ANY WARRANTY.
-- See the LICENSE file.

-- FlyIdle: namespace, saved variables, events, slash commands.

local ADDON, NS = ...
local L = NS.L

NS.VERSION = "0.1.0"
NS.DEBUG = false

local DEFAULTS = {
	routes = {},                         -- ["src>dst"] = { avg, samples, recent = { ... } }
	speed = { secs = 0, hopYards = 0 },  -- seconds and yards summed over "clean" flights
	bestScore = 0,
	live = nil,                          -- flight in progress (survives a /reload)
	animPos = nil,
	gamePos = nil,
	lastDuo = nil,                       -- key of the last duo shown
	locked = true,                       -- windows stay put outside Edit Mode (or /flyidle unlock)
	sceneMode = "mixed",                 -- flight scenes: "mixed" | "region" | "random"
	runner = "auto",                     -- Raptor Run runner: "auto" | "raptor" | "tauren"
	dayNight = true,                     -- day/night cycle in Raptor Run
	regions = true,                      -- region changes during a run
	minimap = { angle = 200, hide = false },
	shareGuild = true,                   -- best score sent to the guild, guild leaderboard
	shareFriends = true,                 -- same with friends (friend list and Battle.net)
	board = {},                          -- received scores: ["Name-Realm"] = { name, score, runner, guild, friend, time }
	bnChars = {},                        -- characters seen through Battle.net, hence friends
}

local function Fill(dst, src)
	for k, v in pairs(src) do
		if type(v) == "table" then
			if type(dst[k]) ~= "table" then dst[k] = {} end
			Fill(dst[k], v)
		elseif dst[k] == nil then
			dst[k] = v
		end
	end
end

function NS.Print(fmt, ...)
	print(string.format("|cff33ccffFlyIdle|r : " .. fmt, ...))
end

function NS.Debug(fmt, ...)
	if NS.DEBUG then NS.Print("|cff999999" .. fmt .. "|r", ...) end
end

-- "1:05" or "12:30"
function NS.Clock(secs)
	secs = math.max(0, math.floor(secs + 0.5))
	return string.format("%d:%02d", math.floor(secs / 60), secs % 60)
end

-- Runs fn without ever breaking the game UI if the addon errors.
function NS.SafeCall(fn, ...)
	local ok, err = pcall(fn, ...)
	if not ok then NS.Print("|cffff4040" .. L.ERROR .. "|r", tostring(err)) end
	return ok
end

---------------------------------------------------------------------------
-- Events: each module exposes methods named after the event
---------------------------------------------------------------------------
local events = CreateFrame("Frame")
NS.modules = {}

function NS.RegisterModule(mod)
	NS.modules[#NS.modules + 1] = mod
	return mod
end

events:RegisterEvent("ADDON_LOADED")
events:RegisterEvent("PLAYER_LOGIN")
events:SetScript("OnEvent", function(_, event, ...)
	if event == "ADDON_LOADED" then
		if ... ~= ADDON then return end
		FlyIdleDB = FlyIdleDB or {}
		Fill(FlyIdleDB, DEFAULTS)
		NS.db = FlyIdleDB
		for _, mod in ipairs(NS.modules) do
			if mod.OnInit then NS.SafeCall(mod.OnInit, mod) end
		end
		-- Register the events declared by the modules
		for _, mod in ipairs(NS.modules) do
			for key, value in pairs(mod) do
				if type(value) == "function" and key:match("^[A-Z_]+$") then events:RegisterEvent(key) end
			end
		end
		return
	end
	for _, mod in ipairs(NS.modules) do
		local handler = mod[event]
		if handler then NS.SafeCall(handler, mod, ...) end
	end
end)

---------------------------------------------------------------------------
-- Flight callbacks, called by Flight.lua
---------------------------------------------------------------------------
function NS.OnFlightStart(live)
	if NS.Anim then NS.Anim:Show(live) end
end

function NS.OnFlightEnd(live, secs)
	if NS.Anim then NS.Anim:OnLanded(secs) end
	if NS.Game then NS.Game:OnLanded() end
end

-- Click on the addon compartment icon (AddonCompartmentFunc in the TOC):
-- left click = mini-game, right click = options.
function FlyIdle_OnAddonCompartmentClick(_, button)
	if button == "RightButton" then
		if NS.Options then NS.Options:Toggle() end
	elseif NS.Game then
		NS.Game:Toggle()
	end
end

---------------------------------------------------------------------------
-- /flyidle
---------------------------------------------------------------------------
SLASH_FLYIDLE1 = "/flyidle"
SlashCmdList.FLYIDLE = function(msg)
	local cmd = strtrim(msg or ""):lower()
	if cmd == "jeu" or cmd == "game" or cmd == "spiel" or cmd == "juego" then
		NS.Game:Toggle()
	elseif cmd == "test" or cmd:match("^test ") then
		-- /flyidle test [duo]: fake flight, with a given duo if named (keys in Anim.DUOS and the README)
		NS.Flight.StartTest(75)
		local duo = NS.Anim:DuoByKey(cmd:match("^test (%S+)") or "")
		if duo then NS.Anim:SetDuo(duo) end
	elseif cmd == "stop" then
		NS.Flight.StopTest()
	elseif cmd == "debug" then
		NS.DEBUG = not NS.DEBUG
		NS.Print(NS.DEBUG and L.DEBUG_ON or L.DEBUG_OFF)
	elseif cmd == "config" or cmd == "options" then
		NS.Options:Toggle()
	elseif cmd == "lock" or cmd == "unlock" then
		NS.Options:SetLocked(cmd == "lock")
	elseif cmd == "reset" then
		NS.Options:ResetPositions()
	else
		NS.Print(L.USAGE)
	end
end
