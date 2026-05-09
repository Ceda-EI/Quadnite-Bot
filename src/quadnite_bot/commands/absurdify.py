import random

from deltachat2 import NewMsgEvent

from quadnite_bot.command import Command, Context

def _absurdify(text):
    return "".join(
        random.choice([char.upper(), char.lower()]) for char in text
    )

class AbsurdifyCommand(Command):
    command = "absurdify"

    def process_event(self, ctx: Context, event: NewMsgEvent) -> None:
        ctx.reply(_absurdify(ctx.params))
