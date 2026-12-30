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


def create_breakdown_embed(
    player: str,
    breakdown: dict,
    current: dict | None = None
) -> discord.Embed:

    is_projected = current is not None

    sorted_teams = sorted(
        breakdown.items(),
        key=lambda item: item[1]["wins"],
        reverse=True
    )

    embed = discord.Embed(
        title=(
            f"🏀 {player}'s Projected Breakdown"
            if is_projected
            else f"🏀 {player}'s Team Breakdown"
        ),
        color=discord.Color.blue() if is_projected else discord.Color.orange()
    )

    total_points = 0
    total_difference = 0
    lines = []
    bonuses = []

    for team, stats in sorted_teams:
        wins = stats["wins"]
        losses = stats["losses"]
        points = stats["points"]
        cup_points = stats["cup_points"]

        total_points += points + cup_points

        if current is not None:
            difference = points - current[team]["points"]
            total_difference += difference

            lines.append(
                f"**{team} ({current[team]['wins']}-{current[team]['losses']})**\n"
                f"{wins} projected wins • {points} pts ({difference:+d})"
            )
        else:
            lines.append(
                f"**{points} pts** | {team} ({wins}-{losses})"
            )

        if cup_points:
            bonuses.append(
                f"🏆 NBA Cup Winner — {team} (+{cup_points} pts)"
            )

    embed.description = ("\n\n" if is_projected else "\n").join(lines)

    if bonuses:
        embed.add_field(
            name="Bonuses",
            value="\n".join(bonuses),
            inline=False
        )

    if is_projected:
        embed.set_footer(
            text=f"Projected total: {total_points} pts ({total_difference:+d})"
        )
    else:
        embed.set_footer(text=f"Total: {total_points} points")

    return embed