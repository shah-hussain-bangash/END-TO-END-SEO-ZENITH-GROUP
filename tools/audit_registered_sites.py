#!/usr/bin/env python3
"""Run a bounded, read-only technical SEO smoke audit on two registered sites."""
import json
import re
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from html.parser import HTMLParser
from urllib.parse import urljoin
from zoneinfo import ZoneInfo


SITES = (
    ("SEO-001", "https://zenithdeveloper.com", "/sitemap_index.xml",
     "/post-sitemap.xml",
     "/2024/03/understanding-the-ai-revolution-impacting-jobs-and-economies-2/",
     "/understanding-the-ai-revolution-impacting-jobs-and-economies/"),
    ("SEO-002", "https://averagerentalyielddubai.com", "/sitemap.xml",
     "/sitemap.xml", "/average-rental-yield-dubai-roi-guide/",
     "/blogs/rental-yield-vs-roi-dubai/"),
)


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


class PageMetadata(HTMLParser):
    def __init__(self):
        super().__init__()
        self.canonicals = []
        self.robots = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "link" and "canonical" in (attrs.get("rel") or "").lower().split():
            self.canonicals.append(attrs.get("href") or "")
        if tag == "meta" and (attrs.get("name") or "").lower() in {"robots", "googlebot"}:
            self.robots.append(attrs.get("content") or "")


def fetch(url):
    request = urllib.request.Request(url, headers={"User-Agent": "Zenith-Portfolio-SEO-Audit/1.0"})
    try:
        with urllib.request.build_opener(NoRedirect).open(request, timeout=15) as response:
            return response.status, response.headers, response.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as exc:
        with exc:
            return exc.code, exc.headers, ""


def sitemap(url):
    status, headers, body = fetch(url)
    if status != 200:
        raise ValueError(f"{url} returned HTTP {status}")
    try:
        root = ET.fromstring(body)
    except ET.ParseError as exc:
        raise ValueError(f"{url} returned HTTP {status} with {headers.get('Content-Type', 'unknown content type')}; XML could not be parsed") from exc
    kind = root.tag.split("}")[-1]
    entry = {"urlset": "url", "sitemapindex": "sitemap"}.get(kind)
    if entry is None:
        raise ValueError(f"{url} returned an unexpected XML root: {kind}")
    items = [node.text.strip() for node in root.findall(f"{{*}}{entry}/{{*}}loc") if node.text]
    return kind, items


def interstitial(status, headers, body):
    content_type = headers.get("Content-Type", "").lower()
    title = re.search(r"<title[^>]*>\s*(.*?)\s*</title>", body, re.IGNORECASE | re.DOTALL)
    if "text/html" in content_type and title and title.group(1).strip().lower() in {
        "one moment, please...", "just a moment..."
    }:
        return {"status": status, "content_type": content_type, "title": title.group(1).strip()}
    return None


def audit(site):
    project, origin, root_path, content_path, legacy_path, target_path = site
    home = origin + "/"
    target = origin + target_path
    legacy = origin + legacy_path
    home_status, home_headers, home_body = fetch(home)
    challenge = interstitial(home_status, home_headers, home_body)
    if challenge:
        return {
            "project": project, "origin": origin, "outcome": "inconclusive",
            "reason": "The public homepage returned an interstitial. Origin checks were not attempted.",
            "response": challenge,
        }
    metadata = PageMetadata()
    metadata.feed(home_body)
    canonicals = [urljoin(home, value) for value in metadata.canonicals if value]
    noindex = "noindex" in " ".join(metadata.robots + home_headers.get_all("X-Robots-Tag", [])).lower()
    robots_status, _, robots_body = fetch(origin + "/robots.txt")
    advertised = origin + root_path in robots_body
    legacy_status, legacy_headers, _ = fetch(legacy)
    location = legacy_headers.get("Location")
    redirect_target = urljoin(legacy, location) if location else None
    target_status, _, _ = fetch(target)
    checks = {
        "homepage": home_status == 200 and canonicals == [home] and not noindex,
        "robots": robots_status == 200 and advertised,
        "redirect": legacy_status == 301 and redirect_target == target and target_status == 200,
    }
    sitemap_result = {"root": origin + root_path, "sample": origin + content_path}
    try:
        root_kind, root_items = sitemap(origin + root_path)
        content_kind, content_items = (root_kind, root_items) if root_path == content_path else sitemap(origin + content_path)
        sitemap_linked = root_path == content_path or origin + content_path in root_items
        checks["sitemap"] = sitemap_linked and content_kind == "urlset" and bool(content_items)
        checks["legacy_excluded"] = legacy not in content_items
        sitemap_result.update(root_kind=root_kind, entries=len(content_items))
    except (ValueError, OSError) as exc:
        checks.update(sitemap=None, legacy_excluded=None)
        sitemap_result["error"] = str(exc)
    return {
        "project": project, "origin": origin, "checks": checks,
        "homepage": {"status": home_status, "canonical": canonicals, "noindex": noindex},
        "robots": {"status": robots_status, "root_sitemap_advertised": advertised},
        "sitemap": sitemap_result,
        "redirect": {"source": legacy, "status": legacy_status, "location": redirect_target,
                     "expected": target, "target_status": target_status},
    }


def run_site(site):
    try:
        return audit(site)
    except (OSError, ValueError, ET.ParseError) as exc:
        return {"project": site[0], "origin": site[1], "error": str(exc)}


def main():
    with ThreadPoolExecutor(max_workers=len(SITES)) as pool:
        evidence = list(pool.map(run_site, SITES))
    print(json.dumps({"checked_at": datetime.now(ZoneInfo("Asia/Dubai")).isoformat(),
                      "sites": evidence}, indent=2))
    if any(not site.get("checks") or None in site["checks"].values() for site in evidence):
        return 2
    return 0 if all(all(site["checks"].values()) for site in evidence) else 1


if __name__ == "__main__":
    raise SystemExit(main())
