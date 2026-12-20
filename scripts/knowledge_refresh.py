#!/usr/bin/env python3
"""Monitor public official documentation pages and create a dated change report.

This script detects availability/content fingerprint changes. It does not infer
semantic policy changes; a human or web-enabled agent must review changed pages.
Standard-library only.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import re
import sys
import time
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]

class VisibleText(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []
        self.skip = 0
        self.title = ""
        self.in_title = False
    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style", "noscript", "svg"):
            self.skip += 1
        if tag == "title":
            self.in_title = True
    def handle_endtag(self, tag):
        if tag in ("script", "style", "noscript", "svg") and self.skip:
            self.skip -= 1
        if tag == "title":
            self.in_title = False
    def handle_data(self, data):
        if self.in_title:
            self.title += data
        if not self.skip:
            cleaned = " ".join(data.split())
            if cleaned:
                self.parts.append(cleaned)

def fetch(source: dict, timeout: int = 25) -> dict:
    url = source["url"]
    req = Request(url, headers={"User-Agent": "MarketplaceKnowledgeMonitor/1.0 (+repository maintenance)", "Accept": "text/html,application/xhtml+xml"})
    started = time.monotonic()
    try:
        with urlopen(req, timeout=timeout) as response:
            raw = response.read(4_000_000)
            status = getattr(response, "status", 200)
            final_url = response.geturl()
            content_type = response.headers.get("Content-Type", "")
        charset_match = re.search(r"charset=([\w\-]+)", content_type, re.I)
        charset = charset_match.group(1) if charset_match else "utf-8"
        html = raw.decode(charset, errors="replace")
        parser = VisibleText()
        parser.feed(html)
        normalized = re.sub(r"\s+", " ", " ".join(parser.parts)).strip()
        return {
            "id": source["id"], "name": source["name"], "url": url,
            "final_url": final_url, "status": status, "ok": 200 <= status < 400,
            "title": " ".join(parser.title.split())[:300],
            "sha256": hashlib.sha256(normalized.encode("utf-8")).hexdigest(),
            "text_chars": len(normalized), "content_type": content_type,
            "elapsed_seconds": round(time.monotonic() - started, 2), "error": None,
        }
    except (HTTPError, URLError, TimeoutError, OSError, ValueError) as exc:
        return {"id": source.get("id"), "name": source.get("name"), "url": url,
                "status": getattr(exc, "code", None), "ok": False, "sha256": None,
                "error": f"{type(exc).__name__}: {exc}"[:500]}

def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--sources", default="knowledge/sources.json")
    parser.add_argument("--timeout", type=int, default=25)
    args = parser.parse_args()
    sources_path = (ROOT / args.sources).resolve()
    state_path = ROOT / "knowledge/source-state.json"
    reports_dir = ROOT / "knowledge/reports"
    reports_dir.mkdir(parents=True, exist_ok=True)
    config = json.loads(sources_path.read_text(encoding="utf-8"))
    previous = {}
    if state_path.exists():
        previous = json.loads(state_path.read_text(encoding="utf-8")).get("sources", {})
    now = datetime.now(timezone.utc)
    results = []
    for source in config.get("sources", []):
        result = fetch(source, timeout=args.timeout)
        old = previous.get(source["id"], {})
        if not result.get("ok"):
            change = "UNAVAILABLE"
        elif not old:
            change = "FIRST_OBSERVATION"
        elif result.get("sha256") != old.get("sha256"):
            change = "CONTENT_CHANGED_REVIEW_REQUIRED"
        else:
            change = "NO_FINGERPRINT_CHANGE"
        result.update({"priority": source.get("priority", "normal"), "change": change, "checked_at": now.isoformat()})
        results.append(result)
        time.sleep(0.4)
    new_state = {
        "checked_at": now.isoformat(),
        "sources": {r["id"]: {"sha256": r.get("sha256"), "status": r.get("status"), "checked_at": r["checked_at"], "url": r["url"]} for r in results}
    }
    state_path.write_text(json.dumps(new_state, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    date_slug = now.strftime("%Y-%m")
    report_path = reports_dir / f"source-review-{date_slug}.md"
    lines = [f"# Source review — {date_slug}", "", f"Checked at: {now.isoformat()}", "", "> A content fingerprint change is not proof of a semantic or policy change. Review the source page and verify effective dates before updating the Skill.", "", "| Source | Priority | Status | Change | Fingerprint | URL |", "|---|---|---:|---|---|---|"]
    for r in results:
        fp = (r.get("sha256") or "")[:12]
        status = r.get("status") or "—"
        lines.append(f"| {r['name']} | {r.get('priority')} | {status} | {r['change']} | `{fp}` | [Open]({r['url']}) |")
    changed = [r for r in results if r["change"] in ("CONTENT_CHANGED_REVIEW_REQUIRED", "FIRST_OBSERVATION", "UNAVAILABLE")]
    lines += ["", "## Review queue", ""]
    if changed:
        for r in changed:
            lines.append(f"- [ ] **{r['name']}** — {r['change']}. Verify content, publication date, event date, effective date, country, affected modules and whether the update is actionable.")
    else:
        lines.append("No new fingerprint changes or unavailable sources were detected. This is not a guarantee that Mercado Libre had no updates; consult seller-specific communications and current docs as part of the semantic review.")
    lines += ["", "## Seller-specific communications", "", "This public-page monitor cannot call authenticated `/communications/notices`. The connected seller integration must separately check seller notices with that seller's access token and integration notices with the application-owner token, then persist relevant notices per account.", "", "## Outcome", "", "This report is a source-monitoring artifact only. An authorized agent/maintainer must read changed pages, update affected references/workflows, run tests and open/approve a semantic knowledge update PR."]
    report_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wrote {state_path.relative_to(ROOT)}")
    print(f"Wrote {report_path.relative_to(ROOT)}")
    return 0 if all(r.get("ok") for r in results) else 2

if __name__ == "__main__":
    sys.exit(main())
