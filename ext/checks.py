import discord
from discord.ext import commands

# Non-command-based functions:
def moderation_cmd_checks(ctx : commands.Context, target : discord.Member | discord.User, action : str) -> str | None:
    if ctx.guild is None: # Command is run outside of a guild
        return "Command can only be used in the server."
    elif target.id == ctx.author.id: # Command is run against the author
        return f"You cannot {action} yourself."
    elif target.id == ctx.guild.me.id: # Command is run against the bot its self
        return "I cannot {action} myself (Nice try)."

# Command-based functions:
class Checks(commands.Cog):
    def __init__(self, bot : commands.Bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_member_join(self, member : discord.Member):
        if member.bot:
            return
        # Alt-account checks

    