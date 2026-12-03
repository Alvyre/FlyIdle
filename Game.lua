-- FlyIdle, Copyright (C) 2026 Romain
-- This program is free software: you can redistribute it and/or modify it under the terms of
-- the GNU General Public License as published by the Free Software Foundation, either version 3
-- of the License, or (at your option) any later version. It comes WITHOUT ANY WARRANTY.
-- See the LICENSE file.

-- FlyIdle: "Chrome dino" style runner mini-game. A raptor runs, jumps over
-- brambles and ducks under bats. Space / Up: jump. Down: duck.
-- Escape: close. Other keys go through to the game.

local ADDON, NS = ...
local L = NS.L

local Game = NS.RegisterModule({})
NS.Game = Game

local W, H = 460, 190
local FIELD_H = 150
local GROUND = 16                   -- ground height inside the field
local PLAYER_X = 40
local STAND_W, STAND_H = 48, 48       -- displayed figurine size (the hitbox removes HITBOX_INSET)
local DUCK_W, DUCK_H = 54, 28
local GRAVITY, JUMP_V, SHORT_HOP_V = 2000, 560, 240
local SPEED_START, SPEED_GAIN, SPEED_MAX = 240, 6, 560
local HITBOX_INSET = 8              -- the raptor sprite has transparent edges
local OBST_INSET = 4                -- obstacle margin, so collisions feel fair
local MAX_DT = 0.05

local JUMP_KEYS = { SPACE = true, UP = true }
local DUCK_KEYS = { DOWN = true }

local MEDIA = "Interface\\AddOns\\FlyIdle\\Media\\"
local RUNNER_SIZE = 56                -- the raptor sprite is square, the hitbox follows STAND/DUCK
local BG_W = 600                      -- width of a background tile (512x128 shown over FIELD_H)
local BG_SPEED = 0.25                 -- the background scrolls 4 times slower than the ground (parallax)

-- Obstacle shapes: displayed sprite size (square) and hitbox centered at the bottom.
-- y = height above the ground (flyers pass overhead or at head height).
local SHAPES = {
	small   = { size = 36, w = 20, h = 24, y = 0 },
	wide    = { size = 48, w = 34, h = 26, y = 0 },
	tall    = { size = 48, w = 24, h = 38, y = 0 },
	air     = { size = 34, w = 24, h = 16, y = 24, minScore = 150 },
	airHigh = { size = 34, w = 24, h = 16, y = 60, minScore = 150 },
}
local KINDS = { "small", "small", "wide", "tall", "air", "airHigh" }
local WHELP_CHANCE = 0.3              -- share of flyers that are dragon whelps

-- Biomes: one per broad zone type, with its own obstacles.
local BIOMES = {
	forest = { small = "game_bramble",  tall = "game_stump",     air = "game_bat",     sky = { 0.47, 0.67, 0.82 }, ground = { 0.47, 0.35, 0.20 } },
	desert = { small = "game_bones",    tall = "game_cactus",    air = "game_vulture", sky = { 0.90, 0.67, 0.43 }, ground = { 0.78, 0.63, 0.39 } },
	snow   = { small = "game_icerock",  tall = "game_stump",     air = "game_owl",     sky = { 0.59, 0.71, 0.86 }, ground = { 0.92, 0.94, 0.97 } },
	jungle = { small = "game_bramble",  tall = "game_totem",     air = "game_parrot",  sky = { 0.43, 0.67, 0.63 }, ground = { 0.43, 0.31, 0.20 } },
	plague = { small = "game_bramble",  tall = "game_tombstone", air = "game_crow",    sky = { 0.35, 0.39, 0.31 }, ground = { 0.35, 0.31, 0.24 } },
}
-- Classic uiMapID -> biome (CHECK IN GAME). Missing zones get the forest.
local ZONE_BIOME = {
	[1446] = "desert", [1413] = "desert", [1441] = "desert", [1418] = "desert", [1451] = "desert",
	[1443] = "desert", [1427] = "desert", [1428] = "desert", [1419] = "desert", [1411] = "desert", [1454] = "desert",
	[1426] = "snow", [1455] = "snow", [1452] = "snow", [1416] = "snow",
	[1434] = "jungle", [1449] = "jungle", [1435] = "jungle", [1445] = "jungle",
	[1420] = "plague", [1421] = "plague", [1422] = "plague", [1423] = "plague", [1458] = "plague", [1430] = "plague", [1448] = "plague",
}

