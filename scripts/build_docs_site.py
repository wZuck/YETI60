#!/usr/bin/env python3
"""Stage YETI60 bilingual Markdown docs and assets for MkDocs Material."""

from __future__ import annotations

import configparser
import os
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STAGED_DOCS = ROOT / ".site-work" / "docs"
GITHUB_REPO = "https://github.com/wZuck/YETI60"
GITHUB_BRANCH = "master"

IGNORE_DIRS = {
    "EC60",
    "felk60",
    ".git",
    ".render-work",
    ".assembly-work",
    ".firmware-work",
    ".study-work",
    ".site-work",
    "site",
    ".history",
    "__pycache__",
    ".pytest_cache",
}

IMAGE_EXTS = {".png", ".svg", ".jpg", ".jpeg", ".gif", ".webp"}

ALERT_MAP = {
    "NOTE": "note",
    "TIP": "tip",
    "IMPORTANT": "important",
    "WARNING": "warning",
    "CAUTION": "danger",
}

LANG_SWITCHER_RE = re.compile(
    r"^(?:(?:\[?English\]?(?:\([^)]+\))?\s*\|\s*(?:\[?(?:Chinese|简体中文|中文)\]?(?:\([^)]+\))?)))\s*$"
)
MD_LINK_RE = re.compile(r"(!?\[[^\]]*\])\(([^)]+)\)")


def load_upstream_dirs() -> list[Path]:
    cfg = configparser.ConfigParser()
    cfg.read(ROOT / ".gitmodules")
    return [(ROOT / cfg[s]["path"]).resolve() for s in cfg.sections() if "path" in cfg[s]]


RAYTAC_ENTRY_FILES = {
    Path("variants/raytac/README.md"),
    Path("variants/raytac/README.zh-CN.md"),
    Path("variants/raytac/BUILD.md"),
    Path("variants/raytac/BUILD.zh-CN.md"),
    Path("variants/raytac/OPEN-BENCH.md"),
    Path("variants/raytac/OPEN-BENCH.zh-CN.md"),
    Path("variants/raytac/hardware/usb-short-route/FIRST-ARTICLE.md"),
    Path("variants/raytac/hardware/usb-short-route/FIRST-ARTICLE.zh-CN.md"),
}


def repo_to_staged_rel(rel: Path) -> tuple[str, Path] | None:
    """Map a repo-relative Markdown path to (locale, path_inside_locale)."""
    if rel.parts and rel.parts[0] == "delivery":
        return None
    if rel.parts and rel.parts[0] == "variants" and rel not in RAYTAC_ENTRY_FILES:
        return None
    zh = rel.name.endswith(".zh-CN.md")
    locale = "zh" if zh else "en"
    base_name = rel.name[:-9] + ".md" if zh else rel.name

    # Root-level docs
    if len(rel.parts) == 1:
        mapping = {
            "README.md": Path("index.md"),
            "START-HERE.md": Path("start-here.md"),
            "BUILD.md": Path("build.md"),
        }
        target = mapping.get(base_name)
        return (locale, target) if target else None

    # Strip leading 'docs/' prefix for primary docs
    if rel.parts[0] == "docs":
        inner = Path(*rel.parts[1:-1], "index.md" if base_name == "README.md" else base_name)
        return (locale, inner)

    # Keep firmware/, mechanical/, variants/ under their own folder names
    if rel.parts[0] in {"firmware", "mechanical", "variants"}:
        inner = Path(*rel.parts[:-1], "index.md" if base_name == "README.md" else base_name)
        return (locale, inner)

    return None


