import os
import discord
from dotenv import load_dotenv
from discord import app_commands

#Loads variables from .env and retrieves the associated value
load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")

client = discord.Client(intents=discord.Intents.default())

# We map commands names to functions
tree = app_commands.CommandTree(client)


@client.event
async def on_ready():
    await tree.sync()
    print(f"Logged in as {client.user}")

@tree.command(name="ping", description="Check if the bot is running")
@app_commands.allowed_installs(guilds=False, users=True)
@app_commands.allowed_contexts(guilds=True, dms=False, private_channels=True)
async def ping(interaction: discord.Interaction):
    await interaction.response.send_message("Pong!")
    
client.run(TOKEN)