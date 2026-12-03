# FlyIdle 0.1.0 (prototype)

[Version française](README.fr.md)

An addon for WoW Forever (interface 16001) that runs during taxi flights: a paper-theatre scene
shows the remaining flight time, and a runner mini-game keeps you busy.

## Installation

Copy the `FlyIdle` folder into the client's `Interface/AddOns/`. The game does not use the `tools/`
folder: keep it or delete it.

## Commands

| Command | Effect |
|---|---|
| `/flyidle test [scene]` | 75 s fake flight. Scenes: `hemet`, `leeroy`, `hogger`, `candle`, `murloc`, `sheep`, `peon`, `gnome`, `tauren`, `leg`, `dwarf`, `mage`, plus the zone scenes listed below |
| `/flyidle stop` | stops the fake flight |
| `/flyidle game` | opens or closes the mini-game (`jeu`, `spiel` and `juego` work too) |
| `/flyidle debug` | prints the estimate and the real time of each flight in the chat |
| `/flyidle config` | opens the options (also: right-click the minimap button, or Esc > Options > AddOns) |
| `/flyidle unlock` / `lock` | unlocks the windows so you can move them, then locks them again |
| `/flyidle reset` | puts the windows back in their default place |

In the mini-game: Space or Up to jump (release early for a short hop), Down to duck under bats,
Escape to close. Clicking the field jumps too.

## Files

- `Locale.lua`: strings in English, French, German and Spanish (client language, English fallback).
- `Core.lua`: `FlyIdleDB` saved variables, events, `/flyidle`.
- `Flight.lua`: flight detection, timer, duration estimate and learning.
- `Anim.lua`: the paper-theatre flight window.
- `Options.lua`: options page, minimap button, Edit Mode integration.
- `Social.lua`: best scores shared with the guild and friends, and the leaderboard.
- `Game.lua`: the "Raptor Run" mini-game. Its background follows the destination zone (forest, desert, snow, jungle, plague), with obstacles specific to each biome. Sprites and backgrounds: `tools/game_sprites.py`.
- `Media/*.tga`: 128x128 figurines, drawn by the scripts in `tools/`: `duo2.py` and `duo3.py` (peasant, candle thief, sheep, mage and spells, leg), `kodo2.py`, and `characters_v2.py` for the figurines redrawn after the game models (Hemet, raptor, Fatfang, kobold, murloc, Nat Pagle, whelp, boar, goblin, forsaken, tauren, gnome, peon, grunt, dwarf, bear, wolf, Leeroy). `zones_a.py`, `zones_b.py`, `zones_c.py`, `zones_d.py` and `zones_e.py` draw the zone-scene figurines, and `stick_reach.py` measures how high each stick must go (the `STICK_REACH` table in `Anim.lua`). `cutout.py` turns any picture into a paper figurine, and `plank.py` draws the wooden plank.

## Scenes

Each flight picks a scene. If your destination is in a duo's zones (Hogger for Elwynn, the kodo for Mulgore...), that duo has a 2 in 3 chance. Otherwise FlyIdle picks among all scenes, never the previous one twice. The mage scene is a separate case: the mage moves with the flight and takes down a mob every 2 to 4 spells.

Zone scenes (key for `/flyidle test`):

