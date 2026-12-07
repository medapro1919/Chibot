# Imports
import os
import discord
from discord import app_commands
from discord.ext import commands
from dotenv import load_dotenv

# Configuration
load_dotenv()

TOKEN = os.getenv("BOT_TOKEN")
intents = discord.Intents.default()


# Bot setup
class Chibot(commands.Bot):
    def __init__(self):
        super().__init__(command_prefix=None, intents=intents)

    async def setup_hook(self):
        await self.tree.sync()


bot = Chibot()


# Events
@bot.event
async def on_ready():
    print(f"Chibot is online as {bot.user}!")


# Slash commands
@bot.tree.command(name="help", description="Show all available commands")
async def help_command(interaction: discord.Interaction):
    commands_list = bot.tree.get_commands()

    embed = discord.Embed(title="Chibot Commands", description="Here are all available commands:", color=discord.Color.blurple())
    
    for command in commands_list:
        embed.add_field(name=f"/{command.name}", value=command.description, inline=False)

    await interaction.response.send_message(embed=embed)


@bot.tree.command(name="userinfo", description="Info about the specified user")
async def userinfo(interaction: discord.Interaction, member: discord.Member):

    embed = discord.Embed(title="User Information", description=f"Here is the information on {member.display_name}", color=discord.Color.blurple())

    user_info = {
        "username": member.name,
        "displayname": member.display_name,
        "accountcreated": member.created_at,
        "serverjoined": member.joined_at,
        "userid": member.id
    }

    embed.add_field(name="Username", value=user_info["username"], inline=True)
    embed.add_field(name="Displayname", value=user_info["displayname"], inline=True)
    embed.add_field(name="Account Created", value=user_info["accountcreated"], inline=True)
    embed.add_field(name="Date Joined", value=user_info["serverjoined"], inline=True)
    embed.add_field(name="UserID", value=user_info["userid"], inline=True)

    await interaction.response.send_message(embed=embed)



# Run bot
bot.run(TOKEN)
