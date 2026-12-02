-- FlyIdle, Copyright (C) 2026 Romain
-- This program is free software: you can redistribute it and/or modify it under the terms of
-- the GNU General Public License as published by the Free Software Foundation, either version 3
-- of the License, or (at your option) any later version. It comes WITHOUT ANY WARRANTY.
-- See the LICENSE file.

-- FlyIdle: mini-game best scores shared with the guild and friends, and leaderboard.
--
-- Taken and simplified from UsedIn's Comm.lua module (same author, GPL v3): online friends
-- (characters and Battle.net), guild roster, normalized names, send queue at one message
-- per second, nothing sent in instances, secret values ignored.
--
-- Protocol (prefix "FlyIdle", fields separated by ";"):
--   Q                              score request
--   S;version;score;runner;name    best score (name = "Name-Realm", useful for Battle.net)
--
-- Flow:
--   login         -> score sent to the guild, then Q to the guild and to online friends;
--   Q received    -> whispered reply with our score (once per 5 min per player);
--   new best      -> sent to the guild and to friends who have FlyIdle.
-- A friend who is also in the guild gets everything through the guild: no duplicate
-- whisper. They are tagged "guild" and "friend" in the leaderboard.

local ADDON, NS = ...
local L = NS.L

local Social = NS.RegisterModule({})
NS.Social = Social

local PREFIX = "FlyIdle"
local PROTOCOL = "1"
local SEND_INTERVAL = 1.1
local REPLY_COOLDOWN = 300
local MAX_AGE = 60 * 86400       -- a received score is kept 60 days
local MAX_QUEUE = 100
local MAX_PLAYERS = 500
local MAX_SCORE = 10000000
local RUNNERS = { raptor = true, tauren = true }

local function IsSecret(v) return issecretvalue and issecretvalue(v) end

-- Name received from another player: kept only if it looks like a character name.
local function CleanName(name)
	if type(name) ~= "string" or #name < 2 or #name > 48 then return nil end
	if name:find("[%c|;,/]") then return nil end
	return name
end

local function MyRealm()
	local realm = GetNormalizedRealmName and GetNormalizedRealmName()
	if not realm or realm == "" then realm = GetRealmName and GetRealmName() or "" end
	return (realm:gsub("[%s%-]", ""))
end

-- "Name-Realm" with the realm stripped of spaces and dashes, so a player has the same
-- key through the guild, a whisper or Battle.net. Returns the key and the bare name.
local function Normalize(full)
	local name, realm = full:match("^(.-)%-(.*)$")
	if not name then name, realm = full, "" end
	realm = realm:gsub("[%s%-]", "")
	if realm == "" then realm = MyRealm() end
	if realm == "" then return name, name end
	return string.format("%s-%s", name, realm), name
end
Social.Normalize = Normalize

---------------------------------------------------------------------------
-- Send queue
---------------------------------------------------------------------------
local queue, ticker = {}, nil

local function Pump()
	local msg = table.remove(queue, 1)
	if not msg then
		if ticker then ticker:Cancel() ticker = nil end
		return
	end
	if IsInInstance() then return end
	if msg.bn then
		if BNSendGameData then pcall(BNSendGameData, msg.bn, PREFIX, msg.text) end
	else
		pcall(C_ChatInfo.SendAddonMessage, PREFIX, msg.text, msg.channel, msg.target)
	end
end

