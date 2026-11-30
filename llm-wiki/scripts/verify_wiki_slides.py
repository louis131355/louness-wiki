#!/usr/bin/env python3
"""Deterministic verifier for the Louness LLM Wiki and Teaching HTML Slides.

Uses Python 3 standard library only. Checks raw sources, compiled wiki
frontmatter, cross-source synthesis, zero broken [[wikilinks]], index/log
coverage, slide-plan.md synchronization, HTML structure, Louness design
tokens, per-slide source citations, and teaching readability budgets.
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


LLM_WIKI_ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = LLM_WIKI_ROOT / "raw"
WIKI_DIR = LLM_WIKI_ROOT / "wiki"
SOURCES_DIR = WIKI_DIR / "sources"
CONCEPTS_DIR = WIKI_DIR / "concepts"
SLIDES_DIR = LLM_WIKI_ROOT / "slides"

SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
WIKILINK_RE = re.compile(r"\[\[([^\[\]]+)\]\]")
SLIDE_PLAN_HEADING_RE = re.compile(r"^###\s+Slide\s+(\d+)\b", re.MULTILINE)
SLIDE_PLAN_SOURCES_RE = re.compile(r"^\-\s+\*\*Wiki 來源\*\*：(.+)$", re.MULTILINE)

LOUNESS_CSS_VARS = (
    "--bg:",
    "--surface:",
    "--ink:",
    "--accent:",
    "--teal:",
    "--amber:",
    "--crimson:",
)

MAX_NORMAL_SLIDE_CHARS = 700
MAX_QUIZ_SLIDE_CHARS = 950


class SlidesInspector(HTMLParser):
    """HTMLParser that inspects slides/index.html structure, citations, and text budgets."""

    def __init__(self) -> None:
        super().__init__()
        self.html_lang: str | None = None
        self.styles: list[str] = []
        self.hrefs: list[str] = []
        self.srcs: list[str] = []
        self.slides: list[dict[str, Any]] = []

        self._in_style = False
        self._in_script = False
        self._slide_depth = 0
        self._footer_depth = 0
        self._current_slide: dict[str, Any] | None = None

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        attr_map = {k: (v or "") for k, v in attrs}
        if tag == "html":
            self.html_lang = attr_map.get("lang")
        elif tag == "style":
            self._in_style = True
        elif tag == "script":
            self._in_script = True

        if "href" in attr_map:
            self.hrefs.append(attr_map["href"])
        if "src" in attr_map:
            self.srcs.append(attr_map["src"])

        classes = attr_map.get("class", "").split()
        if tag == "section" and "slide" in classes and self._current_slide is None:
            self._slide_depth = 1
            raw_sources = attr_map.get("data-wiki-sources", "")
            sources = [s.strip() for s in raw_sources.split(",") if s.strip()]
            self._current_slide = {
                "slide_num": attr_map.get("data-slide", ""),
                "title": attr_map.get("data-title", ""),
                "sources": sources,
                "text_chunks": [],
                "has_quiz": False,
            }
            return

        if self._current_slide is not None:
            if tag == "section":
                self._slide_depth += 1
            if tag == "footer" and "slide-sources" in classes:
                self._footer_depth = 1
            elif self._footer_depth > 0 and tag == "footer":
                self._footer_depth += 1
            if "quiz-card" in classes:
                self._current_slide["has_quiz"] = True

    def handle_endtag(self, tag: str) -> None:
        if tag == "style":
            self._in_style = False
        elif tag == "script":
            self._in_script = False

        if self._current_slide is not None:
            if self._footer_depth > 0 and tag == "footer":
                self._footer_depth -= 1
            if tag == "section":
                self._slide_depth -= 1
                if self._slide_depth == 0:
                    full_text = "".join(self._current_slide["text_chunks"])
                    compact_text = re.sub(r"\s+", "", full_text)
                    self._current_slide["char_count"] = len(compact_text)
                    self.slides.append(self._current_slide)
                    self._current_slide = None

    def handle_data(self, data: str) -> None:
        if self._in_style:
            self.styles.append(data)
            return
        if self._in_script:
            return
        if self._current_slide is not None and self._footer_depth == 0:
            self._current_slide["text_chunks"].append(data)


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
        return None, "missing opening '---' delimiter"

    end_idx = None
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            end_idx = idx
            break
    if end_idx is None:
        return None, "missing closing '---' delimiter"

    data: dict[str, Any] = {}
    for raw_line in lines[1:end_idx]:
        stripped = raw_line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        if ":" not in raw_line:
            return None, f"invalid frontmatter line: {raw_line!r}"
        key, raw_val = raw_line.split(":", 1)
        data[key.strip()] = parse_scalar(raw_val)

    return data, None


def is_external_or_anchor(url: str) -> bool:
    return (
        url == ""
        or url.startswith("#")
        or url.startswith("http://")
        or url.startswith("https://")
        or url.startswith("mailto:")
        or url.startswith("data:")
    )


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

    # 1. Raw sources check (>= 5 non-empty files)
    raw_files = sorted(RAW_DIR.glob("*.md")) if RAW_DIR.is_dir() else []
    non_empty_raw = [p for p in raw_files if p.read_text(encoding="utf-8").strip()]
    if len(non_empty_raw) < 5:
        report_fail(f"raw/ requires >= 5 non-empty markdown files, found {len(non_empty_raw)}")
    else:
        report_pass(f"raw/ contains {len(non_empty_raw)} non-empty immutable source files (>= 5)")

    # 2. Parse wiki/sources/*.md and wiki/concepts/*.md
    source_files = sorted(SOURCES_DIR.glob("*.md")) if SOURCES_DIR.is_dir() else []
    concept_files = sorted(CONCEPTS_DIR.glob("*.md")) if CONCEPTS_DIR.is_dir() else []

    source_meta: dict[str, dict[str, Any]] = {}
    concept_meta: dict[str, dict[str, Any]] = {}

    for path in source_files:
        slug = path.stem
        fm, err = parse_frontmatter(path)
        if err or fm is None:
            report_fail(f"wiki/sources/{path.name}: {err}")
            continue
        req = ("title", "slug", "type", "raw_file", "author_org", "url", "ingested_at", "concepts")
        missing = [k for k in req if k not in fm]
        if missing:
            report_fail(f"wiki/sources/{path.name}: missing key(s) {', '.join(missing)}")
            continue
        if fm.get("slug") != slug or not SLUG_RE.match(slug) or fm.get("type") != "source":
            report_fail(f"wiki/sources/{path.name}: invalid slug or type")
            continue
        if not (RAW_DIR / str(fm.get("raw_file", ""))).is_file():
            report_fail(f"wiki/sources/{path.name}: raw_file {fm.get('raw_file')!r} not found in raw/")
            continue
        source_meta[slug] = fm
        report_pass(f"wiki/sources/{path.name}: valid source frontmatter")

    for path in concept_files:
        slug = path.stem
        fm, err = parse_frontmatter(path)
        if err or fm is None:
            report_fail(f"wiki/concepts/{path.name}: {err}")
            continue
        req = ("title", "slug", "type", "status", "updated", "sources", "related")
        missing = [k for k in req if k not in fm]
        if missing:
            report_fail(f"wiki/concepts/{path.name}: missing key(s) {', '.join(missing)}")
            continue
        if fm.get("slug") != slug or not SLUG_RE.match(slug) or fm.get("type") != "concept":
            report_fail(f"wiki/concepts/{path.name}: invalid slug or type")
            continue
        concept_meta[slug] = fm
        report_pass(f"wiki/concepts/{path.name}: valid concept frontmatter")

    all_wiki_slugs = set(source_meta.keys()) | set(concept_meta.keys())

    # 3. Cross-source synthesis check (>= 2 valid sources per concept)
    for slug, fm in concept_meta.items():
        cited = fm.get("sources", [])
        if not isinstance(cited, list) or len(cited) < 2:
            report_fail(f"wiki/concepts/{slug}.md: must cite >= 2 source slugs, got {cited!r}")
            continue
        unknown = [s for s in cited if s not in source_meta]
        if unknown:
            report_fail(f"wiki/concepts/{slug}.md: unknown source slug(s) {', '.join(unknown)}")
        else:
            report_pass(f"wiki/concepts/{slug}.md: synthesizes {len(cited)} verified sources")

    # 4. Zero broken [[wikilinks]] across all wiki/*.md
    broken_wikilinks: list[str] = []
    all_wiki_md = sorted(WIKI_DIR.rglob("*.md")) if WIKI_DIR.is_dir() else []
    for md_path in all_wiki_md:
        content = md_path.read_text(encoding="utf-8")
        for match in WIKILINK_RE.finditer(content):
            target = match.group(1).strip()
            if target not in all_wiki_slugs:
                rel = md_path.relative_to(LLM_WIKI_ROOT)
                broken_wikilinks.append(f"{rel}: [[{target}]]")

    if broken_wikilinks:
        report_fail(f"Broken [[wikilink]](s): {'; '.join(broken_wikilinks)}")
    else:
        report_pass(f"All [[wikilinks]] across {len(all_wiki_md)} wiki files resolve cleanly")

    # 5. wiki/index.md and wiki/log.md coverage check
    for meta_file in ("index.md", "log.md"):
        mpath = WIKI_DIR / meta_file
        if not mpath.is_file():
            report_fail(f"wiki/{meta_file} is missing")
            continue
        text = mpath.read_text(encoding="utf-8")
        missing_refs = sorted([s for s in all_wiki_slugs if s not in text])
        if missing_refs:
            report_fail(f"wiki/{meta_file}: missing reference(s) to {', '.join(missing_refs)}")
        else:
            report_pass(f"wiki/{meta_file}: covers all {len(all_wiki_slugs)} source & concept slugs")

    # 6. Validate slides/slide-plan.md
    plan_path = SLIDES_DIR / "slide-plan.md"
    plan_slide_count = 0
    if not plan_path.is_file():
        report_fail("slides/slide-plan.md is missing")
    else:
        plan_text = plan_path.read_text(encoding="utf-8")
        plan_headings = SLIDE_PLAN_HEADING_RE.findall(plan_text)
        plan_sources = SLIDE_PLAN_SOURCES_RE.findall(plan_text)
        plan_slide_count = len(plan_headings)
        if plan_slide_count == 0 or plan_slide_count != len(plan_sources):
            report_fail(
                f"slides/slide-plan.md: slide headings ({plan_slide_count}) != source lines ({len(plan_sources)})"
            )
        else:
            bad_plan_slugs: list[str] = []
            for idx, line in enumerate(plan_sources, start=1):
                slugs = [s.strip().strip("`") for s in line.split(",") if s.strip()]
                for s in slugs:
                    if s not in all_wiki_slugs:
                        bad_plan_slugs.append(f"Slide {idx}: {s}")
            if bad_plan_slugs:
                report_fail(f"slides/slide-plan.md: unknown Wiki slug(s): {', '.join(bad_plan_slugs)}")
            else:
                report_pass(f"slides/slide-plan.md: {plan_slide_count} slides with valid Wiki slug citations")

    # 7. Validate slides/index.html
    html_path = SLIDES_DIR / "index.html"
    if not html_path.is_file():
        report_fail("slides/index.html is missing")
    else:
        inspector = SlidesInspector()
        inspector.feed(html_path.read_text(encoding="utf-8"))

        if inspector.html_lang != "zh-Hant":
            report_fail(f"slides/index.html: <html lang> should be 'zh-Hant', got {inspector.html_lang!r}")
        else:
            report_pass("slides/index.html: lang='zh-Hant'")

        combined_css = "\n".join(inspector.styles)
        missing_vars = [v for v in LOUNESS_CSS_VARS if v not in combined_css]
        if missing_vars:
            report_fail(f"slides/index.html: missing Louness CSS vars {', '.join(missing_vars)}")
        else:
            report_pass("slides/index.html: contains Louness :root design tokens")

        if plan_slide_count and len(inspector.slides) != plan_slide_count:
            report_fail(
                f"slides/index.html: slide count ({len(inspector.slides)}) != slide-plan.md ({plan_slide_count})"
            )
        else:
            report_pass(f"slides/index.html: slide count ({len(inspector.slides)}) matches slide-plan.md")

        # Per-slide citation and readability budget checks
        bad_slide_citations: list[str] = []
        over_budget_slides: list[str] = []
        for slide in inspector.slides:
            snum = slide.get("slide_num") or "?"
            sources = slide.get("sources", [])
            if not sources:
                bad_slide_citations.append(f"Slide {snum}: empty data-wiki-sources")
            else:
                unknown = [s for s in sources if s not in all_wiki_slugs]
                if unknown:
                    bad_slide_citations.append(f"Slide {snum}: unknown {', '.join(unknown)}")

            limit = MAX_QUIZ_SLIDE_CHARS if slide.get("has_quiz") else MAX_NORMAL_SLIDE_CHARS
            chars = int(slide.get("char_count", 0))
            if chars > limit:
                over_budget_slides.append(f"Slide {snum} ({chars} chars > {limit})")

        if bad_slide_citations:
            report_fail(f"slides/index.html citation errors: {'; '.join(bad_slide_citations)}")
        else:
            report_pass("slides/index.html: every slide declares valid Wiki source slugs")

        if over_budget_slides:
            report_fail(f"slides/index.html readability budget exceeded: {', '.join(over_budget_slides)}")
        else:
            max_used = max((int(s.get("char_count", 0)) for s in inspector.slides), default=0)
            report_pass(f"slides/index.html: all slides within teaching readability budget (peak {max_used} chars)")

        # Local link & relative path checks
        abs_paths: list[str] = []
        broken_local: list[str] = []
        for ref in inspector.hrefs + inspector.srcs:
            if is_external_or_anchor(ref):
                continue
            if ref.startswith("/"):
                abs_paths.append(ref)
                continue
            clean = ref.split("#", 1)[0].split("?", 1)[0]
            if clean and not (SLIDES_DIR / clean).resolve().exists():
                broken_local.append(ref)

        if abs_paths:
            report_fail(f"slides/index.html: forbidden root-absolute '/' path(s): {', '.join(abs_paths)}")
        else:
            report_pass("slides/index.html: zero root-absolute '/' paths")

        if broken_local:
            report_fail(f"slides/index.html: broken local link(s): {', '.join(broken_local)}")
        else:
            report_pass("slides/index.html: all local references resolve cleanly")

    print("-" * 60)
    print(f"Summary: {passed} passed, {failed} failed")
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
