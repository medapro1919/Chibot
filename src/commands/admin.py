import discord
from discord import app_commands
from discord.ext import commands
from datetime import datetime, timedelta, timezone


no_permissions = "You do not have permission to do that right now."

class Admin(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    #delete x no of messages in the last x minutes for x user (all optional)
    @app_commands.command(name="purge", description="Delete all messages in the last x minutes or delete the last x messages")
    @app_commands.default_permissions(manage_messages=True)
    @app_commands.checks.has_permissions(manage_messages=True)
    async def purge(self, interaction: discord.Interaction, member: discord.Member = None, amount: int = None, minutes: int = None):
        
        await interaction.response.defer(ephemeral=True)
        now = datetime.now(timezone.utc)

        if (minutes is not None and minutes < 1) or (amount is not None and amount < 1):
            await interaction.followup.send("Not a valid number. Try again.", ephemeral=True)
            return

        purge_options = {"limit": amount, "bulk": True}

        if minutes is not None:
            purge_options["after"] = now - timedelta(minutes=minutes)

        if member is not None:
            def check_user(message):
                return message.author.id == member.id
            purge_options["check"] = check_user

        try:
            deleted = await interaction.channel.purge(**purge_options)
            await interaction.followup.send(f"{interaction.user.mention} deleted {len(deleted)} messages.", ephemeral=True)

        except discord.Forbidden:
            await interaction.followup.send(no_permissions, ephemeral=True)

    #kick specified user for reason
    @app_commands.command(name="kick", description="Kick specified user from the server")
    @app_commands.default_permissions(kick_members=True)
    @app_commands.checks.has_permissions(kick_members=True)
    async def kick(self, interaction: discord.Interaction, member: discord.Member, reason: str = "No reason provided"):
        try:
            await member.kick(reason=reason)
            await interaction.response.send_message(f"{interaction.user.mention} successfully kicked {member.mention}.\nReason: {reason}")
        except discord.Forbidden:
            await interaction.response.send_message(no_permissions, ephemeral=True)
    
    #ban specified user for reason
    @app_commands.command(name="ban", description="Ban specified user from the server")
    @app_commands.default_permissions(ban_members=True)
    @app_commands.checks.has_permissions(ban_members=True)
    async def ban(self, interaction: discord.Interaction, member: discord.Member, reason: str = "No reason provided"):
        try:
            await member.ban(reason=reason)
            await interaction.response.send_message(f"{interaction.user.mention} sucessfully banned {member.mention}.\nReason: {reason}")
        except discord.Forbidden:
            await interaction.response.send_message(no_permissions, ephemeral=True)

    
    #handles missing permissions for the user
    async def cog_app_command_error(self, interaction: discord.Interaction, error: app_commands.AppCommandError):
        if isinstance(error, app_commands.MissingPermissions):
            await interaction.response.send_message("You don't have the required permissions to use this command.", ephemeral=True)


async def setup(bot):
    await bot.add_cog(Admin(bot))
