import logging

from deltabot_cli import BotCli
from deltachat2 import events

from quadnite_bot.command_registry import dispatcher

def main():
    cli = BotCli("quadnite-bot")

    logging.basicConfig(level=logging.DEBUG)

    cli.on(events.NewMessage)(dispatcher)

    cli.start()
