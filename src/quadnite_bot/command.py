from abc import ABC, abstractmethod
import re
from deltachat2 import Bot, MsgData, NewMsgEvent

class Context:
    def __init__(self, bot: Bot, accid: int, event: NewMsgEvent) -> None:
        self.bot = bot
        self.accid = accid
        self.event = event

    def reply(self, text: str):
        self.bot.rpc.send_msg(
            self.accid,
            self.event.msg.chat_id,
            MsgData(text),
        )


class Command(ABC):
    command: str|None = None
    regex: re.Pattern|None = None
    run_next: bool = False

    def handles_message(self, event: NewMsgEvent) -> bool:
        if self.command:
            return event.msg.text.lower().startswith(f"/{self.command.lower()} ")
        if self.regex:
            return self.regex.search(event.msg) is not None
        raise NotImplementedError(f"The command has neither 'command' nor 'regex' set. Required one of the two.")

    @abstractmethod
    def process_event(self, ctx: Context, event: NewMsgEvent) -> None:
        pass

    def __call__(self, bot: Bot, accid: int, event: NewMsgEvent) -> None:
        self.process_event(Context(bot, accid, event), event)


class CommandDispatcher:
    def __init__(self):
        self._commands: list[Command] = []

    def add_command(self, command: Command):
        self._commands.append(command)

    def __call__(self, bot: Bot, accid: int, event: NewMsgEvent) -> None:
        for command in self._commands:
            if command.handles_message(event):
                command(bot, accid, event)
                if not command.run_next:
                    break
