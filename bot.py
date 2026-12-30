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
from embeds import create_standings_embed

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

async def fetch_data() -> tuple[dict, str | None]:
    records, cup_winner = await asyncio.gather(
        asyncio.to_thread(get_standings),
        asyncio.to_thread(get_cup_winner)
    )

    return records, cup_winner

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
async def standings(interaction: discord.Interaction):
    await interaction.response.defer()

    records, cup_winner = await fetch_data()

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

    records, cup_winner = await fetch_data()

    team_breakdown = calculate_breakdown(
        records, TEAM_OWNERSHIP[player], cup_winner
    )
    
    sorted_teams = sorted(
        team_breakdown.items(),
        key=lambda item: item[1]["wins"],
        reverse=True
    )
    
    embed = discord.Embed(
        title=f"🏀 {player}'s Team Breakdown",
        color=discord.Color.orange()
    )

    total_points = 0
    lines = []
    bonuses = []

    for team, stats in sorted_teams:
        wins = stats["wins"]
        losses = stats["losses"]
        points = stats["points"]
        cup_points = stats["cup_points"]

        total_points += points + cup_points

        lines.append(
            f"**{points} pts** | {team} ({wins}-{losses})"
        )

        if cup_points:
            bonuses.append(
                f"🏆 NBA Cup Winner — {team} (+{cup_points} pts)"
            )

    embed.description = "\n".join(lines)

    if bonuses:
        embed.add_field(
            name="Bonuses",
            value="\n".join(bonuses),
            inline=False
        )

    embed.set_footer(text=f"Total: {total_points} points")

    await interaction.followup.send(embed=embed)
    
async def projected(interaction: discord.Interaction):
    await interaction.response.defer()

    records, cup_winner = await fetch_data()
    projected_records = project_standings(records)

    current = calculate_leaderboard(
        records, TEAM_OWNERSHIP, cup_winner
    )

    projected_scores = calculate_leaderboard(
        projected_records, TEAM_OWNERSHIP, cup_winner
    )

    embed = create_standings_embed(projected_scores, current)

    await interaction.followup.send(embed=embed)
    
@tree.command(name="projected_breakdown",
              description="View a player's projected team breakdown")
@app_commands.allowed_installs(guilds=False, users=True)
@app_commands.allowed_contexts(guilds=True, dms=False, private_channels=True)
@app_commands.describe(player="Select a player")
@app_commands.choices(player=PLAYER_CHOICES)
async def projected_breakdown(interaction: discord.Interaction, player: str):
    await interaction.response.defer()

    records, cup_winner = await fetch_data()
    projected_records = project_standings(records)

    current = calculate_breakdown(
        records, TEAM_OWNERSHIP[player], cup_winner
    )

    projected = calculate_breakdown(
        projected_records, TEAM_OWNERSHIP[player], cup_winner
    )

    sorted_teams = sorted(
        projected.items(),
        key=lambda item: item[1]["wins"],
        reverse=True
    )

    embed = discord.Embed(
        title=f"🏀 {player}'s Projected Breakdown",
        color=discord.Color.blue()
    )

    total_points = 0
    total_difference = 0
    lines = []
    bonuses = []

    for team, stats in sorted_teams:
        wins = current[team]["wins"]
        losses = current[team]["losses"]

        projected_wins = stats["wins"]
        projected_points = stats["points"]
        cup_points = stats["cup_points"]

        difference = projected_points - current[team]["points"]

        total_points += projected_points + cup_points
        total_difference += difference

        lines.append(
            f"**{team} ({wins}-{losses})**\n"
            f"{projected_wins} projected wins • "
            f"{projected_points} pts ({difference:+d})"
        )

        if cup_points:
            bonuses.append(
                f"🏆 NBA Cup Winner — {team} (+{cup_points} pts)"
            )

    embed.description = "\n\n".join(lines)

    if bonuses:
        embed.add_field(
            name="Bonuses",
            value="\n".join(bonuses),
            inline=False
        )

    embed.set_footer(
        text=f"Projected total: {total_points} pts ({total_difference:+d})"
    )

    await interaction.followup.send(embed=embed)
    
client.run(TOKEN)