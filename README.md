# GitHub Portfolio Analyzer

Analyze any developer's GitHub profile in seconds — using only the free GitHub API.

**No API key required** for basic analysis (60 requests/hour). Add a token for 5,000 req/hour.

## What It Does

- Counts original repos (excludes forks)
- Identifies top programming languages
- Calculates total stars
- Finds most-starred repo
- Shows active repos (updated in last 90 days)
- Analyzes coding patterns (peak hours, most active days)
- Compares two developers side by side

## Quick Start

```bash
pip install requests
python analyzer.py torvalds
```

Output:
```
=== Portfolio Analysis: torvalds ===

  username: torvalds
  total_repos: 7
  total_stars: 188000+
  top_languages: {'C': 3}
  active_repos_90d: 2
  most_starred: linux

=== Activity Pattern ===

  peak_coding_hour: 19:00 UTC (12 events)
  most_active_day: Wednesday (8 events)
  top_activities: {'PushEvent': 45, 'CreateEvent': 5}
```

## Use Cases

- **Recruiters**: Screen candidates before interviews
- **Open source maintainers**: Find active contributors
- **Developers**: Audit your profile before job hunting
- **Teams**: Track activity across repos

## API Limits

| Mode | Rate Limit |
|------|-----------|
| No auth | 60 req/hour |
| With token | 5,000 req/hour |

Add a token:
```python
headers = {"Authorization": "token ghp_your_token_here"}
```

## Related Tools

- [Free APIs Collection](https://github.com/Spinov001/free-apis-you-didnt-know-about) — 50+ free APIs
- [npm Health Check](https://github.com/Spinov001/npm-health-check) — Audit npm packages
- [OpenAlex Research Tools](https://github.com/Spinov001/openalex-research-tools) — Search 250M+ papers


## Related Projects

- [Free Security APIs Toolkit](https://github.com/spinov001-art/free-security-apis-toolkit) — VirusTotal, Shodan, WHOIS, HIBP APIs
- [Awesome Web Scraping 2026](https://github.com/spinov001-art/awesome-web-scraping-2026) — Curated list of scraping tools
- [Free APIs Collection](https://github.com/spinov001-art/free-apis-you-didnt-know-about) — 200+ free APIs by category
- [npm Health Check](https://github.com/spinov001-art/npm-health-check) — Audit npm packages

> **Hire me:** [spinov001-art.github.io](https://spinov001-art.github.io) | Spinov001@gmail.com

## Author

Built by [Aleksej Spinov](https://dev.to/0012303) — exploring every free API. Need a technical writer for your developer blog? Email: Spinov001@gmail.com

## License

MIT
