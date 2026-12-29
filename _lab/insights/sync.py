#!/usr/bin/env python3
"""Pull published-article metadata from the Substack RSS feed into cache.json.

Design rules
- Metadata only: title, subtitle, canonical link, date, cover image. The article body in the feed is never stored.
- Last-known-good: on ANY failure (network, bad XML, too few posts) cache.json and img/insights/ stay untouched
  and the script exits 0 with a warning (exit 3 with --strict).
- Idempotent: if nothing changed, nothing is written, so scheduled runs produce no empty commits.
- Stdlib only. Pillow is used only if present, to convert direct-S3 covers that the Substack image CDN cannot resize.
"""
import argparse, json, os, re, sys, tempfile, time, urllib.request, urllib.error
import xml.etree.ElementTree as ET
from datetime import timezone
from email.utils import parsedate_to_datetime
from urllib.parse import urlsplit, unquote

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common as C

UA = "BlueSe7en-site-sync/1.0 (+https://brianselzer.com)"
CONTENT = "{http://purl.org/rss/1.0/modules/content/}encoded"


class SyncError(Exception):
    pass


def log(msg):
    print(msg, flush=True)


def warn(msg):
    print(f"::warning title=Insights sync::{msg}", flush=True)


def http_get(url, timeout=25, tries=3):
    last = None
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*"})
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read()
        except Exception as e:  # noqa
            last = e
            time.sleep(1.5 * (i + 1))
    raise SyncError(f"GET {url} failed after {tries} tries: {last}")


def first_body_image(content_html):
    m = re.search(r'<img[^>]+src="(https://[^"]+)"', content_html or "")
    return m.group(1) if m else None


AI_WORDS = re.compile(r"\b(AI|generated|midjourney|dall[- ]?e|stable diffusion|firefly|synthetic|rendered)\b", re.I)


def ai_caption_hint(content_html):
    """True if the first image's caption in the article looks like an AI or generation disclosure.
    Only used to warn; disclosures shown on the site come from config.json (confirmed by Brian)."""
    m = re.search(r"<figure.*?</figure>", content_html or "", re.S)
    if not m:
        return False
    cap = re.search(r"<figcaption[^>]*>(.*?)</figcaption>", m.group(0), re.S)
    return bool(cap and AI_WORDS.search(re.sub(r"<[^>]+>", " ", cap.group(1))))


