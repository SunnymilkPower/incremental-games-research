"""Build unified deduplicated candidate list (85 original + 25 backfill = 110)."""
import json, os

ORIG_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "data", "games.json")
OUT_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "data", "candidates.json")

BACKFILL = [
    ("3107330", "Nodebuster", "backfill_2024_short"),
    ("3361470", "Digseum", "backfill_2024_short"),
    ("1988550", "To The Core", "backfill_2023_short"),
    ("3769130", "Keep on Mining!", "backfill_2025_short"),
    ("3694480", "A Game About Feeding A Black Hole", "backfill_2025_short"),
    ("2864890", "Magic Research 2", "backfill_2024_long"),
    ("2471100", "Unnamed Space Idle", "backfill_2023_long"),
    ("1546320", "Your Chronicle", "backfill_classic_long"),
    ("1353300", "Idle Slayer", "backfill_classic_long"),
    ("1877960", "Trimps", "backfill_classic_long"),
    ("2619650", "Cauldron", "backfill_2025_short"),
    ("2905170", "Magic Archery", "backfill_2024_short"),
    ("2666510", "Rusty's Retirement", "backfill_2024_desktop"),
    ("3416070", "Ropuka's Idle Island", "backfill_2025_desktop"),
    ("616110", "SPACEPLAN", "backfill_classic_short"),
    ("3121470", "Chroma Zero", "backfill_2025_long"),
    ("3606890", "Upload Labs", "backfill_2025_long"),
    ("1690710", "Incremental Epic Hero 2", "backfill_classic_long"),
    ("2843640", "Idle Colony", "backfill_2024_short"),
    ("3767740", "Outhold", "backfill_2025_short"),
    ("1812820", "Bitburner", "backfill_classic_long"),
    ("3925760", "Unfair Flips", "backfill_2025_short"),
    ("2460660", "A Dark Room", "backfill_classic_long"),
    ("3503440", "Astro Prospector", "backfill_2025_short"),
    ("3593780", "Lumberjacked", "backfill_2025_short"),
]

orig = json.load(open(ORIG_PATH, encoding="utf-8"))["games"]
seen = {}
for g in orig:
    aid = str(g["appid"])
    if aid not in seen:
        seen[aid] = {
            "appid": aid,
            "orig_name": g["name"],
            "source": "orig_repo",
            "orig_tier": g.get("tier"),
            "orig_score": g.get("score"),
        }

for aid, name, src in BACKFILL:
    if aid not in seen:
        seen[aid] = {
            "appid": aid,
            "orig_name": name,
            "source": src,
            "orig_tier": None,
            "orig_score": None,
        }

os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
out = {"count": len(seen), "candidates": list(seen.values())}
with open(OUT_PATH, "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=2)
print(f"Wrote {len(seen)} unique candidates to {OUT_PATH}")
