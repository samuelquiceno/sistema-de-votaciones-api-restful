from APP.Schema.Stats import VotesPerCandidate, TotalVotes

def format_statistics_response(total_votes: int, votes_per_candidate: list, voters_who_voted: int):
    """Formatea la respuesta de estadísticas de votación"""
    stats = []
    for item in votes_per_candidate:
        percentage = (item["votes"] / total_votes * 100) if total_votes > 0 else 0
        stats.append({
            "candidate": item["candidate"],
            "votes": item["votes"],
            "percentage": round(percentage, 2)
        })

    return {
        "total_votes": TotalVotes(total_votes=total_votes),
        "votes_per_candidate": stats,
        "voters_who_voted": voters_who_voted
    }