def parse_feed(xml_bytes, cfg):
    try:
        root = ET.fromstring(xml_bytes)
    except ET.ParseError as e:
        raise SyncError(f"feed is not valid XML: {e}")
    if root.tag != "rss":
        raise SyncError(f"unexpected root element <{root.tag}>")
    out = []
    for item in root.iter("item"):
        link = (item.findtext("link") or "").strip()
        if C.host(link) not in C.ALLOWED_LINK_HOSTS or "/p/" not in link:
            continue                                          # notes, threads, anything that is not a post
        enc = item.find("enclosure")
        enc_url = (enc.get("url") if enc is not None else "") or ""
        enc_type = ((enc.get("type") if enc is not None else "") or "").lower()
        if enc_type.startswith(("audio", "video")) or re.search(r"\.(mp3|m4a|mp4|mov)(\?|$)", enc_url):
            continue                                          # podcast or video episode, not a written article
        title = C.clean_text(item.findtext("title"), cfg.get("normalize_dashes", False))
        pub = item.findtext("pubDate")
        if not title or not pub:
            continue
        try:
            date = parsedate_to_datetime(pub).astimezone(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")
        except Exception:
            continue
        subtitle = C.clean_text(item.findtext("description"), cfg.get("normalize_dashes", False))
        slug = urlsplit(link).path.rstrip("/").rsplit("/", 1)[-1]
        cover_src, cover_origin = (enc_url, "rss-enclosure") if enc_url.startswith("https://") else (None, None)
        if not cover_src:
            body_img = first_body_image(item.findtext(CONTENT))
            if body_img:
                cover_src, cover_origin = body_img, "first-body-image (review)"
        if cover_src and C.host(cover_src) not in C.ALLOWED_IMAGE_HOSTS:
            cover_src = cover_origin = None
        w, h = C.source_dims(cover_src) if cover_src else (None, None)
        out.append({
            "_ai_caption": ai_caption_hint(item.findtext(CONTENT)),
            "id": slug, "title": title, "subtitle": subtitle, "url": link, "date": date,
            "cover": {"src": cover_src, "origin": cover_origin, "w": w, "h": h, "local": None} if cover_src else None,
        })
    return out


def merge(old_cache, parsed, cfg):
    by_id = {p["id"]: p for p in old_cache.get("posts", [])}
    for p in parsed:
        prev = by_id.get(p["id"])
        if prev and prev.get("cover") and p.get("cover") and prev["cover"].get("src") == p["cover"]["src"]:
            p["cover"]["local"] = prev["cover"].get("local")   # same artwork: keep the files we already have
        by_id[p["id"]] = p
    posts = sorted(by_id.values(), key=lambda p: p["date"], reverse=True)[: int(cfg.get("cache_max_posts", 40))]
    return {"schema": 1, "source": cfg["feed_url"], "posts": posts}


def local_names(slug, widths):
    return {str(w): f"img/insights/{slug}-{w}.webp" for w in widths}


def fetch_images(post, widths):
    """Download resized WebP copies of the cover. Returns True if local files are ready."""
    cv = post.get("cover")
    if not cv or not cv.get("src"):
        return False
    names = local_names(post["id"], widths)
    if cv.get("local") and all((C.ROOT / n).exists() for n in cv["local"].values()):
        return True
    got = {}
    for w, rel in names.items():
        url = C.cdn_variant(cv["src"], int(w))
        data = None
        try:
            if url:
                data = http_get(url, tries=2)
            else:                                              # direct S3: needs Pillow to resize
                from PIL import Image  # noqa
                import io
                im = Image.open(io.BytesIO(http_get(cv["src"], tries=2))).convert("RGB")
                if im.width > int(w):
                    im = im.resize((int(w), round(im.height * int(w) / im.width)))
                buf = io.BytesIO(); im.save(buf, "WEBP", quality=82); data = buf.getvalue()
        except Exception as e:  # noqa
            warn(f"cover for '{post['id']}' ({w}px) not downloaded: {e}")
            return False
        if not data or len(data) < 1500:
            warn(f"cover for '{post['id']}' ({w}px) looked empty; keeping hotlink")
            return False
        dest = C.ROOT / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(data)
        got[w] = rel
    cv["local"] = got
    return True


def prune_images(keep_posts):
    keep = set()
    for p in keep_posts:
        for rel in ((p.get("cover") or {}).get("local") or {}).values():
            keep.add((C.ROOT / rel).resolve())
    if C.IMG_DIR.exists():
        for f in C.IMG_DIR.glob("*.webp"):
            if f.resolve() not in keep:
                f.unlink()
                log(f"removed unused cover {f.name}")


def comparable(c):
    d = json.loads(json.dumps(c))
    d.pop("fetched_at", None)
    return d


def write_atomic(path, text):
    fd, tmp = tempfile.mkstemp(dir=str(path.parent), prefix=".tmp-", suffix=".json")
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        f.write(text)
    os.replace(tmp, path)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--feed-file", help="read this RSS file instead of the network (tests)")
    ap.add_argument("--feed-url")
    ap.add_argument("--no-images", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--strict", action="store_true", help="exit 3 when falling back to the cache")
    ap.add_argument("--simulate-failure", action="store_true")
    a = ap.parse_args()
    cfg = C.load_config()
    old = C.load_cache()
    try:
        if a.simulate_failure:
            raise SyncError("simulated outage")
        xml = open(a.feed_file, "rb").read() if a.feed_file else http_get(a.feed_url or cfg["feed_url"])
        parsed = parse_feed(xml, cfg)
        if len(parsed) < int(cfg.get("min_posts_to_accept", 3)):
            raise SyncError(f"feed returned only {len(parsed)} written posts; refusing to replace the cache")
        hints = {p["id"] for p in parsed if p.pop("_ai_caption", False)}
        new = merge(old, parsed, cfg)
        pinned, latest = C.display_set(new, cfg)
        shown = ([pinned] if pinned else []) + latest
        if not a.no_images:
            for p in shown:
                fetch_images(p, cfg["image_widths"])
        missing = [p["id"] for p in shown if not p.get("cover")]
        review = [p["id"] for p in shown if p.get("cover") and "review" in (p["cover"].get("origin") or "")]
        unconfirmed = [p["id"] for p in shown if p["id"] in hints and p["id"] not in cfg.get("artwork_disclosures", {})]
        if unconfirmed:
            warn("cover caption mentions AI or generation; add a confirmed line to artwork_disclosures if it applies: " + ", ".join(unconfirmed))
        if missing:
            warn("no cover artwork found for: " + ", ".join(missing))
        if review:
            warn("cover taken from first body image (check it): " + ", ".join(review))
        if comparable(new) == comparable(old):
            log("STATUS: ok, no change")
            return 0
        new["fetched_at"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
        added = [p["id"] for p in new["posts"] if p["id"] not in {q["id"] for q in old.get("posts", [])}]
        log(f"STATUS: updated; new posts: {added or 'none (edits only)'}")
        if a.dry_run:
            return 0
        write_atomic(C.CACHE_PATH, json.dumps(new, indent=2, ensure_ascii=False) + "\n")
        if not a.no_images:
            prune_images(shown)
        return 0
    except SyncError as e:
        warn(f"{e}. Keeping last-known-good cache ({len(old.get('posts', []))} posts).")
        log("STATUS: fallback, cache unchanged")
        return 3 if a.strict else 0


if __name__ == "__main__":
    sys.exit(main())