def convert_github_alerts(text: str) -> str:
    """Convert GitHub-style > [!IMPORTANT] alerts to MkDocs Material admonitions."""
    lines = text.splitlines()
    out: list[str] = []
    i = 0
    while i < len(lines):
        m = re.match(r"^>\s*\[!(NOTE|TIP|IMPORTANT|WARNING|CAUTION)\]\s*$", lines[i])
        if not m:
            out.append(lines[i])
            i += 1
            continue
        admonition = ALERT_MAP[m.group(1)]
        body: list[str] = []
        i += 1
        while i < len(lines) and (lines[i].startswith(">") or lines[i].strip() == ""):
            if lines[i].strip() == "":
                # Stop at blank line outside blockquote
                break
            content = re.sub(r"^>\s?", "", lines[i])
            body.append(content)
            i += 1
        out.append(f"!!! {admonition}")
        if not body:
            out.append("    ")
        else:
            for b in body:
                out.append(f"    {b}" if b else "")
        out.append("")
    return "\n".join(out) + "\n"


def strip_leading_lang_switcher(text: str) -> str:
    lines = text.splitlines()
    out: list[str] = []
    removed = False
    for idx, line in enumerate(lines):
        if idx < 6 and not removed and LANG_SWITCHER_RE.match(line.strip()):
            removed = True
            continue
        out.append(line)
    while out and out[0].strip() == "":
        out.pop(0)
    return "\n".join(out) + "\n"


def stage_soldering_html() -> dict[Path, Path]:
    """Copy the standalone 12-step illustrated soldering HTML and SVGs into assets/soldering/."""
    src_dir = ROOT / "docs" / "assembly" / "e73-corner"
    dst_dir = STAGED_DOCS / "assets" / "soldering"
    dst_dir.mkdir(parents=True, exist_ok=True)

    images_src = src_dir / "images"
    images_dst = dst_dir / "images"
    if images_src.is_dir():
        shutil.copytree(images_src, images_dst, dirs_exist_ok=True)

    html_map: dict[Path, Path] = {}
    for fname, is_zh in [("soldering.html", False), ("soldering.zh-CN.html", True)]:
        src_file = src_dir / fname
        if not src_file.is_file():
            continue
        dst_file = dst_dir / fname
        content = src_file.read_text(encoding="utf-8")

        # Rewrite bottom relative .md links to built MkDocs URLs
        prefix = "../../zh/" if is_zh else "../../"
        content = content.replace(
            'href="../../installation/04-switches-and-plate.md"',
            f'href="{prefix}installation/04-switches-and-plate/"',
        )
        content = content.replace(
            'href="../../installation/04-switches-and-plate.zh-CN.md"',
            f'href="{prefix}installation/04-switches-and-plate/"',
        )
        content = content.replace(
            'href="../../installation/02-firmware-and-calibration.md"',
            f'href="{prefix}installation/02-firmware-and-calibration/"',
        )
        content = content.replace(
            'href="../../installation/02-firmware-and-calibration.zh-CN.md"',
            f'href="{prefix}installation/02-firmware-and-calibration/"',
        )

        # Add a convenient link back to the main docs site in the header
        back_href = f"{prefix}installation/01-pcb-soldering/"
        back_label = "← 返回 YETI60 文档" if is_zh else "← Back to YETI60 Docs"
        content = content.replace(
            "<header><strong>",
            f'<header><span><a href="{back_href}" style="margin-right:16px">{back_label}</a><strong>',
            1,
        )
        content = content.replace("</strong>", "</strong></span>", 1)

        dst_file.write_text(content, encoding="utf-8")
        html_map[src_file.resolve()] = dst_file.resolve()
    return html_map


