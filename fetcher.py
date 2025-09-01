import requests
from typing import Any, Dict, List
from config import TRACKR_API_URL

def fetch_programmes() -> Dict[str, Any] | List[Dict[str, Any]]:
    """
    Fetch raw JSON from Trackr API.
    Returns the parsed JSON (dict or list, depending on the API).
    Raises HTTPError on non-2xx.
    """
    headers = {
        "User-Agent": "trackr-scraper/1.0 (+github.com/yourname)",
        "Accept": "application/json",
    }
    resp = requests.get(TRACKR_API_URL, headers=headers, timeout=30)
    resp.raise_for_status()
    return resp.json()
