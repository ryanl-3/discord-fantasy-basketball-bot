import os
import discord
from dotenv import load_dotenv
from discord import app_commands

import asyncio
from nba import get_standings, get_cup_winner
from scoring import (
    calculate_leaderboard,
    calculate_breakdown,
    project_standings,
)
from teams import TEAM_OWNERSHIP
from embeds import create_standings_embed, create_breakdown_embed
import requests

PLAYER_CHOICES = [
    app_commands.Choice(name=name, value=name)
    for name in TEAM_OWNERSHIP
]

#Loads variables from .env and retrieves the associated value
load_dotenv()
TOKEN = os.getenv("DISCORD_TOKEN")

client = discord.Client(intents=discord.Intents.default())

# We map commands names to functions
tree = app_commands.CommandTree(client)

async def fetch_data(interaction: discord.Interaction):
    try:
        records, cup_winner = await asyncio.gather(
            asyncio.to_thread(get_standings),
            asyncio.to_thread(get_cup_winner)
        )

        return records, cup_winner

    except requests.exceptions.RequestException as e:
        print(f"NBA API request failed: {e}")

        await interaction.followup.send(
            "⚠️ NBA data is currently unavailable. Please try again later."
        )

        return None

@client.event
async def on_ready():
    print(f"Logged in as {client.user}")
    synced = await tree.sync()
    print("Synced commands:", [cmd.name for cmd in synced])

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

    data = await fetch_data(interaction)

    if data is None:
        return

    records, cup_winner = data

    leaderboard = calculate_leaderboard(
        records, TEAM_OWNERSHIP, cup_winner
    )

    embed = create_standings_embed(leaderboard)

    await interaction.followup.send(embed=embed)
    
@tree.command(name="breakdown", description="View a player's team breakdown")
@app_commands.allowed_installs(guilds=False, users=True)
@app_commands.allowed_contexts(guilds=True, dms=False, private_channels=True)
@app_commands.describe(player="Select a player")
@app_commands.choices(player=PLAYER_CHOICES)
async def breakdown(interaction: discord.Interaction, player: str):
    await interaction.response.defer()

    data = await fetch_data(interaction)

    if data is None:
        return

    records, cup_winner = data

    team_breakdown = calculate_breakdown(
        records, TEAM_OWNERSHIP[player], cup_winner
    )

    embed = create_breakdown_embed(player, team_breakdown)

    await interaction.followup.send(embed=embed)
    
@tree.command(name="projected", description="View projected fantasy standings")
@app_commands.allowed_installs(guilds=False, users=True)
@app_commands.allowed_contexts(guilds=True, dms=False, private_channels=True)
async def projected(interaction: discord.Interaction):
    await interaction.response.defer()

    data = await fetch_data(interaction)

    if data is None:
        return

    records, cup_winner = data
    projected_records = project_standings(records)

    current = calculate_leaderboard(
        records, TEAM_OWNERSHIP, cup_winner
    )

    projected_scores = calculate_leaderboard(
        projected_records, TEAM_OWNERSHIP, cup_winner
    )

    embed = create_standings_embed(projected_scores, current)

    await interaction.followup.send(embed=embed)
    
@tree.command(name="projected_breakdown", description="View a player's projected team breakdown")
@app_commands.allowed_installs(guilds=False, users=True)
@app_commands.allowed_contexts(guilds=True, dms=False, private_channels=True)
@app_commands.describe(player="Select a player")
@app_commands.choices(player=PLAYER_CHOICES)
async def projected_breakdown(interaction: discord.Interaction, player: str):
    await interaction.response.defer()

    data = await fetch_data(interaction)

    if data is None:
        return

    records, cup_winner = data
    projected_records = project_standings(records)

    current = calculate_breakdown(
        records, TEAM_OWNERSHIP[player], cup_winner
    )

    projected = calculate_breakdown(
        projected_records, TEAM_OWNERSHIP[player], cup_winner
    )

    embed = create_breakdown_embed(player, projected, current)

    await interaction.followup.send(embed=embed)
    
client.run(TOKEN)
