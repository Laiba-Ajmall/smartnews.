import socket
import requests
from django.conf import settings
from django.utils.dateparse import parse_datetime
from .models import Article

API_URL = "https://content.guardianapis.com/search"
SECTIONS = "world|technology|business|sport|science|environment"


def is_api_available():
    """Cheap connectivity check. Does not use any API quota."""
    try:
        socket.create_connection(("content.guardianapis.com", 443), timeout=3).close()
        return True
    except OSError:
        return False


def fetch_and_store_news():
    """
    Fetch the latest articles and save them locally.
    Returns (success, number_saved). Never raises an exception.
    """
    try:
        r = requests.get(API_URL, params={
            "api-key": settings.GUARDIAN_API_KEY,
            "section": SECTIONS,
            "show-fields": "headline,trailText,bodyText,thumbnail",
            "page-size": 50,
            "order-by": "newest",
        }, timeout=10)
        r.raise_for_status()
        results = r.json()["response"]["results"]
    except (requests.RequestException, ValueError, KeyError):
        return False, 0

    saved = 0
    for item in results:
        fields = item.get("fields", {})
        Article.objects.update_or_create(
            url=item["webUrl"],
            defaults={
                "title": fields.get("headline") or item.get("webTitle", ""),
                "description": fields.get("trailText", ""),
                "content": fields.get("bodyText", ""),
                "image_url": fields.get("thumbnail"),
                "source": "The Guardian - " + item.get("sectionName", "News"),
                "published_at": parse_datetime(item["webPublicationDate"])
                                if item.get("webPublicationDate") else None,
            },
        )
        saved += 1
    return True, saved