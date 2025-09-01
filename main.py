from typing import List, Dict, Any
from fetcher import fetch_programmes
from parser import parse_programmes, filter_opening_today
from storage import load_previous, save_current, build_seen_keys
from notifier import notify

def find_new_openings_today(current: List[Dict[str, Any]],
                            previous: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Return programmes whose opening_date is today and were not seen previously.
    """
    today_entries = filter_opening_today(current)

    prev_keys = build_seen_keys(previous)
    new_items: List[Dict[str, Any]] = []
    for e in today_entries:
        key = f"id::{e['id']}" if e.get("id") else f"title+open::{e.get('title','')}::{e.get('opening_date')}"
        if key not in prev_keys:
            new_items.append(e)
    return new_items

def main() -> None:
    raw = fetch_programmes()
    current_entries = parse_programmes(raw)

    previous_entries = load_previous()
    new_today = find_new_openings_today(current_entries, previous_entries)

    notify(new_today)
    # Save the full current snapshot for next run comparison
    save_current(current_entries)

if __name__ == "__main__":
    main()
