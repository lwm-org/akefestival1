#!/usr/bin/env python3
"""Check the content repository before it is merged.

Standard library only. Checks that every JSON file parses, every Markdown file
has frontmatter, each collection entry carries its required fields, no file
contains an em-dash, and every /images/... reference exists under public/.
Exits 1 and lists every problem when anything fails.
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EM_DASH = chr(0x2014)

REQUIRED = {
    "editions": ["year", "city", "held_online", "theme", "dates", "status", "edition_number"],
    "strands": ["id", "name", "short", "description", "order"],
    "sessions": ["title", "edition_year", "city", "strand_ref", "day", "start", "end", "people", "description", "recording_url", "status"],
    "guests": ["name", "role", "edition_year", "city", "bio", "book", "session_refs", "portrait"],
    "books": ["title", "author", "edition_year", "session_ref", "host", "cover", "blurb", "buy_url", "recording_url"],
    "review_issues": ["year", "volume", "price_ngn_minor", "cover_image", "cover_quote", "interviewee", "inside", "description_sentence", "buy_url", "buy_email"],
    "recordings": ["edition_year", "theme", "playlist_url", "count", "featured", "items", "not_yet_text"],
    "posts": ["title", "date", "city", "excerpt", "image", "tags"],
    "press": ["kind", "title", "date", "summary", "file_url", "outlet"],
    "gallery": ["year", "title", "intro", "photos"],
    "partners": ["name", "kind", "tier", "city", "logo", "url", "blurb", "order"],
    "team": ["name", "role", "group", "bio"],
    "venues": ["id", "city", "name", "address", "map_note", "travel", "hotels", "accessibility"],
    "tickets": ["city", "name", "includes", "note", "price_display", "status", "add_ons", "price_minor", "currency", "takes_add_ons", "add_on", "highlight"],
    "products": ["name", "slug", "category", "price_ngn_minor", "price_gbp_minor", "colours", "sizes", "label", "description", "details", "images", "shops", "featured"],
    "delivery_options": ["shop", "option", "price_minor", "currency", "note", "free_from_minor"],
    "faqs": ["group", "question", "answer"],
    "pages": ["route", "title", "tab_title", "description", "city", "side_menu", "hero", "blocks"],
    "forms": ["id", "fields", "messages"],
    "emails": ["id", "subject", "preview", "footer"],
}
SPECIAL = {
    "recordings/_channel.json": ["channel_url"],
    "data/site.json": ["name", "short_name", "tab_title_pattern", "seo_description", "welcome_lines", "topbar", "footer", "on_this_page", "labels", "not_found"],
    "data/nav.json": ["lagos_menu", "london_menu", "festivals_panel", "london_submenu", "mobile_card", "phone_bottom_bar"],
    "data/shops.json": ["shops", "filters", "sorts", "card_buttons"],
}
ENUMS = {
    ("editions", "status"): {"past", "just_closed", "next", "announced"},
    ("posts", "city"): {"lagos", "london", "shared"},
    ("press", "kind"): {"release", "logo", "photo", "story"},
    ("partners", "kind"): {"organiser", "sponsor", "partner", "media", "venue"},
    ("partners", "tier"): {"", "partner", "sponsor", "supporter"},
    ("team", "group"): {"team", "trustees"},
    ("products", "category"): {"tee", "mug", "bottle", "keyholder", "review"},
    ("faqs", "group"): {"london", "press"},
    ("tickets", "currency"): {"GBP", "NGN"},
}
EVENT_TYPES = {
    "Bookchats", "Panel discussions", "Conversations", "Film", "Poetry", "Music",
    "Bookstore", "Marketplace", "Eat the Book", "School visits", "Volunteers", "Interviews",
}
YOUTUBE_URL = re.compile(r"^https://www\.youtube\.com/watch\?v=[A-Za-z0-9_-]{11}$")
BLOCK_TYPES = {"text", "cards", "cta", "form", "picture_slot", "table"}
SKIP_DIRS = {".git", "public", "node_modules"}
TEXT_EXT = (".json", ".md", ".yml", ".yaml", ".py", ".txt")
IMAGE_REF = re.compile(r"/images/[A-Za-z0-9_./-]+\.(?:png|jpe?g|webp|svg|gif|avif)")

problems = []


def frontmatter_keys(text):
    """Top-level keys of a YAML frontmatter block, read without a YAML library."""
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---\n", 4)
    if end < 0:
        return None
    keys = set()
    for line in text[4:end].splitlines():
        m = re.match(r"^([A-Za-z_][A-Za-z0-9_]*):", line)
        if m:
            keys.add(m.group(1))
    return keys, text[4:end]


def check_youtube(rel, field, url):
    if url and not YOUTUBE_URL.match(url):
        problems.append(f"{rel}: '{field}' is not a YouTube watch link: {url}")


def check_recordings(rel, data):
    items = data.get("items")
    if not isinstance(items, list):
        problems.append(f"{rel}: 'items' must be a list")
        return
    if items and data.get("count") != len(items):
        problems.append(f"{rel}: 'count' is {data.get('count')}, but there are {len(items)} items")
    for n, item in enumerate(items, 1):
        for k in ("title", "url", "event_type", "thumbnail"):
            if k not in item:
                problems.append(f"{rel}: item {n} missing field '{k}'")
        if not item.get("url"):
            problems.append(f"{rel}: item {n} has no 'url'")
        check_youtube(rel, f"items[{n}].url", item.get("url", ""))
        if item.get("event_type") not in EVENT_TYPES:
            problems.append(f"{rel}: item {n} 'event_type' is '{item.get('event_type')}', expected one of {sorted(EVENT_TYPES)}")
    check_youtube(rel, "featured.url", (data.get("featured") or {}).get("url", ""))


def check_required(rel, keys, required):
    for k in required:
        if k not in keys:
            problems.append(f"{rel}: missing field '{k}'")


for dirpath, dirnames, filenames in os.walk(ROOT):
    dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
    for fn in sorted(filenames):
        path = os.path.join(dirpath, fn)
        rel = os.path.relpath(path, ROOT)
        if not fn.endswith(TEXT_EXT):
            continue
        text = open(path, encoding="utf-8").read()
        if EM_DASH in text:
            for n, line in enumerate(text.splitlines(), 1):
                if EM_DASH in line:
                    problems.append(f"{rel}:{n}: em-dash")
        if rel.startswith("scripts/"):
            continue
        for ref in IMAGE_REF.findall(text):
            if not os.path.isfile(os.path.join(ROOT, "public", ref.lstrip("/"))):
                problems.append(f"{rel}: picture not found under public/: {ref}")
        collection = rel.split(os.sep)[0]
        if fn.endswith(".json"):
            try:
                data = json.loads(text)
            except ValueError as exc:
                problems.append(f"{rel}: JSON does not parse ({exc})")
                continue
            if rel in SPECIAL:
                check_required(rel, data.keys(), SPECIAL[rel])
            elif collection in REQUIRED:
                check_required(rel, data.keys(), REQUIRED[collection])
                if collection == "recordings":
                    check_recordings(rel, data)
                if collection == "review_issues" and data.get("buy_url") and not str(data["buy_url"]).startswith("https://"):
                    problems.append(f"{rel}: 'buy_url' must start with https://")
                if collection in ("books", "sessions"):
                    check_youtube(rel, "recording_url", data.get("recording_url", ""))
                for (coll, field), allowed in ENUMS.items():
                    if coll == collection and field in data and data[field] not in allowed:
                        problems.append(f"{rel}: '{field}' is '{data[field]}', expected one of {sorted(allowed)}")
        elif fn.endswith(".md") and collection in REQUIRED:
            parsed = frontmatter_keys(text)
            if parsed is None:
                problems.append(f"{rel}: no frontmatter")
                continue
            keys, fm = parsed
            check_required(rel, keys, REQUIRED[collection])
            if collection == "posts":
                m = re.search(r"^recording_url: '?([^'\n]*)'?$", fm, re.M)
                check_youtube(rel, "recording_url", m.group(1) if m else "")
                m = re.search(r"^date: '?([^'\n]*)'?$", fm, re.M)
                if m and m.group(1) and not re.match(r"^\d{4}-\d{2}(-\d{2})?$", m.group(1)):
                    problems.append(f"{rel}: 'date' is '{m.group(1)}', expected YYYY-MM-DD (or YYYY-MM)")
                for field in ("year", "length_minutes"):
                    m = re.search(rf"^{field}: (.*)$", fm, re.M)
                    if m and m.group(1) not in ("null", "") and not m.group(1).isdigit():
                        problems.append(f"{rel}: '{field}' must be a whole number or null")
            if collection == "pages":
                for t in re.findall(r"^- type: (\S+)$", fm, re.M):
                    if t not in BLOCK_TYPES:
                        problems.append(f"{rel}: unknown block type '{t}'")

counts = {}
for c in REQUIRED:
    d = os.path.join(ROOT, c)
    if os.path.isdir(d):
        counts[c] = len([f for f in os.listdir(d) if not f.startswith(("_", "."))])
print("Entries: " + ", ".join(f"{k} {v}" for k, v in counts.items()))
if problems:
    print(f"{len(problems)} problem(s):")
    for p in problems:
        print("  " + p)
    sys.exit(1)
print("All checks passed.")
