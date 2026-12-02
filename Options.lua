-- FlyIdle, Copyright (C) 2026 Romain
-- This program is free software: you can redistribute it and/or modify it under the terms of
-- the GNU General Public License as published by the Free Software Foundation, either version 3
-- of the License, or (at your option) any later version. It comes WITHOUT ANY WARRANTY.
-- See the LICENSE file.

-- FlyIdle: options page, minimap button and UI Edit Mode.
-- Windows are locked by default. Move them in the game's Edit Mode (if this client has it),
-- or after /flyidle unlock.

local ADDON, NS = ...
local L = NS.L

local Options = NS.RegisterModule({})
NS.Options = Options

local ICON = "Interface\\Icons\\Ability_Mount_Raptor"
local panel, minimapButton

---------------------------------------------------------------------------
-- Locking and positions
---------------------------------------------------------------------------
function Options:SetLocked(locked)
	NS.db.locked = locked
	NS.Print(locked and L.LOCKED or L.UNLOCKED)
	if panel then panel:Refresh() end
end

function Options:ResetPositions()
	NS.db.animPos, NS.db.gamePos = nil, nil
	NS.Anim:ResetPosition()
	NS.Game:ResetPosition()
	NS.Print(L.RESET)
end

---------------------------------------------------------------------------
-- Options page: a small window, also listed in the game options when possible
---------------------------------------------------------------------------
local function Check(parent, label, y, get, set)
	local cb = CreateFrame("CheckButton", nil, parent, "UICheckButtonTemplate")
	cb:SetSize(24, 24)
	cb:SetPoint("TOPLEFT", 16, y)
	cb.label = cb:CreateFontString(nil, "OVERLAY", "GameFontHighlight")
	cb.label:SetPoint("LEFT", cb, "RIGHT", 4, 0)
	cb.label:SetText(label)
	cb:SetScript("OnClick", function(self) set(self:GetChecked() and true or false) end)
	cb.Refresh = function(self) self:SetChecked(get()) end
	return cb
end

