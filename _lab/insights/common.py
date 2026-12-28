"""Shared helpers for the Substack -> Insights integration (stdlib only)."""
import json, re, html, urllib.parse
from pathlib import Path
from datetime import datetime

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
CONFIG_PATH = HERE / "config.json"
CACHE_PATH = HERE / "cache.json"
IMG_DIR = ROOT / "img" / "insights"

ALLOWED_LINK_HOSTS = {"brianselzer.substack.com"}
ALLOWED_IMAGE_HOSTS = {"substackcdn.com", "substack-post-media.s3.amazonaws.com"}


def load_config():
    return json.loads(CONFIG_PATH.read_text(encoding="utf-8"))


def load_cache():
    if not CACHE_PATH.exists():
        return {"schema": 1, "posts": []}
    return json.loads(CACHE_PATH.read_text(encoding="utf-8"))


def host(url):
    return urllib.parse.urlsplit(url).netloc.lower()


def valid_post(p):
    """A post is renderable only if it has the basics and points at our publication."""
    try:
        return bool(p["title"].strip()) and host(p["url"]) in ALLOWED_LINK_HOSTS and "/p/" in p["url"] and bool(p["date"])
    except (KeyError, AttributeError):
        return False


def display_set(cache, cfg):
    """Return (pinned_post_or_None, [latest posts]). Newest first, written posts only."""
    posts = sorted((p for p in cache.get("posts", []) if valid_post(p)), key=lambda p: p["date"], reverse=True)
    want = (cfg.get("pinned") or "").strip()      # empty means: the newest written post is featured
    pinned = next((p for p in posts if p["id"] == want), None) if want else None
    rest = [p for p in posts if not pinned or p["id"] != pinned["id"]]
    if pinned is None and rest:          # no pin (or pin not in cache): feature the newest post
        pinned, rest = rest[0], rest[1:]
    return pinned, rest[: int(cfg.get("latest_count", 6))]


def cdn_variant(src, width):
    """Resize via Substack's image CDN. Works for substackcdn.com fetch URLs with or without the $s_ token.
    Returns None when the source is not a CDN URL (e.g. a direct S3 URL), because no resize is possible."""
    m = re.match(r"^(https://substackcdn\.com/image/fetch/)([^/]+)/(.+)$", src)
    if not m:
        return None
    prefix, params, origin = m.groups()
    keep = [x for x in params.split(",") if x.startswith("$s_")]
    new = keep + [f"w_{width}", "c_limit", "f_webp", "q_auto:good", "fl_progressive:steep"]
    return f"{prefix}{','.join(new)}/{origin}"


def source_dims(src):
    m = re.search(r"_(\d{3,5})x(\d{3,5})\.(?:png|jpe?g|webp)", urllib.parse.unquote(src))
    return (int(m.group(1)), int(m.group(2))) if m else (None, None)


def clean_text(s, normalize_dashes=False):
    """Published wording is kept exactly. Only entities are decoded and CDATA whitespace padding is trimmed.
    normalize_dashes exists as an opt-in editorial switch and is off."""
    # Substack leaves numeric HTML entities (&#8212; &#8217;) inside CDATA, which XML does not decode.
    s = re.sub(r"\s+", " ", html.unescape(s or "")).strip()
    if normalize_dashes:
        s = re.sub(r"\s+[\u2014\u2013]\s+", ", ", s)
        s = s.replace("\u2014", ", ")
    return s


def fmt_date(iso):
    try:
        from zoneinfo import ZoneInfo
        dt = datetime.fromisoformat(iso.replace("Z", "+00:00")).astimezone(ZoneInfo("America/Los_Angeles"))
    except Exception:
        dt = datetime.fromisoformat(iso.replace("Z", "+00:00"))
    return dt.strftime("%b ") + str(dt.day) + dt.strftime(", %Y"), dt.strftime("%Y-%m-%d")
