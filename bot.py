import os
import discord
from dotenv import load_dotenv

#Loads variables from .env and retrieves the associated value
load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")

client = discord.Client(intents=discord.Intents.default())

@client.event
async def on_ready():
    print(f"Logged in as {client.user}")

client.run(TOKEN)