def build_site_docs() -> None:
    if STAGED_DOCS.exists():
        shutil.rmtree(STAGED_DOCS)
    (STAGED_DOCS / "en").mkdir(parents=True, exist_ok=True)
    (STAGED_DOCS / "zh").mkdir(parents=True, exist_ok=True)

    upstream_dirs = load_upstream_dirs()

    # Discover all project-owned Markdown files
    staged_map: dict[Path, tuple[str, Path]] = {}
    for p in sorted(ROOT.rglob("*.md")):
        if any(p.resolve().is_relative_to(u) for u in upstream_dirs):
            continue
        rel = p.relative_to(ROOT)
        if set(rel.parts) & IGNORE_DIRS:
            continue
        mapped = repo_to_staged_rel(rel)
        if mapped is not None:
            staged_map[p.resolve()] = mapped

    # Stage standalone soldering HTML + SVGs
    soldering_html_map = stage_soldering_html()

    copied_assets: dict[Path, Path] = {}

    def stage_image(src_resolved: Path) -> Path:
        if src_resolved not in copied_assets:
            rel = src_resolved.relative_to(ROOT)
            dst = STAGED_DOCS / "assets" / "repo" / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src_resolved, dst)
            copied_assets[src_resolved] = dst.resolve()
        return copied_assets[src_resolved]

    # Process each Markdown file
    for src_resolved, (locale, inner_path) in staged_map.items():
        dst_file = (STAGED_DOCS / locale / inner_path).resolve()
        dst_file.parent.mkdir(parents=True, exist_ok=True)

        text = src_resolved.read_text(encoding="utf-8")
        text = strip_leading_lang_switcher(text)
        text = convert_github_alerts(text)

        def rewrite_link(match: re.Match[str]) -> str:
            label, raw_target = match.groups()
            is_image = label.startswith("!")

            # Split optional title and anchor
            target_part = raw_target.strip()
            title_suffix = ""
            if " " in target_part and not target_part.startswith("<"):
                target_part, rest = target_part.split(" ", 1)
                title_suffix = " " + rest
            target_clean = target_part.strip("<>")

            if (
                not target_clean
                or target_clean.startswith("#")
                or re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", target_clean)
                or target_clean.startswith("/")
            ):
                return match.group(0)

            path_str, has_hash, anchor = target_clean.partition("#")
            anchor_suffix = f"#{anchor}" if has_hash else ""

            resolved = (src_resolved.parent / path_str).resolve()

            # 1. Link to another staged Markdown document
            if resolved in staged_map:
                target_locale, target_inner = staged_map[resolved]
                target_dst = (STAGED_DOCS / target_locale / target_inner).resolve()
                if target_locale == locale:
                    rel_url = Path(os.path.relpath(target_dst, dst_file.parent)).as_posix()
                else:
                    # Cross-locale link (rare after stripping switcher)
                    rel_url = Path(os.path.relpath(target_dst, dst_file.parent)).as_posix()
                return f"{label}({rel_url}{anchor_suffix}{title_suffix})"

            # 2. Link to standalone illustrated soldering HTML
            if resolved in soldering_html_map:
                target_dst = soldering_html_map[resolved]
                rel_url = Path(os.path.relpath(target_dst, dst_file.parent)).as_posix()
                return f"{label}({rel_url}{anchor_suffix}{title_suffix})"

            # 3. Local image asset
            if resolved.is_file() and (is_image or resolved.suffix.lower() in IMAGE_EXTS):
                asset_dst = stage_image(resolved)
                rel_url = Path(os.path.relpath(asset_dst, dst_file.parent)).as_posix()
                return f"{label}({rel_url}{anchor_suffix}{title_suffix})"

            # 4. Other repo files/directories -> GitHub blob/tree URL
            if resolved.exists() and resolved.is_relative_to(ROOT):
                repo_rel = resolved.relative_to(ROOT).as_posix()
                kind = "tree" if resolved.is_dir() else "blob"
                gh_url = f"{GITHUB_REPO}/{kind}/{GITHUB_BRANCH}/{repo_rel}{anchor_suffix}"
                return f"{label}({gh_url}{title_suffix})"

            return match.group(0)

        text = MD_LINK_RE.sub(rewrite_link, text)
        if inner_path.parts and inner_path.parts[0] == "variants":
            text = "---\nsearch:\n  exclude: true\n---\n\n" + text
        dst_file.write_text(text, encoding="utf-8")

    print(
        f"Staged {len(staged_map)} Markdown files, {len(copied_assets)} image assets, "
        f"and {len(soldering_html_map)} standalone soldering HTML guides into {STAGED_DOCS.relative_to(ROOT)}"
    )


if __name__ == "__main__":
    build_site_docs()
