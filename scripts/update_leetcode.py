
import requests
from pathlib import Path

USERNAME = "akshithaa_04"
README = Path("README.md")

query = """
query userProfile($username: String!) {
    matchedUser(username: $username) {
        submitStats {
            acSubmissionNum {
                difficulty
                count
            }
        }
    }
}
"""

response = requests.post(
    "https://leetcode.com/graphql",
    json={
        "query": query,
        "variables": {"username": USERNAME}
    },
    headers={"Content-Type": "application/json"},
    timeout=20
)
response.raise_for_status()

data = response.json()["data"]["matchedUser"]["submitStats"]["acSubmissionNum"]

stats = {item["difficulty"]: item["count"] for item in data}

easy = stats.get("Easy", 0)
medium = stats.get("Medium", 0)
hard = stats.get("Hard", 0)
total = stats.get("All", easy + medium + hard)

table = f"""| EASY | MEDIUM | HARD | TOTAL |
|:---:|:---:|:---:|:---:|
| {easy} | {medium} | {hard} | {total} |"""

content = README.read_text(encoding="utf-8")

start = "<!-- LEETCODE-STATS-START -->"
end = "<!-- LEETCODE-STATS-END -->"

before, remainder = content.split(start, 1)
_, after = remainder.split(end, 1)

README.write_text(
    before + start + "\n" + table + "\n" + end + after,
    encoding="utf-8"
)

print(f"Updated: Easy={easy}, Medium={medium}, Hard={hard}, Total={total}")
