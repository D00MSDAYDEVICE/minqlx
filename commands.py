# This is an extension plugin  for minqlx and minqlxtended.
# Copyright (C) 2018 BarelyMiSSeD (github)
# Modified 2026 by D00MSDAYDEVICE (github): runs on minqlx and minqlxtended, capped output,
# per-player cooldown, qlx_perm_ overrides, no % sent to clients, errors logged.

# You can redistribute it and/or modify it under the terms of the
# GNU General Public License as published by the Free Software Foundation,
# either version 3 of the License, or (at your option) any later version.

# You should have received a copy of the GNU General Public License
# along with minqlx. If not, see <http://www.gnu.org/licenses/>.

# This is a plugin and command listing script for the minqlx admin bot.
# This plugin will list all the in game commands loaded on the server.
"""
//Server Config cvars
//Set the permission level needed to list the commands
//(read when the plugin loads: after changing it, run !reload commands)
set qlx_commandsAdmin "0"
//Enable to show only the commands the calling player can use, disable to show all commands (0=disable, 1=enable)
set qlx_commandsOnlyEligible "1"

Permission levels shown by !lc include any qlx_perm_<command> overrides, e.g. set qlx_perm_ban "4".

Usage:
  !plugins          list loaded plugins
  !lc               list plugins and how many commands each has
  !lc <plugin>      list the commands of plugins whose name contains <plugin>
"""

import time

# Loads on both runtimes: minqlxtended first, minqlx as the fallback.
try:
    import minqlxtended as ql
    RUNTIME = "minqlxtended"
except ImportError:
    import minqlx as ql
    RUNTIME = "minqlx"

VERSION = "1.3"

# Names shown per line in the compact lists.
ITEMS_PER_LINE = 7
# Most plugins listed in detail for one search; more matches ask the player to narrow it.
MAX_DETAIL_PLUGINS = 5
# Seconds a player has to wait between two !lc calls.
LIST_COOLDOWN = 3


def _safe(text):
    """Quake Live clients read % as a format code and glitch; send the full-width sign instead."""
    return str(text).replace("%", "％")


def _lines(items, per_line, sep="^7, "):
    return [sep.join(items[i:i + per_line]) for i in range(0, len(items), per_line)]


class commands(ql.Plugin):
    def __init__(self):
        super().__init__()

        # queue cvars
        self.set_cvar_once("qlx_commandsAdmin", "0")
        self.set_cvar_once("qlx_commandsOnlyEligible", "1")

        self._last_list = {}

        self.add_hook("player_disconnect", self.handle_player_disconnect)

        # Minqlx bot commands
        self.add_command("plugins", self.list_plugins, self.get_cvar("qlx_commandsAdmin", int))
        self.add_command(("lc", "listcmds", "listcommands"), self.cmd_list, self.get_cvar("qlx_commandsAdmin", int),
                         usage="[plugin_name]")

    def handle_player_disconnect(self, player, reason):
        self._last_list.pop(player.steam_id, None)

    def list_plugins(self, player, msg, channel):
        names = sorted(self.plugins)
        if not names:
            player.tell("^3No plugins found.")
            return
        player.tell("^1{} ^3Plugins found:".format(len(names)))
        player.tell("\n".join(_lines(["^6" + _safe(n) for n in names], ITEMS_PER_LINE)))

    def _effective_level(self, cmd):
        """The level the engine enforces: a qlx_perm_<first command name> cvar overrides the registered one."""
        override = self.get_cvar("qlx_perm_" + cmd.name[0])
        if override:
            try:
                return int(override)
            except ValueError:
                pass
        return cmd.permission

    def _visible_commands(self, plugin, perm, only_eligible):
        entries = []
        for cmd in plugin.commands:
            level = self._effective_level(cmd)
            if only_eligible and perm < level:
                continue
            entries.append("^7(^2{}^7) ^6{}".format(level, "^7|^6".join(_safe(n) for n in cmd.name)))
        return entries

    def cmd_list(self, player, msg, channel):
        now = time.monotonic()
        last = self._last_list.get(player.steam_id)
        if last is not None and now - last < LIST_COOLDOWN:
            player.tell("^3Please wait a few seconds before listing commands again.")
            return
        self._last_list[player.steam_id] = now

        plugins = self.plugins
        only_eligible = self.get_cvar("qlx_commandsOnlyEligible", bool)
        perm = self.db.get_permission(player)
        search = msg[1].lower() if len(msg) > 1 else None

        names = sorted(plugins)
        if search:
            names = [n for n in names if search in n.lower()]
            # An exact plugin name is listed first, so the result cap never hides it.
            names.sort(key=lambda n: n.lower() != search)

        results = []
        for name in names:
            try:
                entries = self._visible_commands(plugins[name], perm, only_eligible)
            except Exception:
                ql.log_exception(self)
                self.logger.warning("Could not list the commands of plugin %s", name)
                continue
            if entries:
                results.append((name, entries))

        if not search:
            if not results:
                player.tell("^3No commands available to you.")
                return
            prefix = _safe(self.get_cvar("qlx_commandPrefix") or "!")
            player.tell("^1Plugin^7(^2Commands^7) ^3- type ^6{}lc <plugin> ^3for details".format(prefix))
            items = ["^1{}^7(^2{}^7)".format(_safe(n), len(e)) for n, e in results]
            player.tell("\n".join(_lines(items, ITEMS_PER_LINE)))
            return

        shown_search = _safe(search)
        if not names:
            player.tell("^3No plugin matches ^4{}".format(shown_search))
            return
        if not results:
            player.tell("^3No commands you can use in plugins matching ^4{}".format(shown_search))
            return

        player.tell("^1Plugin^7: ^2Number of Commands")
        for name, entries in results[:MAX_DETAIL_PLUGINS]:
            m = len(entries)
            player.tell("^1{}^7: {} ^3Command{}".format(_safe(name), m, "s" if m > 1 else ""))
            player.tell("^7, ".join(entries))
        extra = len(results) - MAX_DETAIL_PLUGINS
        if extra > 0:
            player.tell("^3{} more plugin{} match ^4{}^3; narrow your search.".format(
                extra, "s" if extra > 1 else "", shown_search))
