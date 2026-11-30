#!/usr/bin/env python3
"""Deterministic Harness verifier for the Louness Wiki repository.

Uses Python 3 standard library only. Checks required project structure,
protected CSS variables, Markdown frontmatter, 1-to-1 entry/page pairing,
HTML structure and relative link integrity, wiki-index.js sync, and index.html links.
"""

from __future__ import annotations

from html.parser import HTMLParser
import json
from pathlib import Path
import re
import sys
from typing import Any


if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


ROOT = Path(__file__).resolve().parent.parent
SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")

ALLOWED_CATEGORIES = {"Lab Log", "Concept", "Architecture", "Tooling"}
ALLOWED_PHASES = {"Phase 1", "Phase 2", "Phase 3"}
ALLOWED_STATUSES = {"Seed", "Growing", "Evergreen", "Published"}
REQUIRED_FRONTMATTER_KEYS = (
    "title",
    "slug",
    "category",
    "phase",
    "date",
    "status",
    "tags",
    "summary",
    "links",
    "notion_sync",
)

REQUIRED_FILES = (
    "AGENTS.md",
    "NOTES.md",
    "LOG.md",
    ".nojekyll",
    "README.md",
    "index.html",
    "core/style.css",
    "core/site.js",
    "data/wiki-index.js",
    "skills/new-wiki-entry/SKILL.md",
)

PROTECTED_CSS_VARS = ("--bg:", "--surface:", "--ink:", "--accent:", "--border:")


class PageInspector(HTMLParser):
    """Lightweight HTML parser to inspect structure, metadata, and local references."""

    def __init__(self) -> None:
        super().__init__()
        self.html_lang: str | None = None
        self.body_attrs: dict[str, str] = {}
        self.has_article = False
        self.has_infobox = False
        self.hrefs: list[str] = []
        self.srcs: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attr_map = {k: (v or "") for k, v in attrs}
        if tag == "html":
            self.html_lang = attr_map.get("lang")
        elif tag == "body":
            self.body_attrs = attr_map
        elif tag == "article":
            self.has_article = True

        classes = attr_map.get("class", "").split()
        if "wiki-infobox" in classes:
            self.has_infobox = True

        if "href" in attr_map:
            self.hrefs.append(attr_map["href"])
        if "src" in attr_map:
            self.srcs.append(attr_map["src"])


def parse_scalar(raw: str) -> Any:
    value = raw.strip()
    if value.startswith("[") and value.endswith("]"):
        try:
            parsed = json.loads(value)
            if isinstance(parsed, list):
                return [str(item) for item in parsed]
        except json.JSONDecodeError:
            pass
        inner = value[1:-1].strip()
        if not inner:
            return []
        return [item.strip().strip('"').strip("'") for item in inner.split(",") if item.strip()]
    if (value.startswith('"') and value.endswith('"')) or (value.startswith("'") and value.endswith("'")):
        return value[1:-1]
    return value


def parse_frontmatter(path: Path) -> tuple[dict[str, Any] | None, str | None]:
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None, "missing opening '---' frontmatter delimiter"

    end_idx = None
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            end_idx = idx
            break
    if end_idx is None:
        return None, "missing closing '---' frontmatter delimiter"

    data: dict[str, Any] = {}
    current_list_key: str | None = None
    for raw_line in lines[1:end_idx]:
        stripped = raw_line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        if stripped.startswith("- ") and current_list_key is not None:
            if not isinstance(data.get(current_list_key), list):
                data[current_list_key] = []
            data[current_list_key].append(parse_scalar(stripped[2:]))
            continue

        if ":" not in raw_line:
            return None, f"invalid frontmatter line: {raw_line!r}"
        key, raw_val = raw_line.split(":", 1)
        key = key.strip()
        val_stripped = raw_val.strip()
        if val_stripped == "":
            data[key] = []
            current_list_key = key
        else:
            data[key] = parse_scalar(val_stripped)
            current_list_key = None

    return data, None


def is_external_or_anchor(url: str) -> bool:
    return (
        url == ""
        or url.startswith("#")
        or url.startswith("http://")
        or url.startswith("https://")
        or url.startswith("mailto:")
        or url.startswith("tel:")
        or url.startswith("data:")
        or url.startswith("javascript:")
    )


def check_local_refs(html_path: Path, refs: list[str], report_fail, report_pass, label: str) -> None:
    base_dir = html_path.parent
    bad_abs: list[str] = []
    missing_targets: list[str] = []

    for ref in refs:
        if is_external_or_anchor(ref):
            continue
        if ref.startswith("/"):
            bad_abs.append(ref)
            continue
        clean_ref = ref.split("#", 1)[0].split("?", 1)[0]
        if not clean_ref:
            continue
        target = (base_dir / clean_ref).resolve()
        if not target.exists():
            missing_targets.append(f"{ref} -> {target}")

    if bad_abs:
        report_fail(f"{label}: forbidden root-absolute path(s): {', '.join(bad_abs)}")
    else:
        report_pass(f"{label}: no root-absolute '/' paths")

    if missing_targets:
        report_fail(f"{label}: broken local reference(s): {'; '.join(missing_targets)}")
    else:
        report_pass(f"{label}: all local href/src targets exist")


