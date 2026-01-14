from discord import Game as DiscordGame
from discord import Interaction as DiscordInteraction
from discord import Member as DiscordMember
from discord.ext.commands import Context as DiscordContext

from Dashboard import Dashboard
from UntitledBot import UntitledBot


Untitled:UntitledBot = UntitledBot()


@Untitled.Bot.event
async def on_ready() -> None:
    LogMessage = f"{Untitled.Bot.user} has connected to Discord!"
    Untitled.Logging.log(20, LogMessage)

    await Untitled.Bot.change_presence(activity=DiscordGame('.Untitled'))


@Untitled.Bot.command(aliases=["Untitled"])
async def Send_Dashboard(InitialContext:DiscordContext) -> None:
    if InitialContext.guild.id not in Untitled.ProtectedGuildIDs: return
    User = InitialContext.message.author
    Dashboard(User, InitialContext, Untitled)


@Untitled.Bot.command(name="sync")
async def sync(Context:DiscordContext):
    if Context.message.author.id not in Untitled.Admins: return
    await Untitled.Bot.tree.sync()


Untitled.Bot.run(Untitled.Token)