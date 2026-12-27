import discord
from discord.ext import commands

from ext.embed import EmbedHandler

class Moderation(commands.Cog): # Bot Moderation commands class
    def __init__(self, bot: commands.Bot):
        self.bot = bot

    
    
async def setup(bot: commands.Bot): # Cog creation 
    await bot.add_cog(Moderation(bot))
