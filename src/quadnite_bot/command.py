from abc import ABC, abstractmethod
import logging
import re
from deltachat2 import Bot, MsgData, NewMsgEvent


logger = logging.getLogger(__name__)

class Context:
    match: re.Match[str] | None
    params: str
    args: list[str]

    def __init__(self, bot: Bot, accid: int, event: NewMsgEvent, command: "Command") -> None:
        self.bot = bot
        self.accid = accid
        self.event = event
        self.command = ""
        if command.command or command.commands:
            commands: list[str] = [command.command] if command.command else command.commands
            commands_join = "|".join(re.escape(command) for command in commands)
            commands_re = re.compile(fr"^/({commands_join})\b\s*", re.I)
            self.params = commands_re.sub("", event.msg.text)
            if match := commands_re.match(event.msg.text):
                self.command = match.group(1)
        else:
            self.params = event.msg.text
        self.args = re.split(r"\s+", self.params)
        self.match = None
        if command.regex:
            self.match = command.regex.search(event.msg.text)

    def reply(self, text: str, **kwargs):
        self.bot.rpc.send_msg(
            self.accid,
            self.event.msg.chat_id,
            MsgData(text, **kwargs),
        )


class Command(ABC):
    command: str|None = None
    commands: list[str]|None = None
    regex: re.Pattern|None = None
    run_next: bool = False

    def handles_message(self, event: NewMsgEvent) -> bool:
        commands = [self.command] if self.command else self.commands
        if commands:
            for command in commands:
                user_input = event.msg.text.lower()
                expected_input = f"/{command.lower()}"
                if user_input == expected_input or user_input.startswith(expected_input + " "):
                    return True
            return False
        if self.regex:
            return self.regex.search(event.msg.text) is not None
        raise NotImplementedError(f"The command has neither 'command' nor 'regex' set. Required one of the two.")

    @abstractmethod
    def process_event(self, ctx: Context, event: NewMsgEvent) -> None:
        pass

    def __call__(self, bot: Bot, accid: int, event: NewMsgEvent) -> None:
        self.process_event(Context(bot, accid, event, self), event)


class CommandDispatcher:
    def __init__(self):
        self._commands: list[Command] = []

    def add_command(self, command: Command):
        self._commands.append(command)

    def __call__(self, bot: Bot, accid: int, event: NewMsgEvent) -> None:
        logger.info("Received new message")
        for command in self._commands:
            logger.debug("Checking against %s", command)
            if command.handles_message(event):
                logger.info("Match found. Running the command %s", command)
                command(bot, accid, event)
                if not command.run_next:
                    break
