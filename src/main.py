# Imports
import os
import discord
from discord.ext import commands
from dotenv import load_dotenv

# Configuration
load_dotenv()

TOKEN = os.getenv("BOT_TOKEN")

intents = discord.Intents.default()
intents.message_content = True
intents.members = True


# Bot setup
class Chibot(commands.Bot):
    def __init__(self):
        super().__init__(command_prefix="!", intents=intents)

    async def setup_hook(self):
        await self.load_extension("src.commands.general")
        await self.load_extension("src.commands.admin")

        await self.tree.sync()


bot = Chibot()


# Events
@bot.event
async def on_ready():
    print(f"Chibot is online as {bot.user}!")


# Run bot
bot.run(TOKEN)