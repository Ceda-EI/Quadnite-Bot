import random
import re
import operator

from deltachat2 import NewMsgEvent
from quadnite_bot.command import Command, Context


class DiceMatch(Command):
    regex = re.compile(
        r"""^
       /?                            # optional slash at beginning
       (\d*)d(\d+)                   # num of dice + num of side
       (\s*(kh|kl)\s*(\d+))?         # keep highest / lowest
       (\s*([-+><]|>=|<=)\s*(\d+))?  # modifier for sum / count successes
       $""",
        re.I | re.VERBOSE,
    )

    def process_event(self, ctx: Context, event: NewMsgEvent) -> None:
        if not ctx.match:
            return
        num_dice = int(ctx.match.group(1) or 1)
        dice_sides = int(ctx.match.group(2))
        if num_dice > 50:
            ctx.reply("Maximum of 50 dice allowed")

        if dice_sides > 1000:
            ctx.reply("Number of sides must be 1000 or lower")
        rolls = [random.randint(1, dice_sides) for _ in range(num_dice)]

        message = "\n".join(
            f"You rolled a D{dice_sides} and got a {roll}" for roll in rolls
        )
        message += "\n\n"

        keep = ctx.match.group(4)
        if keep:
            keep_count = int(ctx.match.group(5))
            rolls = sorted(rolls, reverse=keep=="kh")[:keep_count]

        modifier = ctx.match.group(7)
        modifier_value = ctx.match.group(8)
        if modifier_value:
            modifier_value = int(modifier_value)
        else:
            modifier_value = 0
        if modifier in [None, "+", "-"]:
            total = sum(rolls)
            if modifier == "+":
                total += modifier_value
            elif modifier == "-":
                total -= modifier_value
            message += f"Total = {total}"
        elif modifier in [">", "<", "<=", ">="]:
            successes = 0
            op_map = {
                ">": operator.gt,
                "<": operator.lt,
                ">=": operator.ge,
                "<=": operator.le,
            }
            for roll in rolls:
                if op_map[modifier](roll, modifier_value):
                    successes += 1

            message += f"You got {successes} successes."

        ctx.reply(message)
