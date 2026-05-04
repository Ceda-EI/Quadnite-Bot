from quadnite_bot.command import CommandDispatcher
from quadnite_bot.commands.echo import EchoCommand

dispatcher = CommandDispatcher()

dispatcher.add_command(EchoCommand())
