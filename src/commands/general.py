import discord
from discord import app_commands
from discord.ext import commands


class General(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(name="ping", description="Check if the bot is online")
    async def ping(self, interaction: discord.Interaction):
        latency = round(self.bot.latency * 1000)
        await interaction.response.send_message(f"Latency is: {latency} ms")

    @app_commands.command(name="help", description="Show all available commands")
    async def help_command(self, interaction: discord.Interaction):
        commands_list = self.bot.tree.get_commands()

        embed = discord.Embed(
            title="Chibot Commands",
            description="Here are all available commands:",
            color=discord.Color.blurple()
        )

        for command in commands_list:
            embed.add_field(
                name=f"/{command.name}",
                value=command.description,
                inline=False
            )

        await interaction.response.send_message(embed=embed)

    @app_commands.command(name="userinfo", description="Info about the specified user")
    async def userinfo(
        self,
        interaction: discord.Interaction,
        member: discord.Member = None
    ):
        if member is None:
            member = interaction.user

        embed = discord.Embed(
            title="User Information",
            description=f"Here is the information on {member.mention}",
            color=discord.Color.blurple()
        )

        user_info = {
            "username": member.name,
            "displayname": member.display_name,
            "accountcreated": member.created_at.strftime("%d-%m-%Y %H:%M:%S UTC"),
            "serverjoined": member.joined_at.strftime("%d-%m-%Y %H:%M:%S UTC"),
            "userid": member.id
        }

        embed.add_field(name="Username", value=user_info["username"], inline=True)
        embed.add_field(name="Display name", value=user_info["displayname"], inline=True)
        embed.add_field(name="Account Created", value=user_info["accountcreated"], inline=True)
        embed.add_field(name="Date Joined", value=user_info["serverjoined"], inline=True)
        embed.add_field(name="User ID", value=user_info["userid"], inline=True)

        await interaction.response.send_message(
            content=member.mention,
            embed=embed
        )


async def setup(bot):
    await bot.add_cog(General(bot))