-- Region change during a run: next biome every REGION_EVERY of distance.
local BIOME_ORDER = { "forest", "desert", "jungle", "snow", "plague" }
local REGION_EVERY = 4000             -- 400 points
local FADE_TIME = 1.5                 -- fade between two biomes, in seconds
-- Day and night: a full cycle every DAY_LEN of distance, night darkens down to NIGHT_DARK.
local DAY_LEN = 12000
local NIGHT_DARK = 0.45

-- Runners: run (2 strides) and ducking pose. "auto" = tauren if the character is one.
local RUNNERS = {
	raptor = { title = "Raptor Run", "game_raptor1", "game_raptor2", "game_raptor_duck" },
	tauren = { title = "Tauren Run", "game_tauren1", "game_tauren2", "game_tauren_duck" },
}

local frame, field
local state = "ready"               -- "ready" | "running" | "over" | "paused"
local player = { y = 0, vy = 0, ducking = false, jumpHeld = false }
local obstacles, pool = {}, {}
local speed, distance, nextGap, runPhase = SPEED_START, 0, 300, 0
local biome, biomeKey = BIOMES.forest, "forest"
local nextRegionAt, fade = REGION_EVERY, nil
local runner = RUNNERS.raptor
local ShowBoard, HideBoard          -- leaderboard, defined below

---------------------------------------------------------------------------
-- Collisions: axis-aligned rectangles (x, y = bottom-left corner)
---------------------------------------------------------------------------
local function Overlap(ax, ay, aw, ah, bx, by, bw, bh)
	return ax < bx + bw and bx < ax + aw and ay < by + bh and by < ay + ah
end

local function PlayerBox()
	local w, h = STAND_W, STAND_H
	if player.ducking and player.y <= 0 then w, h = DUCK_W, DUCK_H end
	return PLAYER_X + HITBOX_INSET, player.y + HITBOX_INSET, w - 2 * HITBOX_INSET, h - 2 * HITBOX_INSET, w, h
end

---------------------------------------------------------------------------
-- Obstacles (reused from a texture pool)
---------------------------------------------------------------------------
local function Score()
	return math.floor(distance / 10)
end

