import os
import discord
from dotenv import load_dotenv
from discord import app_commands

import asyncio
from nba import get_standings
from scoring import calculate_leaderboard
from teams import TEAM_OWNERSHIP

#Loads variables from .env and retrieves the associated value
load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")

client = discord.Client(intents=discord.Intents.default())

# We map commands names to functions
tree = app_commands.CommandTree(client)


@client.event
async def on_ready():
    print(f"Logged in as {client.user}")

#Registers the ping command 
@tree.command(name="ping", description="Check if the bot is running")
@app_commands.allowed_installs(guilds=False, users=True)
@app_commands.allowed_contexts(guilds=True, dms=False, private_channels=True)
async def ping(interaction: discord.Interaction):
    await interaction.response.send_message("Pong!")

#Registers the standings command     
@tree.command(name="standings", description="View fantasy basketball standings")
@app_commands.allowed_installs(guilds=False, users=True)
@app_commands.allowed_contexts(guilds=True, dms=False, private_channels=True)
async def standings(interaction: discord.Interaction):
    await interaction.response.defer()

    records = await asyncio.to_thread(get_standings)
    leaderboard = calculate_leaderboard(records, TEAM_OWNERSHIP)
    
    sorted_leaderboard = sorted(
        leaderboard.items(),
        key=lambda item: item[1],
        reverse=True
    )
    
    embed = discord.Embed(
        title="🏀 Fantasy Basketball Standings",
        color=discord.Color.orange()
    )
    
    medals = ["🥇", "🥈", "🥉"]
    
    previous_points = None
    rank = 0

    for i, (name, points) in enumerate(sorted_leaderboard):
        if points != previous_points:
            rank = i
            
        previous_points = points

        
        embed.add_field(
            name=f"{medals[rank]} {name}",
            value=f"{points} points",
            inline=False
        )
    await interaction.followup.send(embed=embed)
    
client.run(TOKEN)