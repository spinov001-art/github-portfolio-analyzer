"""GitHub Portfolio Analyzer — Analyze any developer's GitHub profile in seconds."""
import requests
from collections import Counter
from datetime import datetime
import sys

def analyze_portfolio(username):
    """Analyze a GitHub user's portfolio."""
    repos = requests.get(
        f"https://api.github.com/users/{username}/repos",
        params={"per_page": 100, "sort": "updated"}
    ).json()
    
    if isinstance(repos, dict):
        return {"error": repos.get("message", "Unknown error")}
    
    languages = Counter()
    total_stars = 0
    active_repos = 0
    original = []
    
    for repo in repos:
        if repo["fork"]:
            continue
        original.append(repo)
        if repo["language"]:
            languages[repo["language"]] += 1
        total_stars += repo["stargazers_count"]
        updated = datetime.strptime(repo["updated_at"], "%Y-%m-%dT%H:%M:%SZ")
        if (datetime.now() - updated).days < 90:
            active_repos += 1
    
    most_starred = max(original, key=lambda r: r["stargazers_count"]) if original else None
    
    return {
        "username": username,
        "total_repos": len(original),
        "total_stars": total_stars,
        "top_languages": dict(languages.most_common(5)),
        "active_repos_90d": active_repos,
        "most_starred": most_starred["name"] if most_starred else None,
        "most_starred_stars": most_starred["stargazers_count"] if most_starred else 0,
    }

def get_activity_pattern(username):
    """Analyze coding patterns from public events."""
    events = requests.get(
        f"https://api.github.com/users/{username}/events/public",
        params={"per_page": 100}
    ).json()
    
    hour_counts = Counter()
    day_counts = Counter()
    event_types = Counter()
    
    for event in events:
        dt = datetime.strptime(event["created_at"], "%Y-%m-%dT%H:%M:%SZ")
        hour_counts[dt.hour] += 1
        day_counts[dt.strftime("%A")] += 1
        event_types[event["type"]] += 1
    
    peak_hour = hour_counts.most_common(1)[0] if hour_counts else None
    peak_day = day_counts.most_common(1)[0] if day_counts else None
    
    return {
        "peak_coding_hour": f"{peak_hour[0]}:00 UTC ({peak_hour[1]} events)" if peak_hour else "No data",
        "most_active_day": f"{peak_day[0]} ({peak_day[1]} events)" if peak_day else "No data",
        "top_activities": dict(event_types.most_common(3))
    }

if __name__ == "__main__":
    username = sys.argv[1] if len(sys.argv) > 1 else "torvalds"
    print(f"\n=== Portfolio Analysis: {username} ===\n")
    result = analyze_portfolio(username)
    for k, v in result.items():
        print(f"  {k}: {v}")
    print(f"\n=== Activity Pattern ===\n")
    activity = get_activity_pattern(username)
    for k, v in activity.items():
        print(f"  {k}: {v}")
