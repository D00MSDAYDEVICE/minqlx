# minqlx plugins
Collection of plugins for Quake Live - Add to your server's minqlx-plugins folder or upload to your QLSM instance<br>
✅ $\color{green}{\text{[Minqlx Extended Compatible]}}$<br><br>
[afkplus](https://github.com/D00MSDAYDEVICE/minqlx#afkpluspy-right-click--save-) ✅<br>
[aliasesplus](https://github.com/D00MSDAYDEVICE/minqlx#aliasespluspy-right-click--save-)<br>
[autokick](https://github.com/D00MSDAYDEVICE/minqlx/#autokickpy-right-click--save-) ✅<br>
[backfill](https://github.com/D00MSDAYDEVICE/minqlx/#backfillpy-right-click--save-)<br>
[backfire](https://github.com/D00MSDAYDEVICE/minqlx/#backfirepy-right-click--save-) ✅<br> 
[commands](https://github.com/D00MSDAYDEVICE/minqlx#commandspy-right-click--save-) ✅<br>
[factoryvote](https://github.com/D00MSDAYDEVICE/minqlx#factoryvotepy-right-click--save-)<br>
[fragdex](https://github.com/D00MSDAYDEVICE/minqlx#fragdexpy-right-click--save-) ✅<br>
[fragq](https://github.com/D00MSDAYDEVICE/minqlx#fragqpy-right-click--save-) ✅<br>
[lastmaps](https://github.com/D00MSDAYDEVICE/minqlx/#lastmapspy-right-click--save-)<br>
[livescoreboard](https://github.com/D00MSDAYDEVICE/minqlx#livescoreboardpy-right-click--save)<br>
[mapmanager](https://github.com/D00MSDAYDEVICE/minqlx#mapmanagerpy-right-click--save) ✅<br> 
[motdplus (motd replacement)](https://github.com/D00MSDAYDEVICE/minqlx#motdpy-replacement-right-click--save) ✅<br> 
[namesplus](https://github.com/D00MSDAYDEVICE/minqlx#namespluspy-replaces-namespy-right-click--save) ✅<br> 
[votebanplus](https://github.com/D00MSDAYDEVICE/minqlx#votebanpluspy-right-click--save) ✅<br> 
<br>
**QLSM:**<br>This repository can be added in [QLSM](https://github.com/dngrtech/qlsm) under **Settings → Plugin Repositories** using `https://github.com/D00MSDAYDEVICE/minqlx`.<br>
The qlsm-plugins.json file gives QLSM each plugin's description, commands and an editable settings for (QLSM 1.36.0 or newer).<br> See [Plugin Repositories](https://dngrtech.github.io/qlsm/operations/plugin-repositories/).<br>
<br>
## afkplus.py [right-click & save](https://raw.githubusercontent.com/D00MSDAYDEVICE/minqlx/refs/heads/main/afkplus.py) <br>
This plugin expands on iouonegirl's AFK plugin found here:<br>
https://github.com/dsverdlo/minqlx-plugins.<br>


`qlx_afk_enable_punishment 1` - Works as original<br>
`qlx_afk_enable_punishment 0` - Spectates player immediately upon value of:<br>
`qlx_afk_detection_seconds`

Gives admins the choice of an immediate move to spectate without waiting for a death

## aliasesplus.py [right-click & save](https://raw.githubusercontent.com/D00MSDAYDEVICE/minqlx/refs/heads/main/aliasesplus.py) <br>
Modified aliases.py to list player aliases without lagging the server.<br>
Results are displayed in chunks and/or limited (configurable)<br>
**CVARS:**<br>
`qlx_aliasesmode "limit"`   - limit or chunk<br>
`qlx_limitresults "10"`     - number of results to show<br>
`qlx_chunktime "500"`       - delay in ms between chunk sends

## autokick.py [right-click & save](https://raw.githubusercontent.com/D00MSDAYDEVICE/minqlx/refs/heads/main/autokick.py) <br>
This plugin will automatically kick users (after 1 warning) for using words added to the word list.<br>
<br>
**Commands:**<br>
**!addword** - Adds a word or phrase to the list<br>
**!delword** - Removes/deletes a word or phrase from the list<br>
**!listwords**  - Displays the word list (sent privately)<br>

**CVARS:**<br>
`qlx_autokickWarnings`  - the offence that triggers the kick (1 = first offence, 3 = warn twice, kick on third) <br>
`qlx_autokickMode` - Settings:<br>
kick   - warn, then kick on offence N (original behavior)<br>
warn   - suppress message and notify the player, never kick<br>
silent - suppress message with no notification at all<br>
`qlx_autokickChatlog` - 1 (default) also writes blocked messages, warnings, kicks and word list changes to chatlogs/chat.log; 0 keeps them in autokick.log only<br>

**Optional:**<br> Regex patterns can also be added to autokick_patterns.txt<br>
An autokick.log file is also kept, and moderation events also go to chat.log unless `qlx_autokickChatlog` is 0.

## backfill.py [right-click & save](https://raw.githubusercontent.com/D00MSDAYDEVICE/minqlx/refs/heads/main/backfill.py) <br>
This is A fork of bots.py by BarelyMiSSeD<br>
<br>
● Better specqueue dependency management<br>
● Bot mute capability without quiet.py<br>
● Other minor bugfixes<br>
<br>
Added cvar:<br>

`qlx_backfillMuteBots 1` - Mue bots<br>
**Added Commands:**<br>
**!setskill** - 0-5, default 3.5<br>
**!mutebots** - ON|OFF<br>

## backfire.py [right-click & save](https://raw.githubusercontent.com/D00MSDAYDEVICE/minqlx/refs/heads/main/backfire.py) <br>
This is an extension plugin for minqlx to slap/punish players that do team damage<br>
This works similar to a reverse vampiric effect.<br>
Damage can be set to a specific amount per hit or proportional in your server config<br>
<br>
> [!NOTE]
> **Required:**<br>
> + Shino's minqlx fork until the master is updated. This is needed for the damage hook. You can get it/compile it from [HERE](https://github.com/mgaertne/minqlx).<br>
> + Alternatively you can run Minqlx Extended<br>
> + A factory or server with `g_friendlyfire = 1`<br>

Fixed slap damage:<br>

`qlx_backfireSlapAmount 20`

`qlx_backfireProportional 1`
1 = Use proportional slap damage, 0 = Use fixed damage<br>

`qlx_backfireMinHealth 1`
Minimum amout of health before punishing further (1 prevents death)<br>

`qlx_logDir`
Optional log directory, default is serverfolder/logs/backfire.log<br>

## commands.py [right-click & save](https://raw.githubusercontent.com/D00MSDAYDEVICE/minqlx/refs/heads/main/commands.py) <br>
Lists the plugins loaded on the server and the commands each one adds.<br>
Works on both minqlx and Minqlx Extended. Updated version of [BarelyMiSSeD](https://github.com/BarelyMiSSeD)'s commands plugin.<br>
<br>
● Shows each command's permission level, including `qlx_perm_<command>` overrides from your config<br>
● Players only see the commands they can use (optional)<br>
● Short summary by default; search a plugin to see its commands (5 plugins at most per search)<br>
● 3 second wait per player between lists<br>

**Commands:**<br>
**!plugins** - Lists the loaded plugins<br>
**!lc** - Lists the plugins and how many commands each has (also **!listcmds**, **!listcommands**)<br>
**!lc** `<plugin>` - Lists the commands of plugins whose name contains `<plugin>`, with their permission levels<br>

**CVARS:**<br>
`qlx_commandsAdmin 0` - Permission level for !plugins and !lc (read when the plugin loads: `!reload commands` after changing it)<br>
`qlx_commandsOnlyEligible 1` - 0 lists every command, not only the ones the player can use<br>

## factoryvote.py [right-click & save](https://raw.githubusercontent.com/D00MSDAYDEVICE/minqlx/refs/heads/main/factoryvote.py) <br>

Allow the voting of factories you specify in baseq3/factories.txt<br>
Default admin level: 3<br>
Using without a number will list the factories.<br>
<br>
**Commands:**<br>
**!fv #** - Starts vote for the number selected<br>
**!factory** - Shows current factory<br>
**!check**  - Checks what factory is set on both the server and plugin<br>
**!fvv**  - Displays plugin version number
**!restorecfg**  - Reset cvars back to defaults (restore.cfg)

`ql_restorecfg_perm 2` (default: 2) Permission Level to use !restorecfg

PER-FACTORY CONFIG SUPPORT:<br>
 When a factory vote passes, the plugin will look for a matching .cfg file in
 the minqlx-plugins folder.<br>
<br>
   Example:<br>
   factory "ctf"  →  looks for  <plugins_dir>/ctf.cfg<br>
   factory "ca"   →  looks for  <plugins_dir>/ca.cfg<br>

If the file exists, it is executed as a server console command before the map change/factory update.<br>
This is useful for updating things like sv_mappoolfile to change the rotating maps for that mode.

## fragdex.py [right-click & save](https://raw.githubusercontent.com/D00MSDAYDEVICE/minqlx/refs/heads/main/fragdex.py) <br>
Connects your server to a [Fragdex](https://github.com/D00MSDAYDEVICE/fragdex) player database (names, aliases, Steam IDs, IPs, tags, linked accounts).<br>
Works on both minqlx and Minqlx Extended. Full documentation: [minqlx plugin](https://d00msdaydevice.github.io/fragdex/integrations/minqlx-plugin/)<br>
<br>
● Sends every player connection and name change to Fragdex as it happens, in batches from a background thread<br>
● Warns admins in game when a player joins who is tagged (cheater, banned), has VAC or game bans, or is linked to such an account<br>
● Looks up players in game<br>
<br>
> [!NOTE]
> Needs a Fragdex API key with **Add records** access: in Fragdex, **Settings → Fragdex API → Create key**.<br>
> Set the key from the server console or rcon, never in chat: `qlx !fragdex key fdx_...`<br>

**Setup** (server console or rcon):<br>
`qlx !fragdex url https://fragdex.example.com`<br>
`qlx !fragdex key fdx_...`<br>
`qlx !fragdex test`<br>

**Commands:**<br>
**!fragdex** - Status: server, key, records waiting, last upload<br>
**!fragdex url** `<address>` - Set the Fragdex server (permission 5)<br>
**!fragdex key** `<key>` - Set the API key (permission 5, console/rcon only)<br>
**!fragdex test** - Check the connection and the key (permission 5)<br>
**!fragdex check** `<player ID #>` OR `<steam ID #>` - Look up a player: last seen, tags, bans, linked accounts<br>

**CVARS:**<br>
`qlx_fragdexUrl` / `qlx_fragdexKey` - Fragdex address and API key, if not set with the commands<br>
`qlx_fragdexServerName` - Name stored with each record (default: sv_hostname)<br>
`qlx_fragdexRecord 1` - 0 stops sending connections<br>
`qlx_fragdexJoinAlerts 1` - 0 stops join warnings<br>
`qlx_fragdexAlertTags "cheater,banned"` - Tags that trigger a warning (* = any tag)<br>
`qlx_fragdexAlertBans 1` - 0 ignores VAC and game bans<br>
`qlx_fragdexAlertPermission 2` - Permission level that receives join warnings<br>
`qlx_fragdexPermission 5` - Permission level for !fragdex and !fragdex check<br>
`qlx_fragdexInterval 15` - Seconds between uploads<br>
`qlx_fragdexVerifyTls 1` - 0 accepts a self-signed certificate<br>

## fragq.py [right-click & save](https://raw.githubusercontent.com/D00MSDAYDEVICE/minqlx/refs/heads/main/fragq.py) <br>
Connects your server to [FragQ](https://github.com/D00MSDAYDEVICE/fragq), the Discord pickup game bot. FragQ connectors are in beta.<br>
Works on both minqlx and Minqlx Extended. Full documentation: [Quake Live (minqlx)](https://d00msdaydevice.github.io/fragq/connectors/quake-live/)<br>
<br>
● Sends each match's results to FragQ when it ends, which posts them in the pickup queue's Discord channel<br>
● Highlights: Top Damage, Least Damage, Most Damage Taken, Most Frags, Highest Accuracy and Quitters, plus a stats table per team<br>
● Players link their Steam account to Discord from the game with !link, confirmed in a Discord direct message<br>
● Optionally keeps players without a linked Steam account in spectator<br>
● Voice moves: FragQ moves players between the queue's Discord voice channels as soon as the match countdown starts, after team changes and when the match ends or is aborted<br>
● Admins can move players by hand with !voice, for teams arranged in the game<br>
<br>
> [!NOTE]
> Needs a FragQ connector key: in the FragQ web panel, **Connectors → Create connector**, game **Quake Live**.<br>
> Set the key from the server console or rcon, never in chat: `qlx !fragq key fq_...`<br>
> Match results need `zmq_stats_enable 1`, on minqlx and minqlxtended alike.<br>

**Setup** (server console or rcon):<br>
`qlx !fragq url https://fragq.example.com`<br>
`qlx !fragq key fq_...`<br>
`qlx !fragq test`<br>

**Commands:**<br>
**!link** `<discord id>` - Link your Steam account to your Discord account (confirm in Discord)<br>
**!link** `<player ID #>` `<discord id>` - Link another player's account (qlx_fragqAdminLevel)<br>
**!linkenforce** `[on|off]` - Keep players without a linked Steam account in spectator (qlx_fragqAdminLevel)<br>
**!setdiscord** `<invite URL>` - Discord invite shown to players who aren't on the server yet; `off` removes it (qlx_fragqAdminLevel)<br>
**!voice** `teams` / `lobby` - Move everyone to their team's voice channel now, or back to the lobby (qlx_voicemoveperm)<br>
**!voice** `<player ID #>` `red|blue|lobby` - Move one player (qlx_voicemoveperm)<br>
Add a queue name to any !voice command, in any case (`!voice teams ca`), to pick the queue<br>
**!fragq** - Status, one setting per line: address, key, last result, queue, auto voice moves, last voice event and request (qlx_fragqAdminLevel)<br>
**!fragq queue** - The key's queues, whether voice moves are on, and which one qlx_fragqQueue picks (qlx_fragqAdminLevel)<br>
**!fragq url** `<address>` - Set the FragQ address (permission 5)<br>
**!fragq key** `<key>` - Set the connector key (permission 5, console/rcon only)<br>
**!fragq test** - Check the connection and the key (permission 5)<br>

**CVARS:**<br>
`qlx_fragqUrl` / `qlx_fragqKey` - FragQ address and connector key, if not set with the commands<br>
`qlx_fragqServerName` - Server name shown with results (default: sv_hostname)<br>
`qlx_fragqResults 1` - 0 stops sending match results<br>
`qlx_fragqMinPlayers 2` - Fewest players a match needs for its results to be sent<br>
`qlx_fragqMinShots 50` - Fewest shots for Highest Accuracy<br>
`qlx_fragqEnforceLink 0` - Start value for !linkenforce before it is first used<br>
`qlx_fragqDiscordInvite ""` - Start value for !setdiscord before it is first used<br>
`qlx_fragqAdminLevel 3` - Permission level for !linkenforce, !setdiscord, !fragq and linking others<br>
`qlx_fragqVerifyTls 1` - 0 accepts a self-signed certificate<br>
`qlx_fragqVoice 0` - 1 moves players between the queue's Discord voice channels at the countdown (voice moves on in FragQ, key allowed to move players in voice); read again at every countdown<br>
`qlx_voicemoveperm 4` - Permission level for !voice<br>
`qlx_fragqQueue ""` - The FragQ queue this server plays, sent with voice moves and results (needed when several of the key's queues have voice moves on; set it in server.cfg)<br>

## lastmaps.py [right-click & save](https://raw.githubusercontent.com/D00MSDAYDEVICE/minqlx/refs/heads/main/lastmaps.py) <br>
Shows a lists of the last 5 played maps<br>
Useful to avoid voting overplayed maps.<br>
<br>
**Commands:**<br>
**!lm** - Lists the last 5 played maps<br>
**!lmv**  - Displays plugin version number

## livescoreboard.py [right-click & save](https://raw.githubusercontent.com/D00MSDAYDEVICE/minqlx/refs/heads/main/livescoreboard.py)<br>
Outputs a simple scoreboard to HTML<br>
Made this for a quick and dirty way to import scores from other games into OBS.<br>
<br>
**Commands:**<br>
**!lscheck** - Check if plugin is running<br>
**!lsv**  - Displays plugin version number<br>
**!lsstyle**  - Set scoreboard style, Default: 1 , One-line: 2<br>
**!lstitle** - Set scoreboard title, blank to clear<br>
**!lsredname** - Set Red team name<br>
**!lsbluename** - Set Blue team name<br>
**!lscolor** - Set font color<br>
**!lsbgcolor** - Set background color<br>
**!lsupdate** - Force update of scoreboard<br>
**!lspath** - Set your own output path, such as: /var/www/html/server2, leave blank to see current value, clear to clear<br>
**!lscustom** - Add your own custom text to end of Style 2, blank to clear.


**CVARS for configs:**<br>
`qlx_scorerefresh` "20" - time in seconds to auto-refresh<br>
`qlx_livescorecolor`<br>
`qlx_livescorebgcolor`<br>
`qlx_lstitle`<br>
`qlx_lsredname`<br>
`qlx_lsbluename`<br>
`qlx_lspath`<br>
`qlx_lscustom`<br>

## mapmanager.py [right-click & save](https://raw.githubusercontent.com/D00MSDAYDEVICE/minqlx/refs/heads/main/mapmanager.py)<br>
Manages map rotation, enforces cooldowns on recently played maps, and tracks off-pool callvotes too. Also replaces/includes features of lastmaps.py
<br><br>
**Commands:**<br>
**!lm** - Lists the last 5 played maps<br>
**!mappool**  - Shows the next maps in rotation, marking which will be offered as vote candidates. Notes if the current map is off-pool.<br>
**!skipmaps** - Advance the rotation pointer by n steps (default 1). Useful for skipping unwanted upcoming maps. (Admin only)<br>
**!resetrotation** - Reload mappool.txt from disk and resync the rotation pointer to the current map. Use after editing mappool.txt without restarting. (Admin only)<br><br>
**!mmv** - Display the plugin version.<br>
**!mmdebug** - Dump full plugin state: pool contents, rotation index, map history, off-pool maps, cvar path, and internal flags. Useful for diagnosing issues.<br>
<br>
**CVARS for configs:**<br>
`mapmanager_mappool` - Full path to mappool.txt including filename<br>
`mapmanager_history_size` "5" - Number of recently played maps to block from voting<br>
`mapmanager_vote_maps` "3" - Number of maps shown as candidates in end-of-game votemap<br>
`manager_allownewvotes` "1"  - Allow callvote map after a vote already passed this round, 0 = block it<br>


## motdplus.py (replacement for motd) [right-click & save](https://raw.githubusercontent.com/D00MSDAYDEVICE/minqlx/refs/heads/main/motdplus.py)<br>
Extended motd to multiple lines to overcome character length and format limitations/ease of use<br>
<br>
**Commands:**<br>
**!setmotd** `<line #>` `<message>`	- Set specific line of MOTD (1-10).<br>
**!addmotd** `<message>`      - Adds a new line to the next free slot.<br>
**!clearmotd**                - Clears all MOTD lines.<br>
**!reloadmotd** 				      - Reloads MOTD lines from **motd.cfg** in /baseq3<br>
<br>
Use **set qlx_motd1**, **set qlx_motd2**, etc to set from config file.<br>
Add /exec motd.cfg to config.cfg or simply !reloadmotd<br>
Config settings will not override existing motd (use !clearmotd and restart server).

## namesplus.py (replaces names.py) [right-click & save](https://raw.githubusercontent.com/D00MSDAYDEVICE/minqlx/refs/heads/main/namesplus.py)<br>
Added ability for admins to change players names <br>
Useful for those with blank names or lazy aliasing guys during tournaments :)<br>
Existing !name still functions for players<br>
Names now persist between reconnects until a !clear `<player ID #>` is performed.<br>
> [!NOTE]
> **qlx_plugins** must not contain "DEFAULT" as this includes the original "names" and will break namesplus<br>
> Therefore, add all default plugin names and/or your other plugins:<br>
> set qlx_plugins "plugin_manager, essentials, motd, permission, ban, silence, clan, namesplus, log, workshop"<br>

Additional settings:<br>
`qlx_enforceAdminName`<br>
`qlx_enforceSteamName`<br>

**Commands:**<br>
**!name** `<name>` - Player sets their own name<br>
**!setname** `<player ID #>` OR `<steam ID #>` `<New Name>`	- Admin sets a players name<br>
**!clear** `<player ID #>` - Removes Admin set name<br>
**!listnames** - Shows a list of Admin-set names<br>
**!npv** - Show version number<br>

## votebanplus.py [right-click & save](https://raw.githubusercontent.com/D00MSDAYDEVICE/minqlx/refs/heads/main/votebanplus.py)<br>
Plugin for basic callvote management<br>
<br>
> [!NOTE]
> + This will also block any kind of vote including those in plugins like "extra votes" (weaponrespawn, instagib, etc..)<br>

Additional settings:<br>
`qlx_votebanplusAdmin` - admin level for command usage<br>

**Commands:**<br>
**!voteban** `<player ID #>` or `<steam ID #>` - Bans player from call voting<br>
**!voteunban** `<player ID #>` or `<steam ID #>` - Unbans player from call voting<br>
**!votebanlist** - Lists current vote bans<br>
