"""Shortlist local logo references by technique, diversifying industries."""
import argparse
import json
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("techniques", nargs="*")
    parser.add_argument("--list", action="store_true")
    parser.add_argument("--library", type=Path, help="Directory containing catalog.json and svg/")
    parser.add_argument("--limit", type=int, default=6)
    parser.add_argument("--exclude", action="append", default=[], help="Comma-separated brands to skip")
    args = parser.parse_args()
    library = args.library or (Path.home() / ".codex/logo-sources/kaankiziltug/logo-design-skill"
               / "skills/logo-design/assets/library")
    catalog = library / "catalog.json"
    if not catalog.is_file():
        parser.error("Missing catalog. Install the optional reference library or use --library DIR (see docs/setup.md).")
    rows = json.loads(catalog.read_text(encoding="utf-8"))
    tags = {tag for row in rows for tag in row["techniques"]}
    types = {row["mark_type"] for row in rows}
    if args.list:
        print("Techniques:", ", ".join(sorted(tags)))
        print("Mark types:", ", ".join(sorted(types)))
        return
    if not args.techniques or args.limit < 1 or set(args.techniques) - tags - types:
        parser.error("Choose techniques or mark types from --list and a positive limit")

    used = {name.strip().casefold() for group in args.exclude for name in group.split(",")}
    for tag in dict.fromkeys(args.techniques):
        pool = [r for r in rows if (tag in r["techniques"] or tag == r["mark_type"])
                and r["brand"].casefold() not in used
                and (library / "svg" / r["file"]).is_file()]
        pool.sort(key=lambda r: not r.get("exemplary"))
        industries = set()
        selected = []
        for diverse in (True, False):
            for row in pool:
                if len(selected) >= args.limit:
                    break
                brand = row["brand"].casefold()
                if brand in used or (diverse and row["industry"] in industries):
                    continue
                used.add(brand)
                industries.add(row["industry"])
                selected.append(row)
        print(f"{tag}: {len(selected)} selected / {len(pool)} matching files")
        for row in selected:
            print(row["brand"], row["industry"], library / "svg" / row["file"], sep=" | ")


if __name__ == "__main__":
    main()
