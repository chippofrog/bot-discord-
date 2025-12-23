import discord
from discord.ext import commands

from config import TOKEN

from ticket import setup_ticket
from admin import setup_admin

intents = discord.Intents.all()
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"BOT ONLINE | {bot.user}")

setup_ticket(bot)
setup_admin(bot)

bot.run(TOKEN)