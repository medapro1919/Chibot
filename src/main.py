# Imports
import os
import discord
from discord import app_commands
from discord.ext import commands
from dotenv import load_dotenv
from datetime import datetime, timedelta, timezone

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
no_permissions = "You do not have permission to do that right now."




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
async def userinfo(interaction: discord.Interaction, member: discord.Member = None):

    if member is None:
        member = interaction.user

    embed = discord.Embed(title="User Information", description=f"Here is the information on {member.mention}", color=discord.Color.blurple())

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

    await interaction.response.send_message(content=member.mention, embed=embed)

@bot.tree.command(name="purge", description="Delete all messages in the last x minutes or delete the last x messages")
@app_commands.checks.has_permissions(manage_messages=True)
async def purge(interaction: discord.Interaction, member : discord.Member = None, amount : int = None, minutes: int = None):

    await interaction.response.defer(ephemeral=True)
    now = datetime.now(timezone.utc)

    if (minutes is not None and minutes < 1) or (amount is not None and amount < 1):
        await interaction.followup.send("Not a valid number. Try again.", ephemeral=True)
        return

    purge_options = {"limit": amount, "bulk" : True}
    if minutes is not None:
        purge_options["after"] = now - timedelta(minutes=minutes)
    if member is not None:
        def check_user(message):
            return message.author.id == member.id
        purge_options["check"] = check_user

    try:
        deleted = await interaction.channel.purge(**purge_options)
        await interaction.followup.send(f"Deleted {len(deleted)} messages.", ephemeral=True)
        
    except discord.Forbidden:
        await interaction.followup.send(f"{no_permissions}", ephemeral=True)




# Run bot
bot.run(TOKEN)
