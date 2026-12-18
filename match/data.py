"""Loads tags and profiles from data/. The model itself lives in model.py."""

import json
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def load_tags(path=DATA_DIR / "tags.json"):
    """Return every tag as a flat list. The order is the vector column order."""
    categories = json.loads(Path(path).read_text(encoding="utf-8"))
    return [tag for tags in categories.values() for tag in tags]


def load_profiles(path=DATA_DIR / "profiles.json"):
    """Return the profiles, failing on any tag that tags.json does not have."""
    profiles = json.loads(Path(path).read_text(encoding="utf-8"))
    known = set(load_tags())
    for profile in profiles:
        unknown = set(profile["tags"]) - known
        if unknown:
            raise ValueError(f"{profile['name']}: unknown tags {sorted(unknown)}")
    return profiles
