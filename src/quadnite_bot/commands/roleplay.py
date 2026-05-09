import json
from pathlib import Path
import tempfile

import requests
from deltachat2 import MessageViewtype, NewMsgEvent

from quadnite_bot.command import Command, Context


class RoleplayCommands(Command):
    def __init__(self):
        file = Path(__file__).resolve().parent.parent / "static/roleplay.json"
        with open(file) as f:
            self.roleplay_commands = json.load(f)
            self.commands = list(self.roleplay_commands.keys())

    def _join_users(self, users: list[str]) -> str:
        message = ", ".join(users[:1])
        if len(users) > 1:
            message += f" and {users[-1]}"
        return message

    def _get_command_form(self, command: str) -> tuple[str, dict[str, str]]:
        roleplay = self.roleplay_commands[command]
        if "forms" in roleplay:
            return (command, roleplay["forms"])
        return self._get_command_form(roleplay["alias"])

    def _get_gif(self, category: str):
        url = requests.get(f"https://ugoki.webionite.com/api/category/{category}/gif").json()["url"]
        return requests.get(url).content

    def process_event(self, ctx: Context, event: NewMsgEvent) -> None:
        sender = event.msg.sender.display_name
        users = []
        message = ''
        for idx, arg in enumerate(ctx.args):
            if arg.startswith("@"):
                users.append(arg[1:])
            else:
                message = " ".join(ctx.args[idx:])
                break

        category, roleplay = self._get_command_form(ctx.command)
        users_message = self._join_users(users)
        if users and message:
            template = roleplay['both']
            args = (sender, users_message, message)
        elif users:
            template = roleplay['others']
            args = (sender, users_message)
        elif message:
            template = roleplay['reason']
            args = (sender, message)
        else:
            template = roleplay['none']
            args = (sender,)

        gif = self._get_gif(category)
        with tempfile.NamedTemporaryFile("w+b", suffix=".gif") as f:
            f.write(gif)
            ctx.reply(template.format(*args), viewtype=MessageViewtype.GIF.value, file=f.name)