-- dest: { channel = "GUILD" } | { channel = "WHISPER", target = name } | { bn = account id }
local function Queue(text, dest)
	if #queue >= MAX_QUEUE then return end
	queue[#queue + 1] = { text = text, channel = dest.channel, target = dest.target, bn = dest.bn }
	if not ticker then ticker = C_Timer.NewTicker(SEND_INTERVAL, Pump) end
end

---------------------------------------------------------------------------
-- Guild, friends, us
---------------------------------------------------------------------------
local roster, myGuildName = {}, nil

local function UpdateRoster()
	wipe(roster)
	if not (IsInGuild() and GetNumGuildMembers and GetGuildRosterInfo) then return end
	local guid = UnitGUID and UnitGUID("player")
	for i = 1, GetNumGuildMembers() do
		local name = GetGuildRosterInfo(i)
		if type(name) == "string" and not IsSecret(name) then
			roster[(Normalize(name))] = true
			local memberGuid = select(17, GetGuildRosterInfo(i))
			if guid and memberGuid == guid and not IsSecret(memberGuid) then
				myGuildName = select(2, Normalize(name))
			end
		end
	end
end

-- On Forever, UnitName("player") may only give the first name: prefer the roster name.
local function MyName()
	if myGuildName and myGuildName ~= "" then return myGuildName end
	local short = UnitName("player") or ""
	local full = GetUnitName and GetUnitName("player", false) or ""
	full = full:match("^(.-)%-") or full
	return #full > #short and full or short
end

local function MyKey()
	return (Normalize(MyName()))
end
Social.MyKey = MyKey

local function IsGuildmate(name)
	if not IsInGuild() then return false end
	if roster[(Normalize(name))] then return true end
	return UnitIsInMyGuild and UnitIsInMyGuild(Ambiguate(name, "none")) or false
end

local function IsFriend(name)
	if NS.db.bnChars[(Normalize(name))] then return true end
	if not (C_FriendList and C_FriendList.GetFriendInfo) then return false end
	return C_FriendList.GetFriendInfo(Ambiguate(name, "none")) ~= nil
end

-- Online friends: friend list and Battle.net friends in this game. Returns name -> destination.
local function OnlineFriends()
	local list = {}
	if C_FriendList and C_FriendList.GetNumFriends then
		for i = 1, C_FriendList.GetNumFriends() do
			local info = C_FriendList.GetFriendInfoByIndex(i)
			if info and info.connected and info.name then
				list[info.name] = { channel = "WHISPER", target = info.name }
			end
		end
	end
	if BNGetNumFriends and C_BattleNet and C_BattleNet.GetFriendAccountInfo then
		for i = 1, (BNGetNumFriends() or 0) do
			local games = {}
			local n = C_BattleNet.GetFriendNumGameAccounts and C_BattleNet.GetFriendNumGameAccounts(i) or 0
			for j = 1, n do games[#games + 1] = C_BattleNet.GetFriendGameAccountInfo(i, j) end
			if n == 0 then
				local account = C_BattleNet.GetFriendAccountInfo(i)
				games[#games + 1] = account and account.gameAccountInfo
			end
			for _, g in ipairs(games) do
				-- Forever may give wowProjectID 0 for a friend in game: accept 0 and nil.
				local project = g and g.wowProjectID
				if g and g.isOnline and g.clientProgram == (BNET_CLIENT_WOW or "WoW") and g.gameAccountID
					and (not WOW_PROJECT_ID or not project or project == 0 or project == WOW_PROJECT_ID) then
					local full
					if not g.characterName or g.characterName == "" then
						full = string.format("bn%d", g.gameAccountID)
					else
						full = g.realmName and g.realmName ~= "" and string.format("%s-%s", g.characterName, g.realmName) or g.characterName
					end
					list[full] = { bn = g.gameAccountID }
				end
			end
		end
	end
	return list
end

---------------------------------------------------------------------------
-- Sending
---------------------------------------------------------------------------
local known, users = {}, {}       -- friends already greeted; friends who have FlyIdle (name -> destination)

local function RunnerKey()
	local r = NS.db.runner
	if RUNNERS[r] then return r end
	local _, race = UnitRace("player")
	return race == "Tauren" and "tauren" or "raptor"
end

local function SendScore(dest)
	local realm = MyRealm()
	local me = realm ~= "" and string.format("%s-%s", MyName(), realm) or MyName()
	Queue(string.format("S;%s;%d;%s;%s", PROTOCOL, NS.db.bestScore or 0, RunnerKey(), me), dest)
end

-- A friend in the guild already gets everything through the guild (except Battle.net, which
-- tells us which guild members are also friends).
local function NeedsDirect(full, dest)
	return dest.bn or not (NS.db.shareGuild and IsGuildmate(full))
end

local function Greet()
	if not NS.db.shareFriends or IsInInstance() then return end
	for full, dest in pairs(OnlineFriends()) do
		if not known[full] and NeedsDirect(full, dest) then
			known[full] = true
			Queue("Q", dest)
		end
	end
end

local function Broadcast(initial)
	if IsInInstance() then return end
	if NS.db.shareGuild and IsInGuild() then
		SendScore({ channel = "GUILD" })
		if initial then Queue("Q", { channel = "GUILD" }) end
	end
	if NS.db.shareFriends then
		if initial then
			Greet()
		else
			for full, dest in pairs(users) do
				if NeedsDirect(full, dest) then SendScore(dest) end
			end
		end
	end
end

-- Called by the game on each new best score.
function Social:OnNewBest()
	if NS.db.shareGuild or NS.db.shareFriends then Broadcast(false) end
end

---------------------------------------------------------------------------
-- Receiving
---------------------------------------------------------------------------
local lastReply = {}

local function Accepted(channel, sender, bn)
	if bn then return NS.db.shareFriends end
	if channel == "GUILD" then return NS.db.shareGuild end
	if channel == "WHISPER" then
		return (NS.db.shareFriends and IsFriend(sender)) or (NS.db.shareGuild and IsGuildmate(sender))
	end
	return false
end

local function Split(text)
	local parts, start = {}, 1
	while true do
		local i = string.find(text, ";", start, true)
		if not i then
			parts[#parts + 1] = string.sub(text, start)
			return parts
		end
		parts[#parts + 1] = string.sub(text, start, i - 1)
		start = i + 1
	end
end

local function Count(t)
	local n = 0
	for _ in pairs(t) do n = n + 1 end
	return n
end

local function OnMessage(text, channel, rawSender, bn)
	local sender, shortName = Normalize(rawSender)
	if sender == MyKey() or shortName == UnitName("player") or shortName == MyName() then return end
	if not Accepted(channel, rawSender, bn) then return end
	local replyTo = bn and { bn = bn } or { channel = "WHISPER", target = rawSender }
	if channel ~= "GUILD" then users[sender] = replyTo end

	local f = Split(text)
	if f[1] == "Q" then
		if GetTime() - (lastReply[sender] or -REPLY_COOLDOWN) >= REPLY_COOLDOWN then
			lastReply[sender] = GetTime()
			SendScore(replyTo)
			-- A friend greeting us: ask for their score if they have not sent it yet.
			if channel ~= "GUILD" and not known[sender] then
				known[sender] = true
				Queue("Q", replyTo)
			end
		end
	elseif f[1] == "S" and f[2] == PROTOCOL then
		local score = tonumber(f[3])
		if not score or score < 0 or score > MAX_SCORE or score ~= math.floor(score) then return end
		local key, name = sender, shortName
		local given = CleanName(f[5])
		if bn and given then key, name = Normalize(given) end   -- Battle.net often hides the name
		if not CleanName(name) or name:match("^bn%d+$") or key == MyKey() then return end
		local board = NS.db.board
		if not board[key] and Count(board) >= MAX_PLAYERS then return end
		if bn then NS.db.bnChars[key] = true end
		local old = board[key]
		board[key] = {
			name = name,
			score = math.max(score, old and old.score or 0),
			runner = RUNNERS[f[4]] and f[4] or "raptor",
			-- A guild member who is also a friend stays "guild", with the friend tag.
			guild = (channel == "GUILD" or IsGuildmate(key) or IsGuildmate(rawSender) or (old and old.guild)) or nil,
			-- Guild members reply by whisper: a whisper alone proves nothing.
			friend = (bn ~= nil or IsFriend(rawSender) or IsFriend(key) or (old and old.friend)) or nil,
			time = time(),
		}
		if NS.Game and NS.Game.RefreshBoard then NS.Game:RefreshBoard() end
	end
end

-- Scores that are too old are removed on load.
local function Prune()
	local now = time()
	for key, p in pairs(NS.db.board) do
		if type(p) ~= "table" or not p.time or now - p.time > MAX_AGE or not CleanName(p.name) then
			NS.db.board[key] = nil
		end
	end
end

---------------------------------------------------------------------------
-- Leaderboard: us + received scores, filtered ("all" | "guild" | "friends"), sorted.
---------------------------------------------------------------------------
function Social:Board(filter)
	local list = {}
	for key, p in pairs(NS.db.board) do
		if filter == "all" or (filter == "guild" and p.guild) or (filter == "friends" and p.friend) then
			list[#list + 1] = { key = key, name = p.name, score = p.score, runner = p.runner, guild = p.guild, friend = p.friend }
		end
	end
	list[#list + 1] = { key = MyKey(), name = MyName(), score = NS.db.bestScore or 0, runner = RunnerKey(), me = true }
	table.sort(list, function(a, b)
		if a.score ~= b.score then return a.score > b.score end
		return a.name < b.name
	end)
	return list
end

---------------------------------------------------------------------------
-- Events
---------------------------------------------------------------------------
local greetPending = false

function Social:OnInit()
	NS.db.board = NS.db.board or {}
	NS.db.bnChars = NS.db.bnChars or {}
end

function Social:PLAYER_LOGIN()
	C_ChatInfo.RegisterAddonMessagePrefix(PREFIX)
	if C_GuildInfo and C_GuildInfo.GuildRoster then C_GuildInfo.GuildRoster()
	elseif GuildRoster then GuildRoster() end
	Prune()
	-- Give the friend list and the guild time to load
	C_Timer.After(15, function() NS.SafeCall(Broadcast, true) end)
end

function Social:GUILD_ROSTER_UPDATE()
	UpdateRoster()
end

function Social:CHAT_MSG_ADDON(prefix, text, channel, sender)
	if prefix ~= PREFIX then return end
	if IsSecret(text) or IsSecret(sender) or IsSecret(channel) or type(text) ~= "string" then return end
	pcall(OnMessage, text, channel, sender)
end

function Social:BN_CHAT_MSG_ADDON(prefix, text, _, id)
	if prefix ~= PREFIX then return end
	if IsSecret(text) or IsSecret(id) or type(text) ~= "string" or type(id) ~= "number" then return end
	local g = C_BattleNet and C_BattleNet.GetGameAccountInfoByID and C_BattleNet.GetGameAccountInfoByID(id)
	if not g then return end
	local full
	if g.characterName and g.characterName ~= "" then
		full = g.realmName and g.realmName ~= "" and string.format("%s-%s", g.characterName, g.realmName) or g.characterName
	else
		full = string.format("bn%d", id)
	end
	pcall(OnMessage, text, "WHISPER", full, id)
end

local function FriendsChanged()
	if greetPending then return end
	greetPending = true
	C_Timer.After(10, function()
		greetPending = false
		NS.SafeCall(Greet)
	end)
end
Social.FRIENDLIST_UPDATE = FriendsChanged
Social.BN_FRIEND_INFO_CHANGED = FriendsChanged
