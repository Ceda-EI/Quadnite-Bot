from quadnite_bot.command import CommandDispatcher
from quadnite_bot.commands.absurdify import AbsurdifyCommand
from quadnite_bot.commands.dice import DiceMatch
from quadnite_bot.commands.echo import EchoCommand
from quadnite_bot.commands.help import HelpCommand
from quadnite_bot.commands.random import CoinCommand, QuestionCommand, WordCommand, WordsCommand
from quadnite_bot.commands.response import ResponseCommands
from quadnite_bot.commands.roleplay import RoleplayCommands

dispatcher = CommandDispatcher()

dispatcher.add_command(EchoCommand())
dispatcher.add_command(AbsurdifyCommand())
dispatcher.add_command(DiceMatch())
dispatcher.add_command(QuestionCommand())
dispatcher.add_command(WordCommand())
dispatcher.add_command(WordsCommand())
dispatcher.add_command(CoinCommand())
dispatcher.add_command(ResponseCommands())
dispatcher.add_command(HelpCommand())
dispatcher.add_command(RoleplayCommands())
