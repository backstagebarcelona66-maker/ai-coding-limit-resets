"""Fetch the reset data from QuotaTick and refresh data/ and the summary in README.md.

Run daily by .github/workflows/update.yml; only real changes get committed.
"""
import csv
import io
import json
import re
import urllib.request
from datetime import datetime, timezone

BASE = "https://quotatick.com/reports/resets"
UA = {"user-agent": "ai-coding-limit-resets (GitHub Actions)"}


def get(url: str) -> str:
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
        return r.read().decode("utf-8")


data = json.loads(get(BASE + ".json"))
data.pop("generatedAt", None)  # changes on every request: would mean a commit a day
rows = list(csv.DictReader(io.StringIO(get(BASE + ".csv"))))
if not rows or not data.get("resets"):
    raise SystemExit("empty data: nothing written")

with open("data/resets.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
    f.write("\n")
with open("data/resets.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()), lineterminator="\n")
    w.writeheader()
    w.writerows(rows)

names = {t["slug"]: t["name"] for t in data["tools"]}
by_tool: dict[str, list[str]] = {}
for r in rows:
    by_tool.setdefault(r["tool"], []).append(r["reset_at_utc"])


def day(iso: str) -> str:
    return datetime.fromisoformat(iso.replace("Z", "+00:00")).astimezone(timezone.utc).strftime("%Y-%m-%d")


lines = ["| Tool | Resets | First | Latest |", "| --- | ---: | --- | --- |"]
for slug, at in sorted(by_tool.items(), key=lambda x: -len(x[1])):
    at.sort()
    lines.append(f"| {names.get(slug, slug)} | {len(at)} | {day(at[0])} | {day(at[-1])} |")
lines.append("")
lines.append(f"{len(rows)} resets in all. Charts, patterns and every reset with its source: "
             "[quotatick.com/en/reports/resets](https://quotatick.com/en/reports/resets).")
summary = "\n".join(lines)

readme = open("README.md", encoding="utf-8").read()
readme = re.sub(r"(<!-- summary -->\n).*?(<!-- /summary -->)", lambda m: m.group(1) + summary + "\n" + m.group(2),
                readme, flags=re.S)
open("README.md", "w", encoding="utf-8").write(readme)
print(f"{len(rows)} resets, {len(by_tool)} tools")
