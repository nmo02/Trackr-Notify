import json
import os
from typing import List, Dict, Any
from config import DATA_FILE

def load_previous() -> List[Dict[str, Any]]:
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        # corrupt or incompatible file; start fresh
        return []

def save_current(entries: List[Dict[str, Any]]) -> None:
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(entries, f, ensure_ascii=False, indent=2)

def build_seen_keys(entries: List[Dict[str, Any]]) -> set[str]:
    """
    Build a set of identifiers to de-duplicate.
    Prefer 'id'; if missing, fall back to (title, opening_date) tuple string.
    """
    seen: set[str] = set()
    for e in entries:
        if e.get("id"):
            seen.add(f"id::{e['id']}")
        else:
            seen.add(f"title+open::{e.get('title','')}::{e.get('opening_date')}")
    return seen
