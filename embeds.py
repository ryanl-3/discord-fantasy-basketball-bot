import discord

MEDALS = ["🥇", "🥈", "🥉"]


def create_standings_embed(
    leaderboard: dict,
    current: dict | None = None
) -> discord.Embed:

    is_projected = current is not None

    sorted_leaderboard = sorted(
        leaderboard.items(),
        key=lambda item: item[1],
        reverse=True
    )

    embed = discord.Embed(
        title=(
            "🏀 Projected Fantasy Standings"
            if is_projected
            else "🏀 Fantasy Basketball Standings"
        ),
        color=discord.Color.blue() if is_projected else discord.Color.orange()
    )

    previous_points = None
    rank = 0

    for i, (name, points) in enumerate(sorted_leaderboard):
        if points != previous_points:
            rank = i

        previous_points = points

        if is_projected:
            difference = points - current[name]
            value = f"**{points} pts** ({difference:+d})"
        else:
            value = f"{points} points"

        embed.add_field(
            name=f"{MEDALS[rank]} {name}",
            value=value,
            inline=False
        )

    if is_projected:
        embed.set_footer(
            text="Based on current win percentages • Includes NBA Cup"
        )

    return embed