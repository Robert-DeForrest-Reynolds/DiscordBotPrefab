from logging import getLogger, Formatter,  DEBUG, INFO, Logger
from logging.handlers import RotatingFileHandler
from discord import Intents
from discord.ext.commands import Bot as DiscordBot
from sys import argv
from os.path import join
from Dashboard import Dashboard


class UntitledBot:
    def __init__(Self) -> None:
        Self.Token = argv[1]
        Self.KeySelection = argv[2]

        intents = Intents.all()
        intents.message_content = True
        Self.Bot = DiscordBot(command_prefix='.', intents=intents, help_command=None, description='description', case_insensitive=True)
        
        Self.Dashboard = Dashboard

        Self.Admins = [
        ]

        Self.ProtectedGuildIDs = [
        ]

        Self.Logging:Logger = getLogger('discord')
        Self.Logging.setLevel(DEBUG)
        getLogger('discord.http').setLevel(INFO)
        Handler = RotatingFileHandler(
            filename='Mogly.log',
            encoding='utf-8',
            maxBytes=32 * 1024 * 1024,# 32 MiB
            backupCount=5,
        )
        DateTimeFormat = '%Y-%m-%d %H:%M:%S'
        MoglyFormatter = Formatter('[{asctime}] [{levelname:<8}] {name}: {message}', DateTimeFormat, style='{')
        Handler.setFormatter(MoglyFormatter)
        Self.Logging.addHandler(Handler)
        Self.Logging.info("Logger is setup")