| Zone | Scene | Key |
|---|---|---|
| Duskwood | Stitches chases a guard | `stitches` |
| Redridge Mountains | Bellygrub charges a guard | `bellygrub` |
| Westfall | a Defias thief runs off with his bag of copper | `defias` |
| Wetlands | a crocolisk chases a dwarf | `croco` |
| Hillsbrad Foothills | a Tarren Mill grunt chases a Southshore guard | `tarren` |
| Alterac Mountains | a yeti chases an ogre | `yeti` |
| The Hinterlands | a gryphon swoops on a troll | `gryphon` |
| Badlands | a trogg chases a dwarf | `trogg` |
| Blasted Lands | a Legion infernal chases a guard | `infernal` |
| Stranglethorn Vale | Mandokir on his raptor (Zul'Gurub) | `mandokir` |
| Western and Eastern Plaguelands | two ghouls chase a peasant | `ghoul` |
| Thousand Needles | Mirage Raceway, gnome against goblin | `race` |
| Un'Goro Crater | a devilsaur hunts Hemet | `devilsaur` |
| Ashenvale | a sentinel chases a lumberjack peon | `sentinel` |
| Stonetalon Mountains | a Venture Co. shredder chases a druid | `shredder` |
| Feralas | a Gordunni ogre chases a druid | `gordunni` |
| Silithus | a silithid chases a druid | `silithid` |
| Felwood | a satyr chases a furbolg | `satyr` |
| Winterspring | a frostsaber chases an Everlook goblin | `frostsaber` |
| Teldrassil, Darnassus | two spiders chase a druid, who shifts to cat form halfway | `spiders` |
| Redridge Mountains | a Blackrock orc chases a guard | `blackrock` |
| Duskwood | a Night Watch volunteer with a torch hunts a ghoul | `watchman` |
| Stormwind | a guard chases two Stockade escapees | `stockade` |
| Dun Morogh, Ironforge | a broken, smoking mechanostrider chases its gnome | `mechastrider` |
| Wetlands | two black whelps chase a Dragonmaw orc | `dragonmaw` |
| Wetlands | a fen creeper chases a dwarf | `fencreeper` |
| Hillsbrad Foothills | a bear and a spider chase a traveler | `hillsbrad` |
| Alterac Mountains | two Dalaran mages run after an enchanted broom that keeps sweeping | `broom` |
| Tirisfal, Silverpine, Undercity | two worgen chase a traveler | `worgen` |
| The Hinterlands | a troll chases a dwarf | `vilebranch` |
| The Hinterlands | an Emerald Dream dragon chases a druid | `emerald` |
| Burning Steppes, Searing Gorge | a Dark Iron dwarf chases a dwarf | `darkiron` |
| Burning Steppes, Searing Gorge | Deathwing chases a Blackrock orc | `deathwing` |
| Blasted Lands | two fel orcs and an infernal come out of the Dark Portal and chase a guard | `darkportal` |
| Plaguelands | Naxxramas floats over its army: a ghoul, a skeleton and an abomination | `naxxramas` |
| Plaguelands | Baron Rivendare chases a Scarlet crusader | `baron` |
| Plaguelands | Kel'Thuzad runs after Mr. Bigglesworth, sweating | `kelthuzad` |
| Plaguelands | an Argent Dawn crusader hunts two ghouls | `argent` |
| Arathi Highlands | an ogre and an orc chase a Stromgarde soldier | `arathi` |
| Swamp of Sorrows | a Sunken Temple dragonkin chases a Lost One | `sunken` |
| Durotar | a late peon runs after the zeppelin | `zeppelin` |
| Orgrimmar | a Darkspear troll chases a boar | `darkspear` |
| Mulgore, Thunder Bluff | a tauren runs with a big totem | `totem` |
| Desolace | a centaur chases a traveler | `centaur` |
| The Barrens | Razorfen Kraul: two quilboar chase a peon | `kraul` |
| The Barrens | Razorfen Downs: an undead quilboar chases a quilboar | `downs` |
| The Barrens | Wailing Caverns: two Druids of the Fang chase a traveler and turn into serpents on the way | `fang` |
| Dustwallow Marsh | a spider chases a traveler (Nat Pagle and the fish thief: `murloc` scene) | `marshspider` |
| Ashenvale | a Horde shredder chases a sentinel | `hordemecha` |
| Stonetalon Mountains | a tauren chases a shredder | `stonetalon` |
| Feralas | King Gordok chases an adventurer running off with the tribute chest | `gordok` |
| Tanaris | Gahz'rilla chases two Sandfury trolls | `gahzrilla` |
| Tanaris | a bronze and a chromatic whelp chase a goblin (Caverns of Time) | `caverns` |
| Winterspring | a Winterfall furbolg chases a goblin | `winterfall` |
| Azshara | a naga chases a goblin | `naga` |
| Moonglade | a moonkin and a treant follow Cenarius | `cenarius` |
| Moonglade | two treants walk behind a druid | `treants` |
| Rives claires | two horse riders race | `riders` |

## Options and windows

- Windows are locked by default. Open the game's Edit Mode: the flight scene and the mini-game show up in blue and you can drag them. Without Edit Mode, use `/flyidle unlock` then `/flyidle lock`.
- Minimap button: left-click for the mini-game, right-click for the options, drag to move it around the minimap.
- Flight scenes: mixed (2 in 3 tied to the destination), always tied to the destination when a scene exists, or random.
- Runner: automatic (tauren if your character is one), raptor or tauren. With the tauren, the game becomes "Tauren Run".
- Raptor Run: day and night cycle, and a region change every 400 points (background and obstacles fade in). You can turn both off in the options.

The bar under the plank copies the game's cast bar (client textures read at runtime, nothing copied into the addon). When the flight duration is unknown, it stays grey and shows the elapsed flight time.

FlyIdle recognizes flights started from a gossip option, without the flight map (the Nighthaven druid to Rut'theran or Thunder Bluff), by their departure zone.

## Leaderboard

The "Scores" button in the mini-game window shows the best scores, with three tabs: All, Guild and Friends. Your own score is highlighted. If you are not in the top 8, the last row shows your rank. G marks a guild member, F a friend. A player can have both.

- On login, FlyIdle sends your best score to the guild and asks the guild and your online friends for theirs (friend list and Battle.net). Only players who have FlyIdle answer.
- On each new best score, FlyIdle sends it to the guild and to friends who have the addon.
- A friend who is also in your guild gets everything through the guild channel: no duplicate whisper.
- FlyIdle ignores messages from players who are neither in your guild nor in your friends. It sends nothing in instances, and messages go through a queue at one per second.
- Received scores are kept 60 days (500 players at most).
- Two checkboxes in the options turn off sharing with the guild or with friends.

## License and credits

FlyIdle is released under the GNU GPL v3 or later (`LICENSE` file).

`Flight.lua` reuses the estimation and detection logic of Frequent Flyer 1.5
(Copyright (c) 2026 ForeverAppalachia, MIT license). The original license is in
`LICENSE-FrequentFlyer.txt` and must ship with the addon.

`DefaultTimes.lua` holds the flight times of the InFlight addon (Classic Era table and Forever
fixes), and `Flight.lua` reuses its "Frequent Flier" perk computation (flights 20% faster).
InFlight: Copyright (c) 2009-2024 TotalPackage, 2022 Deranjata, 2025-2026 LudiusMaximus, MIT license,
text in `LICENSE-InFlight.txt`. `tools/times.py` regenerates `DefaultTimes.lua` from InFlight's `Defaults.lua`.

`Social.lua` is a simplified version of UsedIn's `Comm.lua` module (same author, GPL v3): online friends
and Battle.net, guild roster, normalized "Name-Realm" names, guild/friend distinction.

## To check in game

1. The `INV_Misc_Map_01` icon (finish flag) exists in the Forever client. A green square means a missing texture.
2. `SetRotation` on the figurines and `SetClipsChildren` on the scene and the field.
3. The estimate: InFlight's table covers 882 Classic Era routes. A missing route (new Forever flight
   point) starts from the distance on the first flight, then FlyIdle knows it.
4. Keyboard capture: during the game, keys other than Space/Up/Down/Escape must keep working
   (chat, spells, map).
5. The Frequent Flier perk: with `/flyidle debug`, the estimate of a character who has it must be 20% shorter.
6. The zone IDs (uiMapID) of the duos in `Anim.lua`: `/dump C_Map.GetBestMapForUnit("player")` in each zone.
7. The leaderboard: with a friend and a guild member who have FlyIdle, each must see the other's score in the right tab after a `/reload` (allow 15 seconds).
