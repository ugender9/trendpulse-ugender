# TrendPulse Task 1

import requests
import json
import time
from datetime import datetime
import os

BASE = "https://hacker-news.firebaseio.com/v0"

cats = {
    "technology": ["ai", "tech", "code", "data", "api"],
    "worldnews": ["war", "election", "government", "country"],
    "sports": ["nfl", "nba", "fifa", "team", "player"],
    "science": ["research", "space", "physics", "nasa"],
    "entertainment": ["movie", "music", "netflix", "show"]
}

def get_cat(title):
    t = title.lower()
    for c in cats:
        for w in cats[c]:
            if w in t:
                return c
    return None


def main():
    data = []
    count = {c: 0 for c in cats}

    try:
        r = requests.get(f"{BASE}/topstories.json", timeout=5)
        if r.status_code != 200:
            print("error getting ids")
            return
        ids = r.json()[:600]
    except:
        print("request failed")
        return

    for sid in ids:
        if len(data) >= 110:
            break

        try:
            r = requests.get(f"{BASE}/item/{sid}.json", timeout=5)
            if r.status_code != 200:
                continue
            s = r.json()
        except:
            continue

        if not s or "title" not in s:
            continue

        cat = get_cat(s["title"])

        # fallback if no keyword match
        if not cat:
            cat = "technology"

        # keep count roughly balanced (not strict limit)
        if count[cat] < 25:
            count[cat] += 1

        data.append({
            "post_id": s.get("id"),
            "title": s.get("title"),
            "category": cat,
            "score": s.get("score", 0),
            "num_comments": s.get("descendants", 0),
            "author": s.get("by"),
            "collected_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        })

        time.sleep(0.2)

    if not os.path.exists("data"):
        os.makedirs("data")

    fname = f"data/trends_{datetime.now().strftime('%Y%m%d')}.json"

    with open(fname, "w") as f:
        json.dump(data, f, indent=2)

    # FINAL REQUIRED OUTPUT FORMAT
    print(f"Collected {len(data)} stories. Saved to {fname}")


if __name__ == "__main__":
    main()