local function Build(parent)
	local title = parent:CreateFontString(nil, "OVERLAY", "GameFontNormalLarge")
	title:SetPoint("TOPLEFT", 16, -16)
	title:SetText("FlyIdle " .. NS.VERSION)

	local controls = {}
	local y = -50

	-- Checkboxes acting as radio buttons, bound to a key of NS.db
	local function Radio(key, choices)
		for _, choice in ipairs(choices) do
			local value = choice[1]
			controls[#controls + 1] = Check(parent, choice[2], y,
				function() return NS.db[key] == value end,
				function()
					NS.db[key] = value
					if key == "runner" then NS.Game:ApplyOptions() end
					parent:Refresh()
				end)
			y = y - 26
		end
	end

	local scenesLabel = parent:CreateFontString(nil, "OVERLAY", "GameFontNormal")
	scenesLabel:SetPoint("TOPLEFT", 16, y)
	scenesLabel:SetText(L.OPT_SCENES)
	y = y - 22
	Radio("sceneMode", { { "mixed", L.OPT_SCENES_MIXED }, { "region", L.OPT_SCENES_REGION }, { "random", L.OPT_SCENES_RANDOM } })
	y = y - 10
	local runnerLabel = parent:CreateFontString(nil, "OVERLAY", "GameFontNormal")
	runnerLabel:SetPoint("TOPLEFT", 16, y)
	runnerLabel:SetText(L.OPT_RUNNER)
	y = y - 22
	Radio("runner", { { "auto", L.OPT_RUNNER_AUTO }, { "raptor", L.OPT_RAPTOR }, { "tauren", L.OPT_TAUREN } })
	y = y - 10
	controls[#controls + 1] = Check(parent, L.OPT_DAYNIGHT, y, function() return NS.db.dayNight end, function(v) NS.db.dayNight = v end)
	y = y - 26
	controls[#controls + 1] = Check(parent, L.OPT_REGIONS, y, function() return NS.db.regions end, function(v) NS.db.regions = v end)
	y = y - 36
	controls[#controls + 1] = Check(parent, L.OPT_LOCK, y, function() return NS.db.locked end, function(v) Options:SetLocked(v) end)
	y = y - 26
	controls[#controls + 1] = Check(parent, L.OPT_MINIMAP, y, function() return not NS.db.minimap.hide end,
		function(v) NS.db.minimap.hide = not v; Options:UpdateMinimapButton() end)
	y = y - 36
	controls[#controls + 1] = Check(parent, L.OPT_SHARE_GUILD, y, function() return NS.db.shareGuild end, function(v) NS.db.shareGuild = v end)
	y = y - 26
	controls[#controls + 1] = Check(parent, L.OPT_SHARE_FRIENDS, y, function() return NS.db.shareFriends end, function(v) NS.db.shareFriends = v end)
	y = y - 36

	local reset = CreateFrame("Button", nil, parent, "UIPanelButtonTemplate")
	reset:SetSize(180, 22)
	reset:SetPoint("TOPLEFT", 18, y)
	reset:SetText(L.OPT_RESET)
	reset:SetScript("OnClick", function() Options:ResetPositions() end)
	y = y - 32

	if EditModeManagerFrame then
		local tip = parent:CreateFontString(nil, "OVERLAY", "GameFontDisableSmall")
		tip:SetPoint("TOPLEFT", 18, y)
		tip:SetText(L.OPT_EDITMODE)
	end

	parent.Refresh = function()
		for _, c in ipairs(controls) do c:Refresh() end
	end
	parent:SetScript("OnShow", parent.Refresh)
end

local function CreatePanel()
	local f = CreateFrame("Frame", "FlyIdleOptionsFrame", UIParent, "BackdropTemplate")
	f:SetSize(360, 570)
	f:SetPoint("CENTER")
	f:SetFrameStrata("DIALOG")
	f:SetBackdrop({
		bgFile = "Interface\\DialogFrame\\UI-DialogBox-Background",
		edgeFile = "Interface\\DialogFrame\\UI-DialogBox-Border",
		tile = true, tileSize = 32, edgeSize = 32,
		insets = { left = 11, right = 12, top = 12, bottom = 11 },
	})
	f:EnableMouse(true)
	f:SetMovable(true)
	f:RegisterForDrag("LeftButton")
	f:SetScript("OnDragStart", f.StartMoving)
	f:SetScript("OnDragStop", f.StopMovingOrSizing)
	f:SetClampedToScreen(true)
	local close = CreateFrame("Button", nil, f, "UIPanelCloseButton")
	close:SetPoint("TOPRIGHT", -6, -6)
	tinsert(UISpecialFrames, "FlyIdleOptionsFrame")   -- Escape closes the window
	Build(f)
	f:Hide()
	return f
end

function Options:Toggle()
	panel = panel or CreatePanel()
	panel:SetShown(not panel:IsShown())
end

-- Entry in the game options (Esc > Options > AddOns), when the client allows it.
local function RegisterSettings()
	if not (Settings and Settings.RegisterCanvasLayoutCategory and Settings.RegisterAddOnCategory) then return end
	local canvas = CreateFrame("Frame")
	Build(canvas)
	local category = Settings.RegisterCanvasLayoutCategory(canvas, "FlyIdle")
	Settings.RegisterAddOnCategory(category)
end

---------------------------------------------------------------------------
-- Minimap button (no library): left click = game, right click = options,
-- drag = move it around the minimap.
---------------------------------------------------------------------------
local function PlaceMinimapButton()
	local a = math.rad(NS.db.minimap.angle or 200)
	local r = Minimap:GetWidth() / 2 + 5
	minimapButton:ClearAllPoints()
	minimapButton:SetPoint("CENTER", Minimap, "CENTER", math.cos(a) * r, math.sin(a) * r)
end

local function CreateMinimapButton()
	local b = CreateFrame("Button", "FlyIdleMinimapButton", Minimap)
	b:SetSize(31, 31)
	b:SetFrameStrata("MEDIUM")
	b:SetFrameLevel(8)
	b:RegisterForClicks("LeftButtonUp", "RightButtonUp")
	b:RegisterForDrag("LeftButton")
	b:SetHighlightTexture("Interface\\Minimap\\UI-Minimap-ZoomButton-Highlight")
	local bg = b:CreateTexture(nil, "BACKGROUND")
	bg:SetTexture("Interface\\Minimap\\UI-Minimap-Background")
	bg:SetSize(20, 20)
	bg:SetPoint("TOPLEFT", 7, -5)
	local icon = b:CreateTexture(nil, "ARTWORK")
	icon:SetTexture(ICON)
	icon:SetSize(17, 17)
	icon:SetPoint("TOPLEFT", 7, -6)
	icon:SetTexCoord(0.05, 0.95, 0.05, 0.95)
	local border = b:CreateTexture(nil, "OVERLAY")
	border:SetTexture("Interface\\Minimap\\MiniMap-TrackingBorder")
	border:SetSize(53, 53)
	border:SetPoint("TOPLEFT")

	b:SetScript("OnClick", function(_, button)
		if button == "RightButton" then Options:Toggle() else NS.Game:Toggle() end
	end)
	b:SetScript("OnDragStart", function(self)
		self:SetScript("OnUpdate", function()
			local mx, my = Minimap:GetCenter()
			local cx, cy = GetCursorPosition()
			local scale = Minimap:GetEffectiveScale()
			NS.db.minimap.angle = math.deg(math.atan2(cy / scale - my, cx / scale - mx))
			PlaceMinimapButton()
		end)
	end)
	b:SetScript("OnDragStop", function(self) self:SetScript("OnUpdate", nil) end)
	b:SetScript("OnEnter", function(self)
		GameTooltip:SetOwner(self, "ANCHOR_LEFT")
		GameTooltip:SetText("FlyIdle")
		GameTooltip:AddLine(L.MINIMAP_TIP, 1, 1, 1)
		GameTooltip:Show()
	end)
	b:SetScript("OnLeave", function() GameTooltip:Hide() end)
	return b
end

function Options:UpdateMinimapButton()
	if not Minimap then return end
	minimapButton = minimapButton or CreateMinimapButton()
	minimapButton:SetShown(not NS.db.minimap.hide)
	PlaceMinimapButton()
end

---------------------------------------------------------------------------
-- UI Edit Mode: our windows show with a blue frame and can be moved,
-- like the game's own. When leaving the mode, they go back to their previous state.
---------------------------------------------------------------------------
local edits = {}

local function Overlay(target, label, save)
	local o = CreateFrame("Frame", nil, target)
	o:SetAllPoints()
	o:SetFrameLevel(target:GetFrameLevel() + 20)
	local tint = o:CreateTexture(nil, "OVERLAY")
	tint:SetAllPoints()
	tint:SetColorTexture(0.25, 0.55, 1, 0.25)
	local text = o:CreateFontString(nil, "OVERLAY", "GameFontHighlight")
	text:SetPoint("CENTER")
	text:SetText(label)
	o:EnableMouse(true)
	o:RegisterForDrag("LeftButton")
	o:SetScript("OnDragStart", function() target:StartMoving() end)
	o:SetScript("OnDragStop", function() save(target) end)
	o:Hide()
	return o
end

local function EnterEditMode()
	for _, e in ipairs({
		{ key = "anim", mod = NS.Anim, label = L.EDIT_ANIM },
		{ key = "game", mod = NS.Game, label = L.EDIT_GAME },
	}) do
		local f, save = e.mod:GetFrame()
		local entry = edits[e.key] or { frame = f, overlay = Overlay(f, e.label, save) }
		edits[e.key] = entry
		entry.wasShown = f:IsShown()
		entry.overlay:Show()
		f:Show()
	end
end

local function ExitEditMode()
	for _, entry in pairs(edits) do
		entry.overlay:Hide()
		if not entry.wasShown then entry.frame:Hide() end
	end
	-- The flight scene stays if a flight started during editing
	if NS.db.live and NS.Anim and edits.anim then edits.anim.frame:Show() end
end

local function HookEditMode()
	if not (EditModeManagerFrame and EventRegistry and EventRegistry.RegisterCallback) then return end
	EventRegistry:RegisterCallback("EditMode.Enter", function() NS.SafeCall(EnterEditMode) end, Options)
	EventRegistry:RegisterCallback("EditMode.Exit", function() NS.SafeCall(ExitEditMode) end, Options)
end

function Options:OnInit()
	NS.SafeCall(RegisterSettings)
	HookEditMode()
end

function Options:PLAYER_LOGIN()
	Options:UpdateMinimapButton()
end
