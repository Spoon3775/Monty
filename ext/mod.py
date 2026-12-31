import discord
from discord.ext import commands

from ext.embed import EmbedHandler # Import embedded message helper
from ext.checks import moderation_cmd_checks # Import pre-check function

class Moderation(commands.Cog): # Bot Moderation commands class
    def __init__(self, bot: commands.Bot):
        self.bot = bot

    # Moderation command pre-check
    async def cog_before_invoke(self, ctx: commands.Context) -> None:
        target = ctx.kwargs.get("member") or ctx.kwargs.get("user")
        if target is None:
            target = next(
                (arg for arg in ctx.args if isinstance(arg, (discord.Member, discord.User))),
                None,
            )
        if target is None:
            return

        action = ctx.command.name if ctx.command else "moderate"
        error = moderation_cmd_checks(ctx, target, action)
        if error is not None:
            raise commands.CheckFailure(error)


    # Moderation commands:
    @commands.guild_only()
    @commands.has_guild_permissions(kick_members = True)
    @commands.hybrid_command(name = "kick", with_app_command = True)
    async def kick(self, ctx, member : discord.Member, *, reason : str):
        await member.kick(reason = f"{ctx.author}: {reason}")

    @commands.guild_only()
    @commands.has_guild_permissions(ban_members = True)
    @commands.hybrid_command(name = "ban", with_app_command = True)
    async def ban(self, ctx, user : discord.User, *, reason : str):
        await ctx.guild.ban(user, delete_message_seconds = 0, reason = f"{ctx.author}: {reason}")

    @commands.guild_only()
    @commands.has_guild_permissions(ban_members = True)
    @commands.hybrid_command(name = "unban", with_app_command = True)
    async def unban(self, ctx, user : discord.User):
        return NotImplementedError
        
    
async def setup(bot: commands.Bot): # Cog creation 
    await bot.add_cog(Moderation(bot))
