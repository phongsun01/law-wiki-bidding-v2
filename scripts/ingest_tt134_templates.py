#!/usr/bin/env python3
"""
Ingest Mẫu số 3A & Mẫu số 3C của Thông tư 134/2026/TT-BTC vào wiki/documents/tt-134-2026/mau-ho-so/
Tái sử dụng các hàm chuẩn hóa từ ingest_tt79_templates.py.
"""

import re
from pathlib import Path

from ingest_tt79_templates import (
    RAW_DIR,
    ROOT,
    apply_footnotes_to_slice,
    clean_inline,
    extract_footnotes,
)

OUT_134_DIR = ROOT / "wiki" / "documents" / "tt-134-2026" / "mau-ho-so"


def write_134_page(rel_path: str, fm: dict, body: str):
    full_path = OUT_134_DIR / rel_path
    full_path.parent.mkdir(parents=True, exist_ok=True)
    fm_lines = ["---"]
    for k, v in fm.items():
        if isinstance(v, list):
            items = ", ".join(
                f'"{x}"' if ("/" in str(x) or ":" in str(x) or " " in str(x) or "[" in str(x)) else str(x)
                for x in v
            )
            fm_lines.append(f"{k}: [{items}]")
        elif isinstance(v, (int, bool)):
            fm_lines.append(f"{k}: {v}")
        else:
            val_s = str(v).replace('"', '\\"')
            fm_lines.append(f'{k}: "{val_s}"')
    fm_lines.append("---")
    content = "\n".join(fm_lines) + "\n\n" + body.strip() + "\n"
    full_path.write_text(content, encoding="utf-8")
    print(f"  ✓ Wrote {rel_path} ({len(content.encode('utf-8')) / 1024:.1f} KB)")


def ingest_134_template(cfg: dict):
    raw_lines = (RAW_DIR / cfg["raw_file"]).read_text(encoding="utf-8").splitlines()
    fn_start = cfg["fn_start"]
    fn_map = extract_footnotes(raw_lines, fn_start)
    body_lines = raw_lines[: fn_start - 1]

    out_lines = []
    toc_entries = []
    seen = set()

    for ln in body_lines:
        s = ln.strip()
        m_sec = re.match(r"^(?:\*\*)(I{1,3}|IV|V)\.\s+(.+?)\*\*$", s)
        if m_sec:
            roman = m_sec.group(1)
            title = m_sec.group(2).replace("**", "").strip()
            anchor = f"muc-{roman.lower()}"
            if anchor not in seen:
                seen.add(anchor)
                out_lines.append(f"## {roman}. {title} {{#{anchor}}}")
                toc_entries.append((f"{roman}. {title}", anchor))
                continue
        out_lines.append(ln)

    body_text = clean_inline("\n".join(out_lines))
    body_text = apply_footnotes_to_slice(body_text, fn_map)

    toc_md = ""
    if toc_entries:
        toc_lines = ["## Mục lục nội dung báo cáo thẩm định", ""]
        for lbl, anc in toc_entries:
            toc_lines.append(f"- [{lbl}](#{anc})")
        toc_md = "\n".join(toc_lines) + "\n\n---\n\n"

    full_body = f"""# Mẫu số {cfg['code']} — {cfg['full_title']}

**Thuộc:** [[documents/tt-134-2026|Thông tư 134/2026/TT-BTC]] ({cfg['dieu2_ref']})  
**Phạm vi áp dụng:** {cfg['applies_to']}  
**Điều luật & Khái niệm:** {cfg['related_links']}

{cfg['callout']}

---

{toc_md}{body_text}"""

    write_134_page(
        cfg["out_file"],
        {
            "type": "document-template",
            "document_id": "tt-134-2026",
            "template_code": cfg["code"],
            "title": f"Mẫu số {cfg['code']}: {cfg['full_title']}",
            "effective_date": "2026-09-09",
            "status": "active",
            "related_law_articles": cfg["related_articles"],
            "tags": cfg["tags"],
        },
        full_body,
    )