local function Spawn()
	local kind
	repeat
		kind = KINDS[math.random(#KINDS)]
	until not SHAPES[kind].minScore or Score() >= SHAPES[kind].minScore
	local def = SHAPES[kind]
	local sprite = kind == "tall" and biome.tall or biome.small
	if kind == "air" or kind == "airHigh" then
		-- Dragon whelps can show up anywhere, in place of the biome's flyer
		sprite = math.random() < WHELP_CHANCE and "game_whelp" or biome.air
	end
	local o = table.remove(pool) or { tex = field:CreateTexture(nil, "ARTWORK") }
	o.def, o.x = def, W
	o.tex:SetTexture(MEDIA .. sprite)
	o.tex:SetSize(def.size, def.size)
	o.tex:Show()
	obstacles[#obstacles + 1] = o
	-- Gap before the next one: the faster we go, the more room is needed to land.
	nextGap = speed * 0.6 + 80 + math.random() * speed * 0.9
end

local function ClearObstacles()
	for i = #obstacles, 1, -1 do
		obstacles[i].tex:Hide()
		pool[#pool + 1] = table.remove(obstacles, i)
	end
end

---------------------------------------------------------------------------
-- Game loop
---------------------------------------------------------------------------
local function UpdateScore()
	frame.score:SetText(string.format("%05d   %s %05d", Score(), L.BEST, NS.db.bestScore))
end

local function Banner(text)
	frame.banner:SetText(text or "")
	frame.banner:SetShown(text ~= nil)
end

local function SetLayer(tiles, key)
	for _, bg in ipairs(tiles) do bg:SetTexture(MEDIA .. "game_bg_" .. key) end
end

-- Biome: the one of the flight destination, otherwise the one of the current zone.
local function PickBiome()
	local live = NS.db.live
	local zone = live and live.dstZone
	if not zone and C_Map and C_Map.GetBestMapForUnit then zone = C_Map.GetBestMapForUnit("player") end
	biomeKey = ZONE_BIOME[zone or 0] or "forest"
	biome, fade = BIOMES[biomeKey], nil
	nextRegionAt = REGION_EVERY
	if frame then
		SetLayer(frame.bg, biomeKey)
		for _, bg in ipairs(frame.bgNext) do bg:SetAlpha(0) end
	end
end

-- Next region: the new background fades in, the next obstacles come from it.
local function ChangeRegion()
	local i = 1
	for k, key in ipairs(BIOME_ORDER) do if key == biomeKey then i = k end end
	fade = { from = biome, t = 0 }
	biomeKey = BIOME_ORDER[i % #BIOME_ORDER + 1]
	biome = BIOMES[biomeKey]
	SetLayer(frame.bgNext, biomeKey)
end

local function ResolveRunner()
	local choice = NS.db.runner
	if choice ~= "raptor" and choice ~= "tauren" then
		local _, race = UnitRace("player")
		choice = race == "Tauren" and "tauren" or "raptor"
	end
	runner = RUNNERS[choice]
	if frame then
		frame.titleText:SetText(runner.title)
		frame.runnerTex = nil
	end
end

local function Reset()
	ResolveRunner()
	PickBiome()
	ClearObstacles()
	player.y, player.vy, player.ducking = 0, 0, false
	speed, distance, nextGap = SPEED_START, 0, 300
	UpdateScore()
end

local function GameOver()
	state = "over"
	PlaySound(SOUNDKIT and SOUNDKIT.IG_QUEST_FAILED or 847)
	local score = Score()
	if score > NS.db.bestScore then
		NS.db.bestScore = score
		Banner(string.format(L.NEW_BEST, score))
		if NS.Social then NS.SafeCall(NS.Social.OnNewBest, NS.Social) end
		Game:RefreshBoard()
	else
		Banner(string.format(L.CAUGHT, score))
	end
	UpdateScore()
end

local function Step(dt)
	speed = math.min(SPEED_MAX, speed + SPEED_GAIN * dt)
	local dx = speed * dt
	distance = distance + dx
	if NS.db.regions and distance >= nextRegionAt then
		nextRegionAt = nextRegionAt + REGION_EVERY
		ChangeRegion()
	end

	-- Jump: stronger gravity when ducking in the air (fast fall)
	if player.y > 0 or player.vy > 0 then
		local g = player.ducking and GRAVITY * 3 or GRAVITY
		player.vy = player.vy - g * dt
		player.y = player.y + player.vy * dt
		if player.y <= 0 then player.y, player.vy = 0, 0 end
	end

	-- Obstacles: scrolling, leaving the screen, collision
	local px, py, pw, ph = PlayerBox()
	for i = #obstacles, 1, -1 do
		local o = obstacles[i]
		o.x = o.x - dx
		if o.x + o.def.size < 0 then
			o.tex:Hide()
			pool[#pool + 1] = table.remove(obstacles, i)
		elseif Overlap(px, py, pw, ph, o.x + OBST_INSET, o.def.y + OBST_INSET, o.def.w - 2 * OBST_INSET, o.def.h - 2 * OBST_INSET) then
			GameOver()
			return
		end
	end
	nextGap = nextGap - dx
	if nextGap <= 0 then Spawn() end
end

local function Render(dt)
	runPhase = runPhase + dt * speed / 40
	local onGround = player.y <= 0
	local tex = runner[1]
	if player.ducking and onGround then
		tex = runner[3]
	elseif onGround and state == "running" and math.floor(runPhase / 1.6) % 2 == 1 then
		tex = runner[2]
	end
	if tex ~= frame.runnerTex then
		frame.runner:SetTexture(MEDIA .. tex)
		frame.runnerTex = tex
	end
	frame.runner:SetPoint("BOTTOMLEFT", field, "BOTTOMLEFT", PLAYER_X - 4, GROUND - 4 + player.y)
	-- The sprite is centered on the hitbox, standing on the ground (paper edge included)
	for _, o in ipairs(obstacles) do
		o.tex:SetPoint("BOTTOMLEFT", field, "BOTTOMLEFT", o.x + (o.def.w - o.def.size) / 2, GROUND - 3 + o.def.y)
	end
	-- Parallax background: two side-by-side tiles scrolling slowly
	local off = (distance * BG_SPEED) % BG_W
	for _, tiles in ipairs({ frame.bg, frame.bgNext }) do
		tiles[1]:SetPoint("BOTTOMLEFT", field, "BOTTOMLEFT", -off, 0)
		tiles[2]:SetPoint("BOTTOMLEFT", field, "BOTTOMLEFT", BG_W - off, 0)
	end

	-- Region fade: blended colors, then the new background moves to the back layer
	local sky, ground = biome.sky, biome.ground
	if fade then
		fade.t = fade.t + dt
		local k = math.min(1, fade.t / FADE_TIME)
		for _, bg in ipairs(frame.bgNext) do bg:SetAlpha(k) end
		local function Mix(a, b) return { a[1] + (b[1] - a[1]) * k, a[2] + (b[2] - a[2]) * k, a[3] + (b[3] - a[3]) * k } end
		sky, ground = Mix(fade.from.sky, biome.sky), Mix(fade.from.ground, biome.ground)
		if k >= 1 then
			SetLayer(frame.bg, biomeKey)
			for _, bg in ipairs(frame.bgNext) do bg:SetAlpha(0) end
			fade = nil
		end
	end

	-- Day and night: long day, bluish starry night
	local light = 1
	if NS.db.dayNight then
		local day = 0.5 + 0.5 * math.cos(2 * math.pi * (distance % DAY_LEN) / DAY_LEN)
		light = NIGHT_DARK + (1 - NIGHT_DARK) * math.min(1, math.max(0, day * 1.6 - 0.3))
	end
	local r, g, b = light, light, math.min(1, light + (1 - light) * 0.35)
	frame.sky:SetColorTexture(sky[1] * r, sky[2] * g, sky[3] * b, 1)
	frame.groundFill:SetColorTexture(ground[1] * r, ground[2] * g, ground[3] * b, 1)
	for _, p in ipairs(frame.pebbles) do p:SetColorTexture(ground[1] * r * 0.7, ground[2] * g * 0.7, ground[3] * b * 0.7, 1) end
	for _, tiles in ipairs({ frame.bg, frame.bgNext }) do
		for _, bg in ipairs(tiles) do bg:SetVertexColor(r, g, b) end
	end
	local night = (1 - light) / (1 - NIGHT_DARK)
	for _, star in ipairs(frame.stars) do star:SetAlpha(night * 0.9) end
	local soft = 0.7 + 0.3 * light                 -- figurines stay readable at night
	frame.runner:SetVertexColor(soft, soft, math.min(1, soft + 0.1))
	for _, o in ipairs(obstacles) do o.tex:SetVertexColor(soft, soft, math.min(1, soft + 0.1)) end
	-- Ground pebbles scrolling to give a sense of speed
	for i, pebble in ipairs(frame.pebbles) do
		local x = (i * 97 - distance * 1) % W
		pebble:SetPoint("BOTTOMLEFT", field, "BOTTOMLEFT", x, GROUND - 6 - (i % 3) * 2)
	end
end

local function OnUpdate(_, dt)
	dt = math.min(dt, MAX_DT)
	if state == "running" then
		Step(dt)
		if state == "running" then UpdateScore() end
	end
	Render(dt)
end

---------------------------------------------------------------------------
-- Keyboard: we keep only our keys, the rest goes to the game
---------------------------------------------------------------------------
local function Jump()
	if state == "ready" or state == "over" then
		Reset()
		Banner(nil)
		state = "running"
	elseif state == "paused" then
		Banner(nil)
		state = "running"
	end
	if state == "running" and player.y <= 0 then
		player.vy = JUMP_V
		player.y = 0.01
	end
end

-- Returns true if the key is for the mini-game.
local function HandleKey(key, down)
	-- Leaderboard open: Space closes it, Escape too
	if frame.board:IsShown() and down and (JUMP_KEYS[key] or key == "ESCAPE") then
		HideBoard()
		return true
	end
	if JUMP_KEYS[key] then
		player.jumpHeld = down
		if down then
			Jump()
		elseif player.vy > SHORT_HOP_V then
			player.vy = SHORT_HOP_V  -- key released early: short hop
		end
		return true
	end
	if DUCK_KEYS[key] then
		player.ducking = down
		return true
	end
	if key == "ESCAPE" and down then
		Game:Hide()
		return true
	end
	return false
end

local function SetPropagate(self, value)
	-- Protected in combat: leave it alone (PLAYER_REGEN_DISABLED restores propagation before).
	if not InCombatLockdown() then self:SetPropagateKeyboardInput(value) end
end

---------------------------------------------------------------------------
-- Leaderboard: a sheet of paper laid over the field, tabs All / Guild / Friends
---------------------------------------------------------------------------
local BOARD_ROWS = 8
local ROW_H = 13
local INK = { 0.24, 0.16, 0.09 }
local TAG_COLORS = { guild = "1f6b1f", friend = "1d4f96" }
local FILTERS = { { "all", "BOARD_ALL" }, { "guild", "BOARD_GUILD" }, { "friends", "BOARD_FRIENDS" } }
local boardFilter = "all"

local function Ink(fs, r, g, b)
	fs:SetTextColor(r or INK[1], g or INK[2], b or INK[3])
	fs:SetShadowOffset(0, 0)
	return fs
end

local function Tags(p)
	local t = {}
	if p.guild then t[#t + 1] = string.format("|cff%s%s|r", TAG_COLORS.guild, L.TAG_GUILD) end
	if p.friend then t[#t + 1] = string.format("|cff%s%s|r", TAG_COLORS.friend, L.TAG_FRIEND) end
	return table.concat(t, " ")
end

function Game.CreateBoard(f)
	local b = CreateFrame("Frame", nil, f)
	b:SetAllPoints(field)
	b:SetFrameLevel(field:GetFrameLevel() + 5)
	b:EnableMouse(true)                  -- clicks do not reach the field (no jump)
	local paper = b:CreateTexture(nil, "BACKGROUND", nil, 0)
	paper:SetAllPoints()
	paper:SetColorTexture(0.94, 0.88, 0.74, 1)
	local edge = b:CreateTexture(nil, "BACKGROUND", nil, -1)
	edge:SetPoint("TOPLEFT", -1, 1)
	edge:SetPoint("BOTTOMRIGHT", 1, -1)
	edge:SetColorTexture(INK[1], INK[2], INK[3], 1)

	b.tabs = {}
	for i, def in ipairs(FILTERS) do
		local tab = CreateFrame("Button", nil, b, "UIPanelButtonTemplate")
		tab:SetSize(82, 18)
		tab:SetPoint("TOPLEFT", 8 + (i - 1) * 86, -4)
		tab:SetText(L[def[2]])
		tab.filter = def[1]
		tab:SetScript("OnClick", function() boardFilter = def[1]; Game:RefreshBoard() end)
		b.tabs[i] = tab
	end
	b.legend = Ink(b:CreateFontString(nil, "OVERLAY", "GameFontHighlightSmall"))
	b.legend:SetPoint("TOPRIGHT", -8, -8)

	b.mine = b:CreateTexture(nil, "BACKGROUND", nil, 1)
	b.mine:SetColorTexture(0.98, 0.80, 0.35, 0.55)
	b.mine:SetHeight(ROW_H)
	b.rows = {}
	for i = 1, BOARD_ROWS do
		local y = -26 - (i - 1) * ROW_H
		local row = {}
		row.rank = Ink(b:CreateFontString(nil, "OVERLAY", "GameFontHighlightSmall"))
		row.rank:SetPoint("TOPRIGHT", b, "TOPLEFT", 34, y)
		row.name = Ink(b:CreateFontString(nil, "OVERLAY", "GameFontHighlightSmall"))
		row.name:SetPoint("TOPLEFT", 42, y)
		row.name:SetWidth(230)
		row.name:SetJustifyH("LEFT")
		row.name:SetWordWrap(false)
		row.tags = Ink(b:CreateFontString(nil, "OVERLAY", "GameFontHighlightSmall"))
		row.tags:SetPoint("TOPLEFT", 280, y)
		row.score = Ink(b:CreateFontString(nil, "OVERLAY", "GameFontHighlightSmall"))
		row.score:SetPoint("TOPRIGHT", -14, y)
		row.y = y
		b.rows[i] = row
	end
	b.empty = Ink(b:CreateFontString(nil, "OVERLAY", "GameFontHighlightSmall"))
	b.empty:SetPoint("BOTTOM", 0, 8)
	b:Hide()
	f.board = b
end

-- Fills the sheet. If we are not in the top rows, the last row shows our rank.
function Game:RefreshBoard()
	if not (frame and frame.board:IsShown() and NS.Social) then return end
	local b = frame.board
	for _, tab in ipairs(b.tabs) do
		if tab.filter == boardFilter then tab:LockHighlight() else tab:UnlockHighlight() end
	end
	b.legend:SetText(L.BOARD_TAGS)
	local list = NS.Social:Board(boardFilter)
	local myRank
	for i, p in ipairs(list) do if p.me then myRank = i end end
	local shown = {}
	for i = 1, math.min(#list, BOARD_ROWS) do shown[i] = i end
	if myRank and myRank > BOARD_ROWS then shown[BOARD_ROWS] = myRank end
	b.mine:Hide()
	for i, row in ipairs(b.rows) do
		local rank = shown[i]
		local p = rank and list[rank]
		if p then
			local name = p.me and string.format("%s (%s)", p.name, L.BOARD_YOU) or p.name
			row.rank:SetText(string.format("%d.", rank))
			row.name:SetText(name)
			row.tags:SetText(p.me and "" or Tags(p))
			row.score:SetText(string.format("%05d", p.score))
			if p.me then
				b.mine:SetPoint("TOPLEFT", 6, row.y + 1)
				b.mine:SetPoint("TOPRIGHT", -6, row.y + 1)
				b.mine:Show()
			end
		else
			row.rank:SetText("")
			row.name:SetText("")
			row.tags:SetText("")
			row.score:SetText("")
		end
	end
	-- Only us in the list: explain where scores come from.
	b.empty:SetText(#list <= 1 and L.BOARD_EMPTY or "")
end

function ShowBoard()
	if state == "running" then state = "paused"; Banner(L.PAUSED) end
	player.ducking = false
	frame.board:Show()
	Game:RefreshBoard()
end

function HideBoard()
	frame.board:Hide()
end

---------------------------------------------------------------------------
-- Window
---------------------------------------------------------------------------
function Game.PlaceFrame(f)
	local pos = NS.db.gamePos
	f:ClearAllPoints()
	if pos then
		f:SetPoint(pos[1], UIParent, pos[2], pos[3], pos[4])
	else
		f:SetPoint("CENTER", 0, 120)
	end
end

local function SavePos(self)
	self:StopMovingOrSizing()
	local p, _, rp, x, y = self:GetPoint()
	NS.db.gamePos = { p, rp, x, y }
end

local function Create()
	local f = CreateFrame("Frame", "FlyIdleGameFrame", UIParent, "BackdropTemplate")
	f:SetSize(W + 16, H)
	f:SetFrameStrata("HIGH")
	f:SetBackdrop({
		bgFile = "Interface\\DialogFrame\\UI-DialogBox-Background",
		edgeFile = "Interface\\Tooltips\\UI-Tooltip-Border",
		tile = true, tileSize = 16, edgeSize = 16,
		insets = { left = 4, right = 4, top = 4, bottom = 4 },
	})
	Game.PlaceFrame(f)
	f:SetMovable(true)
	f:EnableMouse(true)
	f:RegisterForDrag("LeftButton")
	f:SetScript("OnDragStart", function(self) if not NS.db.locked then self:StartMoving() end end)
	f:SetScript("OnDragStop", SavePos)

	f.titleText = f:CreateFontString(nil, "OVERLAY", "GameFontNormal")
	f.titleText:SetPoint("TOPLEFT", 12, -10)
	f.titleText:SetText("Raptor Run")
	f.score = f:CreateFontString(nil, "OVERLAY", "GameFontHighlight")
	f.score:SetPoint("TOPRIGHT", -32, -10)
	f.close = CreateFrame("Button", nil, f, "UIPanelCloseButton")
	f.close:SetPoint("TOPRIGHT", -2, -2)
	f.close:SetScript("OnClick", function() Game:Hide() end)

	field = CreateFrame("Frame", nil, f)
	field:SetSize(W, FIELD_H)
	field:SetPoint("BOTTOM", 0, 10)
	field:SetClipsChildren(true)
	f.sky = field:CreateTexture(nil, "BACKGROUND", nil, 0)
	f.sky:SetAllPoints()
	f.sky:SetColorTexture(0.47, 0.67, 0.82, 1)
	f.stars = {}
	for i = 1, 14 do
		local star = field:CreateTexture(nil, "BACKGROUND", nil, 1)
		star:SetColorTexture(1, 1, 0.9, 1)
		star:SetSize(2 + i % 2, 2 + i % 2)
		star:SetPoint("TOPLEFT", (i * 131) % (W - 10) + 4, -((i * 47) % 60) - 4)
		star:SetAlpha(0)
		f.stars[i] = star
	end
	f.bg, f.bgNext = {}, {}
	for i = 1, 2 do
		f.bg[i] = field:CreateTexture(nil, "BACKGROUND", nil, 2)
		f.bg[i]:SetSize(BG_W, FIELD_H)
		f.bgNext[i] = field:CreateTexture(nil, "BACKGROUND", nil, 3)
		f.bgNext[i]:SetSize(BG_W, FIELD_H)
		f.bgNext[i]:SetAlpha(0)
	end
	f.groundFill = field:CreateTexture(nil, "BORDER", nil, 0)
	f.groundFill:SetPoint("BOTTOMLEFT")
	f.groundFill:SetSize(W, GROUND)
	local ground = field:CreateTexture(nil, "BORDER", nil, 1)
	ground:SetColorTexture(0.24, 0.16, 0.10, 1)
	ground:SetPoint("BOTTOMLEFT", 0, GROUND - 2)
	ground:SetSize(W, 2)
	f.pebbles = {}
	for i = 1, 8 do
		local p = field:CreateTexture(nil, "BORDER", nil, 2)
		p:SetSize(3 + i % 3, 2)
		f.pebbles[i] = p
	end

	f.runner = field:CreateTexture(nil, "ARTWORK", nil, 2)
	f.runner:SetSize(RUNNER_SIZE, RUNNER_SIZE)

	f.banner = field:CreateFontString(nil, "OVERLAY", "GameFontHighlightLarge")
	f.banner:SetPoint("CENTER", 0, 16)

	f.boardBtn = CreateFrame("Button", nil, f, "UIPanelButtonTemplate")
	f.boardBtn:SetSize(96, 20)
	f.boardBtn:SetPoint("LEFT", f.titleText, "RIGHT", 10, 0)
	f.boardBtn:SetText(L.BOARD)
	f.boardBtn:SetScript("OnClick", function()
		if f.board:IsShown() then HideBoard() else ShowBoard() end
	end)
	Game.CreateBoard(f)

	-- Click in the field = jump, for those who prefer the mouse
	field:EnableMouse(true)
	field:SetScript("OnMouseDown", function() Jump() end)
	field:SetScript("OnMouseUp", function() HandleKey("SPACE", false) end)

	f:EnableKeyboard(true)
	f:SetPropagateKeyboardInput(true)
	f:SetScript("OnKeyDown", function(self, key)
		SetPropagate(self, not HandleKey(key, true))
	end)
	f:SetScript("OnKeyUp", function(self, key)
		HandleKey(key, false)
		SetPropagate(self, true)
	end)
	f:SetScript("OnUpdate", OnUpdate)
	f:SetScript("OnHide", function()
		if state == "running" then state = "paused" end
		player.ducking = false
		f.board:Hide()
	end)
	f:Hide()
	return f
end

function Game:Show()
	frame = frame or Create()
	if state == "running" then state = "paused" end
	if state == "paused" then
		Banner(L.PAUSED)
	elseif state == "ready" then
		Reset()
		Banner(L.START)
	end
	UpdateScore()
	frame:Show()
end

-- For Edit Mode and the options
function Game:GetFrame()
	if not frame then
		frame = Create()
		Reset()
		Banner(L.START)
	end
	return frame, SavePos
end

function Game:ResetPosition()
	if frame then Game.PlaceFrame(frame) end
end

-- After an option change: runner right away, the rest on the next frame.
function Game:ApplyOptions()
	if frame then ResolveRunner() end
end

function Game:Hide()
	if frame then frame:Hide() end
end

function Game:Toggle()
	if frame and frame:IsShown() then Game:Hide() else Game:Show() end
end

function Game:OnLanded()
	if not (frame and frame:IsShown()) then return end
	if state == "running" then
		state = "paused"
		Banner(string.format(L.LANDED_GAME, Score()))
	end
end

-- Entering combat: give the keyboard back to the game and pause.
function Game:PLAYER_REGEN_DISABLED()
	if not frame then return end
	frame:SetPropagateKeyboardInput(true)
	if state == "running" then
		state = "paused"
		Banner(L.COMBAT)
	end
end
