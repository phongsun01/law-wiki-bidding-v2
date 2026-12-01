#!/usr/bin/env python3
"""
normalize_document_anchors.py — Chuẩn hóa Heading, gắn Anchor {#dieu-X}/{#muc-Y}
và chèn Mục lục Điều khoản đầu trang cho các văn bản quy phạm dưới luật trong wiki/documents/:
- 14 chương Nghị định 214/2025/NĐ-CP (146 Điều, 19 Mục)
- Nghị định 349/2026/NĐ-CP (28 Điều)
- 4 chương Thông tư 79/2025/TT-BTC (35 Điều)
- Thông tư 134/2026/TT-BTC (7 Điều)

Idempotent: chạy lại nhiều lần không tạo trùng Mục lục hay trùng anchor.
"""

import re
from pathlib import Path

DOCS_DIR = Path(__file__).resolve().parent.parent / "wiki" / "documents"


def clean_heading_text(raw: str) -> str:
    """Remove bold markers and trailing existing anchor from a heading line."""
    t = re.sub(r"\s*\{#[^}]+\}\s*$", "", raw).strip()
    t = re.sub(r"^#+\s*", "", t).strip()
    t = t.replace("**", "").strip()
    t = re.sub(r"\s{2,}", " ", t)
    return t


def normalize_chapter_file(fpath: Path, add_toc: bool = True):
    txt = fpath.read_text(encoding="utf-8")
    lines = txt.splitlines()

    # Remove old auto-generated TOC block if re-running
    cleaned_lines = []
    in_old_toc = False
    for ln in lines:
        if ln.strip() == "## Mục lục Điều khoản":
            in_old_toc = True
            continue
        if in_old_toc:
            if ln.strip() == "---":
                in_old_toc = False
                continue
            continue
        cleaned_lines.append(ln)
    lines = cleaned_lines

    toc_entries = []
    new_lines = []
    seen_anchors = set()

    for ln in lines:
        s = ln.strip()

        # Match Mục heading: **Mục 1. ...** or ## Mục 1. ...
        m_muc = re.match(r"^(?:##\s*|\*\*)Mục\s+(\d+)\b", s)
        if m_muc:
            muc_num = m_muc.group(1)
            title = clean_heading_text(s)
            anchor = f"muc-{muc_num}"
            if anchor in seen_anchors:
                anchor = f"{anchor}-2"
            seen_anchors.add(anchor)
            new_lines.append(f"## {title} {{#{anchor}}}")
            toc_entries.append(("muc", title, anchor))
            continue

        # Match Điều heading: **Điều 1. ...** or ## Điều 2. ... {#...} or ### Điều 1. ...
        m_dieu = re.match(r"^(?:#{2,3}\s*|\*\*)Điều\s+(\d+[a-z]?)\.", s)
        if m_dieu:
            dieu_num = m_dieu.group(1)
            # Preserve existing explicit custom anchor (e.g. {#dieu-2-giai-thich-tu-ngu})
            m_existing = re.search(r"\{#([^}]+)\}\s*$", s)
            anchor = m_existing.group(1) if m_existing else f"dieu-{dieu_num}"
            if anchor in seen_anchors:
                # Duplicate Điều number (unlikely inside one chapter)
                suffix = 2
                while f"{anchor}-{suffix}" in seen_anchors:
                    suffix += 1
                anchor = f"{anchor}-{suffix}"
            seen_anchors.add(anchor)
            title = clean_heading_text(s)
            new_lines.append(f"### {title} {{#{anchor}}}")
            toc_entries.append(("dieu", title, anchor))
            continue

        new_lines.append(ln)

    if add_toc and toc_entries:
        toc_block = ["", "## Mục lục Điều khoản", ""]
        for kind, title, anchor in toc_entries:
            if kind == "muc":
                toc_block.append(f"- **[{title}](#{anchor})**")
            else:
                indent = "  " if any(k == "muc" for k, _, _ in toc_entries) else ""
                toc_block.append(f"{indent}- [{title}](#{anchor})")
        toc_block.extend(["", "---", ""])

        # Insert TOC right after the first H1 (# ...) heading
        inserted = False
        final_lines = []
        for ln in new_lines:
            final_lines.append(ln)
            if not inserted and ln.startswith("# "):
                final_lines.extend(toc_block)
                inserted = True
        new_lines = final_lines

    fpath.write_text("\n".join(new_lines).rstrip() + "\n", encoding="utf-8")
    return len([x for x in toc_entries if x[0] == "dieu"]), len([x for x in toc_entries if x[0] == "muc"])


def main():
    total_dieu = 0
    total_muc = 0

    print("🔧 Chuẩn hóa Heading + Anchor + Mục lục cho 14 chương NĐ 214/2025...")
    for f in sorted((DOCS_DIR / "nd-214-2025").glob("chuong-*.md")):
        d, m = normalize_chapter_file(f, add_toc=True)
        total_dieu += d
        total_muc += m
        print(f"  ✓ nd-214-2025/{f.name}: {d} Điều, {m} Mục")

    print("\n🔧 Gắn Anchor cho NĐ 349/2026 (giữ nguyên Mục lục hiện có)...")
    d, m = normalize_chapter_file(DOCS_DIR / "nd-349-2026.md", add_toc=False)
    total_dieu += d
    print(f"  ✓ nd-349-2026.md: {d} Điều")

    print("\n🔧 Chuẩn hóa Heading + Anchor + Mục lục cho 4 chương TT 79/2025...")
    for f in sorted((DOCS_DIR / "tt-79-2025").glob("chuong-*.md")):
        d, m = normalize_chapter_file(f, add_toc=True)
        total_dieu += d
        print(f"  ✓ tt-79-2025/{f.name}: {d} Điều")

    print("\n🔧 Gắn Anchor cho TT 134/2026...")
    d, m = normalize_chapter_file(DOCS_DIR / "tt-134-2026.md", add_toc=False)
    total_dieu += d
    print(f"  ✓ tt-134-2026.md: {d} Điều")

    print(f"\n✅ Hoàn tất! Đã chuẩn hóa tổng cộng {total_dieu} Điều và {total_muc} Mục.")


if __name__ == "__main__":
    main()
