import os
import discord
from discord import app_commands
from dotenv import load_dotenv
from discord.ext import commands

load_dotenv()

TOKEN = os.getenv("BOT_TOKEN")

intents = discord.Intents.default()
intents.members = True

class Chibot(commands.Bot):
    async def setup_hook(self):
        await self.tree.sync()

bot = Chibot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Chibot is online as {bot.user}!")

@bot.tree.command(name="shutup", description="A very useful command.")
async def shutup(interaction: discord.Interaction):
    await interaction.response.send_message("no")

bot.run(TOKEN)
