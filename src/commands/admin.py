import discord
from discord import app_commands
from discord.ext import commands
from datetime import datetime, timedelta, timezone


no_permissions = "You do not have permission to do that right now."


class Admin(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(
        name="purge",
        description="Delete all messages in the last x minutes or delete the last x messages"
    )
    @app_commands.checks.has_permissions(manage_messages=True)
    async def purge(
        self,
        interaction: discord.Interaction,
        member: discord.Member = None,
        amount: int = None,
        minutes: int = None
    ):
        await interaction.response.defer(ephemeral=True)

        now = datetime.now(timezone.utc)

        if (minutes is not None and minutes < 1) or (amount is not None and amount < 1):
            await interaction.followup.send(
                "Not a valid number. Try again.",
                ephemeral=True
            )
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

            await interaction.followup.send(
                f"Deleted {len(deleted)} messages.",
                ephemeral=True
            )

        except discord.Forbidden:
            await interaction.followup.send(
                no_permissions,
                ephemeral=True
            )


async def setup(bot):
    await bot.add_cog(Admin(bot))
