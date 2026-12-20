"""Read public feeds for review leads. Never write to the library."""
import argparse
import calendar
import datetime as dt
import http.client
import json
from pathlib import Path
import re
import sys
import urllib.request

FEEDS = {
    "OpenRouter": ("https://openrouter.ai/api/v1/models", "created"),
    "Vercel": ("https://ai-gateway.vercel.sh/v1/models", "released"),
    "Google": ("https://aistudio.google.com/docs/changelog.md", "google"),
    "OpenAI": ("https://developers.openai.com/api/docs/changelog.md", "openai"),
}
for author in ("amazon", "Qwen", "meta-models", "moonshotai", "deepseek-ai", "zai-org"):
    FEEDS["Weights " + author] = (
        f"https://huggingface.co/api/models?author={author}&sort=createdAt&limit=100", author)
MAKERS = {"typesafe-ai": "typesafe", "meta-models": "meta", "deepseek-ai": "deepseek",
          "zai-org": "zai", "mistralai": "mistral", "qwen": "alibaba", "meta-llama": "meta",
          "z-ai": "zai", "moonshotai": "moonshot", "x-ai": "xai"}


def catalog(body, field, start, end):
    hits = set()
    dated = False
    for row in json.loads(body)["data"]:
        stamp = row.get(field)
        if not isinstance(stamp, (int, float)):
            continue
        day = dt.datetime.fromtimestamp(stamp, dt.timezone.utc).date()
        match = re.fullmatch(r"([\w.-]+)/([\w.-]+)(?::[\w.-]+)?", row["id"], re.ASCII)
        if not match:
            continue
        dated = True
        if start <= day <= end and row.get("type", "language") in {
                "language", "speech", "realtime", "transcription", "evaluation"}:
            hits.add(match.groups())
    if not dated:
        raise ValueError("no dated model rows")
    return hits


def uploads(body, author, start, end):
    rows = json.loads(body)
    if not rows:
        raise ValueError("empty author feed")
    hits = set()
    for row in rows:
        owner, model = row["id"].split("/", 1)
        if owner.lower() != author.lower() or not re.fullmatch(r"[A-Za-z0-9_.-]+", model):
            continue
        if start <= dt.date.fromisoformat(row["createdAt"][:10]) <= end:
            hits.add((owner.lower(), model.lower()))
    return hits


def notes(body, maker, start, end):
    hits = set()
    year = day = None
    dated = False
    for line in body.splitlines():
        if line.startswith("## "):
            day = None
            if maker == "openai":
                match = re.match(r"## [A-Za-z]+, (\d{4})", line)
                year = int(match[1]) if match else None
            else:
                match = re.match(r"## (\w+) (\d+), (\d{4})", line)
                if match:
                    day = dt.date(int(match[3]), list(calendar.month_name).index(match[1]), int(match[2]))
        elif line.startswith("### ") and maker == "openai":
            match = re.match(r"### (\w+) (\d+)", line)
            day = (dt.date(year, list(calendar.month_abbr).index(match[1]), int(match[2]))
                   if match and year else None)
        elif day and start <= day <= end:
            pattern = r"`(gemini-[A-Za-z0-9.-]+)`" if maker == "google" else r"Model: ([A-Za-z0-9.-]+)"
            hits.update((maker, model) for model in re.findall(pattern, line))
        dated |= day is not None
    if not dated:
        raise ValueError("no dated sections")
    return hits


def main(root=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--days", type=int, default=14)
    days = parser.parse_args().days
    if not 1 <= days <= 366:
        parser.error("days must be in 1..366")
    end = dt.datetime.now(dt.timezone.utc).date()
    start = end - dt.timedelta(days=days - 1)
    root = root or Path(__file__).resolve().parents[1] / "models"
    known = {(p.parent.name, json.loads(p.read_text(encoding="utf-8"))["id"].lower())
             for p in root.glob("*/*.json")}
    failed = False
    print(f"Review leads only, {start} to {end} UTC. Dates can refer to listings or mentions.")
    for name, (url, field) in FEEDS.items():
        try:
            with urllib.request.urlopen(url, timeout=25) as response:
                body = response.read(8_000_001)
            if len(body) > 8_000_000:
                raise ValueError("feed too large")
            if field in ("google", "openai"):
                parse = notes
            elif field in ("created", "released"):
                parse = catalog
            else:
                parse = uploads
            hits = parse(body.decode(), field, start, end)
        except (http.client.HTTPException, OSError, ValueError, KeyError, AttributeError, TypeError, OverflowError) as exc:
            print(f"UNVERIFIED {name} {url} ({type(exc).__name__})", file=sys.stderr)
            failed = True
            continue
        print(f"{name} {url} ({len(hits)} IDs)")
        for maker, model in sorted(hits):
            key = MAKERS.get(maker, maker)
            if (key, model.lower()) not in known and (key, key + "." + model.lower()) not in known:
                print(f"  {maker}/{model}")
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