def main() -> int:
    passed = 0
    failed = 0

    def report_pass(msg: str) -> None:
        nonlocal passed
        passed += 1
        print(f"[PASS] {msg}")

    def report_fail(msg: str) -> None:
        nonlocal failed
        failed += 1
        print(f"[FAIL] {msg}")

    # 1. Required root & core files
    missing_req = [rel for rel in REQUIRED_FILES if not (ROOT / rel).is_file()]
    if missing_req:
        report_fail(f"Missing required file(s): {', '.join(missing_req)}")
    else:
        report_pass("All required project files exist")

    # 2. Protected core/style.css CSS variables
    style_path = ROOT / "core/style.css"
    if style_path.is_file():
        css_text = style_path.read_text(encoding="utf-8")
        missing_vars = [var for var in PROTECTED_CSS_VARS if var not in css_text]
        if missing_vars:
            report_fail(f"core/style.css missing protected CSS variable(s): {', '.join(missing_vars)}")
        else:
            report_pass("core/style.css contains all protected design token variables")

    # 3. Markdown entries validation
    entries_dir = ROOT / "entries"
    pages_dir = ROOT / "pages"
    md_files = sorted(entries_dir.glob("*.md")) if entries_dir.is_dir() else []
    entry_meta: dict[str, dict[str, Any]] = {}

    if not md_files:
        report_fail("entries/ contains no Markdown entry files")
    else:
        for md_path in md_files:
            slug = md_path.stem
            if not SLUG_RE.match(slug):
                report_fail(f"{md_path.name}: filename slug must be lowercase kebab-case")
                continue

            fm, err = parse_frontmatter(md_path)
            if err or fm is None:
                report_fail(f"entries/{md_path.name}: {err}")
                continue

            missing_keys = [k for k in REQUIRED_FRONTMATTER_KEYS if k not in fm]
            if missing_keys:
                report_fail(f"entries/{md_path.name}: missing frontmatter key(s): {', '.join(missing_keys)}")
                continue

            if fm.get("slug") != slug:
                report_fail(f"entries/{md_path.name}: frontmatter slug {fm.get('slug')!r} != filename {slug!r}")
                continue

            if fm.get("category") not in ALLOWED_CATEGORIES:
                report_fail(f"entries/{md_path.name}: invalid category {fm.get('category')!r}")
                continue

            if fm.get("phase") not in ALLOWED_PHASES:
                report_fail(f"entries/{md_path.name}: invalid phase {fm.get('phase')!r}")
                continue

            if fm.get("status") not in ALLOWED_STATUSES:
                report_fail(f"entries/{md_path.name}: invalid status {fm.get('status')!r}")
                continue

            if not DATE_RE.match(str(fm.get("date", ""))):
                report_fail(f"entries/{md_path.name}: invalid date format {fm.get('date')!r} (expected YYYY-MM-DD)")
                continue

            if not isinstance(fm.get("tags"), list) or not isinstance(fm.get("links"), list):
                report_fail(f"entries/{md_path.name}: 'tags' and 'links' must be lists")
                continue

            entry_meta[slug] = fm
            report_pass(f"entries/{md_path.name}: valid frontmatter and metadata")

    # 4. 1-to-1 pairing between entries/*.md and pages/<slug>/index.html
    page_dirs = sorted([p.name for p in pages_dir.iterdir() if p.is_dir()]) if pages_dir.is_dir() else []
    md_slugs = sorted(entry_meta.keys())

    missing_pages = [s for s in md_slugs if not (pages_dir / s / "index.html").is_file()]
    orphan_pages = [d for d in page_dirs if d not in entry_meta]

    if missing_pages:
        report_fail(f"Missing HTML page(s) for entries: {', '.join(missing_pages)}")
    else:
        report_pass("Every Markdown entry has a matching pages/<slug>/index.html")

    if orphan_pages:
        report_fail(f"Orphan page directory(s) without Markdown source: {', '.join(orphan_pages)}")
    else:
        report_pass("No orphan directories in pages/")

    # 5. Parse each entry HTML page
    for slug in md_slugs:
        page_path = pages_dir / slug / "index.html"
        if not page_path.is_file():
            continue
        inspector = PageInspector()
        inspector.feed(page_path.read_text(encoding="utf-8"))

        rel_label = f"pages/{slug}/index.html"
        if inspector.html_lang != "zh-Hant":
            report_fail(f"{rel_label}: <html lang> should be 'zh-Hant', got {inspector.html_lang!r}")
        else:
            report_pass(f"{rel_label}: lang='zh-Hant'")

        if inspector.body_attrs.get("data-root") != "../../" or inspector.body_attrs.get("data-slug") != slug:
            report_fail(
                f"{rel_label}: <body> must have data-root='../../' and data-slug='{slug}', "
                f"got {inspector.body_attrs!r}"
            )
        else:
            report_pass(f"{rel_label}: body data-root and data-slug match")

        required_href = "../../core/style.css"
        required_srcs = {"../../data/wiki-index.js", "../../core/site.js"}
        if required_href not in inspector.hrefs:
            report_fail(f"{rel_label}: missing stylesheet link '{required_href}'")
        elif not required_srcs.issubset(set(inspector.srcs)):
            report_fail(f"{rel_label}: missing required script(s) {required_srcs - set(inspector.srcs)}")
        else:
            report_pass(f"{rel_label}: includes core CSS and JS bundles")

        if not inspector.has_article or not inspector.has_infobox:
            report_fail(f"{rel_label}: must contain <article> and .wiki-infobox")
        else:
            report_pass(f"{rel_label}: contains <article> and .wiki-infobox")

        check_local_refs(page_path, inspector.hrefs + inspector.srcs, report_fail, report_pass, rel_label)

    # 6. Validate data/wiki-index.js and cross-links
    index_js_path = ROOT / "data/wiki-index.js"
    if index_js_path.is_file():
        raw_js = index_js_path.read_text(encoding="utf-8").strip()
        prefix = "window.WIKI_INDEX ="
        if not raw_js.startswith(prefix) or not raw_js.endswith(";"):
            report_fail("data/wiki-index.js: must start with 'window.WIKI_INDEX =' and end with ';'")
        else:
            json_body = raw_js[len(prefix) : -1].strip()
            try:
                index_items = json.loads(json_body)
            except json.JSONDecodeError as exc:
                report_fail(f"data/wiki-index.js: invalid JSON payload ({exc})")
                index_items = None

            if isinstance(index_items, list):
                index_by_slug = {item.get("slug"): item for item in index_items if isinstance(item, dict)}
                if sorted(index_by_slug.keys()) != md_slugs or len(index_items) != len(md_slugs):
                    report_fail(
                        f"data/wiki-index.js: slug set {sorted(index_by_slug.keys())} "
                        f"does not match entries {md_slugs}"
                    )
                else:
                    report_pass("data/wiki-index.js: exact 1-to-1 slug sync with entries/*.md")

                broken_links: list[str] = []
                metadata_drift: list[str] = []
                for slug, item in index_by_slug.items():
                    expected_path = f"pages/{slug}/index.html"
                    if item.get("path") != expected_path:
                        metadata_drift.append(f"{slug}: path {item.get('path')!r} != {expected_path!r}")
                    md_fm = entry_meta.get(slug, {})
                    for field in ("title", "category", "phase", "date", "status", "summary", "links"):
                        if item.get(field) != md_fm.get(field):
                            metadata_drift.append(f"{slug}.{field} differs between wiki-index.js and entries/{slug}.md")
                    for target_slug in item.get("links", []):
                        if target_slug not in index_by_slug:
                            broken_links.append(f"{slug} -> {target_slug}")

                if metadata_drift:
                    report_fail(f"data/wiki-index.js metadata drift: {'; '.join(metadata_drift)}")
                else:
                    report_pass("data/wiki-index.js metadata matches Markdown sources")

                if broken_links:
                    report_fail(f"Broken wiki link(s) in wiki-index.js: {', '.join(broken_links)}")
                else:
                    report_pass("All wiki links resolve to existing entries")
            elif index_items is not None:
                report_fail("data/wiki-index.js: payload must be a JSON array")

    # 7. Validate root index.html
    root_index_path = ROOT / "index.html"
    if root_index_path.is_file():
        home_inspector = PageInspector()
        home_inspector.feed(root_index_path.read_text(encoding="utf-8"))
        home_hrefs = set(home_inspector.hrefs)

        if home_inspector.body_attrs.get("data-root") != "./" or home_inspector.body_attrs.get("data-slug") != "home":
            report_fail(f"index.html: <body> must have data-root='./' and data-slug='home'")
        else:
            report_pass("index.html: body data-root and data-slug match")

        missing_home_links = [s for s in md_slugs if f"pages/{s}/index.html" not in home_hrefs]
        if missing_home_links:
            report_fail(f"index.html: missing card link(s) for {', '.join(missing_home_links)}")
        else:
            report_pass("index.html: links to every published entry page")

        check_local_refs(root_index_path, home_inspector.hrefs + home_inspector.srcs, report_fail, report_pass, "index.html")

    print("-" * 60)
    print(f"Summary: {passed} passed, {failed} failed")
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
