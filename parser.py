from __future__ import annotations
from datetime import datetime, date
from typing import Any, Dict, Iterable, List, Optional

def _to_iso_date_or_none(value: Optional[str]) -> Optional[str]:
    """
    Convert many possible date strings (ISO-like) to 'YYYY-MM-DD'.
    Returns None if value is falsy or parsing fails.
    """
    if not value or not isinstance(value, str):
        return None
    s = value.strip()
    # common ISO formats: '2025-09-01', '2025-09-01T00:00:00Z', etc.
    try:
        if s.endswith("Z"):
            s = s.replace("Z", "+00:00")
        dt = datetime.fromisoformat(s)
        return dt.date().isoformat()
    except Exception:
        # try a few fallback formats without raising
        for fmt in ("%d %b %y", "%d %B %Y", "%Y/%m/%d"):
            try:
                return datetime.strptime(value, fmt).date().isoformat()
            except Exception:
                continue
    return None

def _extract_items(root: Any) -> Iterable[Dict[str, Any]]:
    """
    The API may return a list directly OR wrap items in a 'data' or
    'programmes' field. This function normalizes that.
    """
    if isinstance(root, list):
        return root
    if isinstance(root, dict):
        for key in ("programmes", "data", "items", "results"):
            if key in root and isinstance(root[key], list):
                return root[key]
    return []

def parse_programmes(json_payload: Any) -> List[Dict[str, Any]]:
    """
    Normalize raw JSON into a list of programme dicts with a stable shape:
    {
      'id': str,
      'title': str,
      'company': str|None,
      'opening_date': 'YYYY-MM-DD'|None,
      'closing_date': 'YYYY-MM-DD'|None,
      'url': str|None,
    }
    """
    items = []
    for it in _extract_items(json_payload):
        # Try several likely key names without assuming exact schema.
        pid = (
            str(it.get("id") or it.get("_id") or it.get("uuid") or "")
            or None
        )
        title = (
            it.get("name")
            or it.get("title")
            or it.get("programmeName")
            or ""
        )
        company = (
            (it.get("company") or {}).get("name")
            if isinstance(it.get("company"), dict) else
            it.get("organisation") or it.get("employer") or None
        )
        opening = _to_iso_date_or_none(
            it.get("openingDate") or it.get("openDate") or it.get("opens")
        )
        closing = _to_iso_date_or_none(
            it.get("closingDate") or it.get("closeDate") or it.get("deadline")
        )
        url = (
            it.get("url") or it.get("link") or it.get("applicationUrl")
            or it.get("applyUrl") or None
        )
        items.append({
            "id": pid,
            "title": str(title).strip(),
            "company": company.strip() if isinstance(company, str) else company,
            "opening_date": opening,
            "closing_date": closing,
            "url": url,
            # keep the original item if you want to debug later
            "_raw": it,
        })
    return items

def filter_opening_today(entries: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    today = date.today().isoformat()
    return [e for e in entries if e.get("opening_date") == today]
