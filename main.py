import os
import discord
from database import database

TOKEN = os.getenv("DISCORD_TOKEN")

if not TOKEN:
    raise RuntimeError("Ultra Reward token is missing!")

intents = discord.Intents.default()

bot = discord.Client(intents=intents)


@bot.event
async def on_ready():
    print(f"Ultra Reward is online as {bot.user}!")


bot.run(TOKEN)
