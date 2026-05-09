from pathlib import Path
import random

from deltachat2 import NewMsgEvent

from quadnite_bot.command import Command, Context


class BaseRandomCommand(Command):
    filename: str
    def __init__(self):
        file = Path(__file__).resolve().parent.parent / "static" / self.filename
        with open(file) as f:
            self.options = [line.strip() for line in f.readlines()]

    def process_event(self, ctx: Context, event: NewMsgEvent) -> None:
        ctx.reply(random.choice(self.options))


class QuestionCommand(BaseRandomCommand):
    filename = "questions.txt"
    command = "question"


class WordCommand(BaseRandomCommand):
    filename = "words.txt"
    command = "word"


class WordsCommand(BaseRandomCommand):
    filename = "words.txt"
    command = "words"

    def process_event(self, ctx: Context, event: NewMsgEvent) -> None:
        count = 10
        if ctx.args:
            try:
                count = int(ctx.args[0])
            except ValueError:
                ctx.reply(f"{ctx.args[0]!r} is not a number.")
                return

        if count > 50:
            count = 50
            ctx.reply("Number too high. Limiting to 50.")

        ctx.reply("\n".join(random.choices(self.options, k=count)))


class CoinCommand(BaseRandomCommand):
    command = 'coin'
    def __init__(self):
        self.options = ['Heads', 'Tails']