def main():
    print("🚀 Ingesting TT-134 templates (03A, 03C)...")
    templates = [
        {
            "raw_file": "tt134-03A-bctd-hsmt.md",
            "out_file": "mau-03a-bao-cao-tham-dinh-hsmt.md",
            "code": "3A",
            "full_title": "Mẫu Báo cáo thẩm định Hồ sơ mời thầu / Hồ sơ yêu cầu (Dùng chung qua mạng & không qua mạng)",
            "dieu2_ref": "Điểm a Khoản 3 Điều 2",
            "applies_to": "Thẩm định E-HSMT / HSMT / HSYC áp dụng cho cả đấu thầu qua mạng và không qua mạng",
            "related_links": "[[dieu-19-to-chuyen-gia|Điều 19]], [[dieu-44-noi-dung-ho-so|Điều 44]], [[dieu-81-trach-nhiem-to-tham-dinh|Điều 81]] | [[documents/nd-214-2025/chuong-11#dieu-135|Điều 135 NĐ 214/2025]] | [[to-tham-dinh|Tổ thẩm định]], [[ho-so-moi-thau|Hồ sơ mời thầu]]",
            "related_articles": [19, 44, 50, 81],
            "tags": ["thông-tư-134", "biểu-mẫu", "thẩm-định", "hsmt", "hsyc", "mau-3a"],
            "fn_start": 192,
            "callout": "> [!NOTE]\n> **Lưu ý thẩm quyền & miễn thẩm định ([[documents/nd-349-2026#dieu-5|Điều 5 NĐ 349/2026]]):** Đối với gói thầu chỉ định thầu thông thường, Chủ đầu tư **không bắt buộc** phải thẩm định HSYC; trường hợp có yêu cầu thẩm định thì thực hiện theo [[documents/nd-214-2025/chuong-11#dieu-135|Điều 135 NĐ 214/2025]] và lập báo cáo theo Mẫu số 3A này.",
        },
        {
            "raw_file": "tt134-03C-bctd-ket-qua.md",
            "out_file": "mau-03c-bao-cao-tham-dinh-kqlcnt.md",
            "code": "3C",
            "full_title": "Mẫu Báo cáo thẩm định Kết quả lựa chọn nhà thầu (Dùng chung qua mạng & không qua mạng)",
            "dieu2_ref": "Điểm c Khoản 3 Điều 2",
            "applies_to": "Thẩm định kết quả lựa chọn nhà thầu áp dụng cho cả đấu thầu qua mạng và không qua mạng",
            "related_links": "[[dieu-19-to-chuyen-gia|Điều 19]], [[dieu-61-xet-duyet-trung-thau-phi-tu-van|Điều 61]], [[dieu-81-trach-nhiem-to-tham-dinh|Điều 81]] | [[documents/nd-214-2025/chuong-11#dieu-136|Điều 136 NĐ 214/2025]] | [[to-tham-dinh|Tổ thẩm định]], [[ket-qua-lua-chon-nha-thau|Kết quả lựa chọn nhà thầu]]",
            "related_articles": [19, 50, 60, 61, 81],
            "tags": ["thông-tư-134", "biểu-mẫu", "thẩm-định", "kết-quả-lựa-chọn-nhà-thầu", "mau-3c"],
            "fn_start": 290,
            "callout": "> [!NOTE]\n> **Lưu ý đối chiếu quy trình ([[documents/tt-79-2025/chuong-03#dieu-31|Điều 31 TT 79]] & [[documents/nd-349-2026#dieu-5|Điều 5 NĐ 349/2026]]):** Tổ thẩm định lập Mẫu số 3C trên cơ sở Báo cáo đánh giá E-HSDT ([[documents/tt-79-2025/mau-ho-so/mau-14a-bao-cao-danh-gia-qt01|Mẫu 14A]] / [[documents/tt-79-2025/mau-ho-so/mau-14b-bao-cao-danh-gia-qt02|Mẫu 14B]]), biên bản đối chiếu tài liệu và thương thảo hợp đồng (nếu có). Đối với chỉ định thầu thông thường, Chủ đầu tư không bắt buộc thẩm định KQLCNT.",
        },
    ]
    for cfg in templates:
        ingest_134_template(cfg)
    print("✅ Done ingesting TT-134 Mẫu 3A & 3C.")


if __name__ == "__main__":
    main()
