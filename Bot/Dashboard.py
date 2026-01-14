from __future__ import annotations
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from UntitledBot import UntitledBot

from discord import Interaction as DiscordInteraction
from discord import Member as DiscordMember
from discord import Embed
from discord.ui import View
from asyncio import create_task


class Dashboard:
    def __init__(Self, User:DiscordMember, Interaction:DiscordInteraction, Bot:UntitledBot) -> None:
        Self.Bot = Bot
        Self.User = User
        create_task(Self.Send_Panel(User, Interaction))


    async def Send_Panel(Self, Interaction:DiscordInteraction):        
        LogMessage = f"{Self.User.name} called for a dashboard"
        Self.Bot.Logging.log(20, LogMessage)

        PanelView = View(timeout=144000)
        PanelEmbed = Embed(title=f"Hi {Self.User.name}! Weclome to Untitled Bot!")

        await Interaction.message.delete()

        await Interaction.channel.send(view=PanelView, embed=PanelEmbed)

