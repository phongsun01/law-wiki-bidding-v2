#!/usr/bin/env python3
"""
Idempotent script to add cross-links to TT-79 templates across:
- 12 Law Articles (wiki/articles/)
- 7 Core Concepts (wiki/concepts/)
- 6 Practical Syntheses (wiki/syntheses/)
"""

from pathlib import Path

WIKI = Path(__file__).resolve().parent.parent / "wiki"

ARTICLE_PATCHES = {
    "dieu-14-bao-dam-du-thau.md": [
        "- [[documents/tt-79-2025/mau-ho-so/mau-3a-xay-lap/phan-1c-bieu-mau-du-thau#mau-04a|Mẫu số 04A & 04B (TT 79, sửa đổi bởi TT 134/2026)]] - Mẫu Bảo lãnh dự thầu / Chứng nhận bảo hiểm bảo lãnh cho nhà thầu độc lập và liên danh",
    ],
    "dieu-36-ke-hoach-tong-the.md": [
        "- [[documents/tt-79-2025/mau-ho-so/mau-01a-01b-ke-hoach-tong-the|Mẫu số 01A & 01B (Thông tư 79/2025/TT-BTC)]] - Mẫu Tờ trình và Quyết định phê duyệt kế hoạch tổng thể lựa chọn nhà thầu",
    ],
    "dieu-37-nguyen-tac-lap-ke-hoach.md": [
        "- [[documents/tt-79-2025/mau-ho-so/mau-02a-02b-ke-hoach-lcnt|Mẫu số 02A & 02B (TT 79, sửa đổi bởi TT 134/2026)]] - Mẫu Tờ trình và Quyết định phê duyệt kế hoạch lựa chọn nhà thầu",
    ],
    "dieu-38-lap-ke-hoach.md": [
        "- [[documents/tt-79-2025/mau-ho-so/mau-02a-02b-ke-hoach-lcnt|Mẫu số 02A & 02B (TT 79, sửa đổi bởi TT 134/2026)]] - Mẫu Tờ trình và Quyết định phê duyệt kế hoạch lựa chọn nhà thầu",
    ],
    "dieu-39-noi-dung-ke-hoach.md": [
        "- [[documents/tt-79-2025/mau-ho-so/mau-02a-02b-ke-hoach-lcnt#mau-02a|Mẫu số 02A (Thông tư 79/2025/TT-BTC)]] - Bảng tổng hợp và giải trình nội dung kế hoạch lựa chọn nhà thầu",
    ],
    "dieu-40-phe-duyet-du-an.md": [
        "- [[documents/tt-79-2025/mau-ho-so/mau-02a-02b-ke-hoach-lcnt#mau-02b|Mẫu số 02B (Thông tư 79/2025/TT-BTC)]] - Mẫu Quyết định phê duyệt kế hoạch lựa chọn nhà thầu",
    ],
    "dieu-41-phe-duyet-du-toan.md": [
        "- [[documents/tt-79-2025/mau-ho-so/mau-02a-02b-ke-hoach-lcnt|Mẫu số 02A & 02B (TT 79, sửa đổi bởi TT 134/2026)]] - Mẫu lập, phê duyệt kế hoạch lựa chọn nhà thầu đối với dự toán mua sắm",
    ],
    "dieu-44-noi-dung-ho-so.md": [
        "- [[documents/tt-79-2025/mau-ho-so/mau-3a-xay-lap|Mẫu số 3A (TT 79)]] - E-HSMT Xây lắp 1 giai đoạn 1 túi hồ sơ",
        "- [[documents/tt-79-2025/mau-ho-so/mau-4a-hang-hoa|Mẫu số 4A (TT 79)]] - E-HSMT Mua sắm hàng hóa 1 giai đoạn 1 túi hồ sơ",
        "- [[documents/tt-79-2025/mau-ho-so/mau-5a-phi-tu-van|Mẫu số 5A (TT 79)]] - E-HSMT Dịch vụ phi tư vấn 1 giai đoạn 1 túi hồ sơ",
        "- [[documents/tt-79-2025/mau-ho-so/mau-6a-tu-van|Mẫu số 6A (TT 79)]] - E-HSMT Dịch vụ tư vấn 1 giai đoạn 2 túi hồ sơ",
    ],
    "dieu-50-dau-thau-qua-mang.md": [
        "- [[documents/tt-79-2025|Thông tư 79/2025/TT-BTC]] - Hệ thống mẫu E-HSMT qua mạng ([[documents/tt-79-2025/mau-ho-so/mau-3a-xay-lap|Mẫu 3A Xây lắp]], [[documents/tt-79-2025/mau-ho-so/mau-4a-hang-hoa|Mẫu 4A Hàng hóa]], [[documents/tt-79-2025/mau-ho-so/mau-5a-phi-tu-van|Mẫu 5A Phi tư vấn]], [[documents/tt-79-2025/mau-ho-so/mau-6a-tu-van|Mẫu 6A Tư vấn]])",
    ],
    "dieu-54-thoa-thuan-khung.md": [
        "- [[documents/tt-79-2025/mau-ho-so/mau-4a-hang-hoa/phan-2-3-4-ky-thuat-va-hop-dong#chuong-6-ttk|Phần 3B Mẫu số 4A (Hàng hóa)]] & [[documents/tt-79-2025/mau-ho-so/mau-5a-phi-tu-van/phan-2-3-4-ky-thuat-va-hop-dong#chuong-6-ttk|Phần 3B Mẫu số 5A (Phi tư vấn)]] - Điều kiện chung, điều kiện cụ thể và mẫu Thỏa thuận khung",
    ],
    "dieu-58-phuong-phap-phi-tu-van.md": [
        "- [[documents/tt-79-2025/mau-ho-so/mau-3a-xay-lap/phan-1b-tieu-chuan-danh-gia|Chương III Mẫu 3A (Xây lắp)]], [[documents/tt-79-2025/mau-ho-so/mau-4a-hang-hoa/phan-1b-tieu-chuan-danh-gia|Mẫu 4A (Hàng hóa)]], [[documents/tt-79-2025/mau-ho-so/mau-5a-phi-tu-van/phan-1b-tieu-chuan-danh-gia|Mẫu 5A (Phi tư vấn)]] - Tiêu chuẩn và phương pháp đánh giá E-HSDT",
    ],
    "dieu-59-phuong-phap-tu-van.md": [
        "- [[documents/tt-79-2025/mau-ho-so/mau-6a-tu-van/phan-1b-tieu-chuan-danh-gia|Chương III Mẫu số 6A (Tư vấn)]] - Tiêu chuẩn đánh giá kỹ thuật và tài chính đối với gói thầu dịch vụ tư vấn qua mạng",
    ],
    "dieu-65-ho-so-hop-dong.md": [
        "- [[documents/tt-79-2025/mau-ho-so/mau-3a-xay-lap/phan-2-3-ky-thuat-va-hop-dong#chuong-6-e-dkc|Phần Hợp đồng Mẫu 3A]], [[documents/tt-79-2025/mau-ho-so/mau-4a-hang-hoa/phan-2-3-4-ky-thuat-va-hop-dong#chuong-6-e-dkc|Mẫu 4A]], [[documents/tt-79-2025/mau-ho-so/mau-5a-phi-tu-van/phan-2-3-4-ky-thuat-va-hop-dong#chuong-6-e-dkc|Mẫu 5A]], [[documents/tt-79-2025/mau-ho-so/mau-6a-tu-van/phan-2-3-tor-va-hop-dong#chuong-6-e-dkc|Mẫu 6A]] - Điều kiện chung (E-ĐKC), Điều kiện cụ thể (E-ĐKCT) và Biểu mẫu hợp đồng điện tử",
    ],
}

CONCEPT_PATCHES = {
    "ke-hoach-lua-chon-nha-thau.md": [
        "- [[documents/tt-79-2025/mau-ho-so/mau-01a-01b-ke-hoach-tong-the|Mẫu số 01A & 01B (TT 79)]] - Tờ trình và Quyết định phê duyệt kế hoạch tổng thể LCNT",
        "- [[documents/tt-79-2025/mau-ho-so/mau-02a-02b-ke-hoach-lcnt|Mẫu số 02A & 02B (TT 79, sửa đổi bởi TT 134/2026)]] - Tờ trình và Quyết định phê duyệt kế hoạch LCNT",
    ],
    "ho-so-moi-thau.md": [
        "- [[documents/tt-79-2025/mau-ho-so/mau-3a-xay-lap|Mẫu số 3A]] (Xây lắp 1GĐ1T), [[documents/tt-79-2025/mau-ho-so/mau-4a-hang-hoa|Mẫu số 4A]] (Hàng hóa 1GĐ1T), [[documents/tt-79-2025/mau-ho-so/mau-5a-phi-tu-van|Mẫu số 5A]] (Phi tư vấn 1GĐ1T), [[documents/tt-79-2025/mau-ho-so/mau-6a-tu-van|Mẫu số 6A]] (Tư vấn 1GĐ2T)",
    ],
    "ho-so-du-thau.md": [
        "- [[documents/tt-79-2025/mau-ho-so/mau-3a-xay-lap/phan-1c-bieu-mau-du-thau|Biểu mẫu dự thầu Xây lắp (Mẫu 3A)]], [[documents/tt-79-2025/mau-ho-so/mau-4a-hang-hoa/phan-1c-bieu-mau-du-thau|Hàng hóa (Mẫu 4A)]], [[documents/tt-79-2025/mau-ho-so/mau-5a-phi-tu-van/phan-1c-bieu-mau-du-thau|Phi tư vấn (Mẫu 5A)]], [[documents/tt-79-2025/mau-ho-so/mau-6a-tu-van/phan-1c-bieu-mau-du-thau|Tư vấn (Mẫu 6A)]]",
    ],
    "xay-lap.md": [
        "- [[documents/tt-79-2025/mau-ho-so/mau-3a-xay-lap|Mẫu số 3A (Thông tư 79/2025/TT-BTC)]] - Bộ E-HSMT xây lắp qua mạng 01 giai đoạn 01 túi hồ sơ",
    ],
    "hang-hoa.md": [
        "- [[documents/tt-79-2025/mau-ho-so/mau-4a-hang-hoa|Mẫu số 4A (Thông tư 79/2025/TT-BTC)]] - Bộ E-HSMT mua sắm hàng hóa & mua sắm tập trung qua mạng 01 giai đoạn 01 túi hồ sơ",
    ],
    "dich-vu-phi-tu-van.md": [
        "- [[documents/tt-79-2025/mau-ho-so/mau-5a-phi-tu-van|Mẫu số 5A (Thông tư 79/2025/TT-BTC)]] - Bộ E-HSMT dịch vụ phi tư vấn qua mạng 01 giai đoạn 01 túi hồ sơ",
    ],
    "dich-vu-tu-van.md": [
        "- [[documents/tt-79-2025/mau-ho-so/mau-6a-tu-van|Mẫu số 6A (Thông tư 79/2025/TT-BTC)]] - Bộ E-HSMT dịch vụ tư vấn qua mạng 01 giai đoạn 02 túi hồ sơ",
    ],
}

SYNTHESIS_PATCHES = {
    "thuc-tien-ke-hoach-lua-chon-nha-thau.md": "- **Biểu mẫu áp dụng:** [[documents/tt-79-2025/mau-ho-so/mau-01a-01b-ke-hoach-tong-the|Mẫu 01A & 01B (KHTT)]], [[documents/tt-79-2025/mau-ho-so/mau-02a-02b-ke-hoach-lcnt|Mẫu 02A & 02B (KHLCNT — mức 100 triệu đồng theo TT 134/2026)]]",
    "thuc-tien-dau-thau-qua-mang.md": "- **Biểu mẫu E-HSMT cốt lõi:** [[documents/tt-79-2025/mau-ho-so/mau-3a-xay-lap|Mẫu 3A (Xây lắp)]], [[documents/tt-79-2025/mau-ho-so/mau-4a-hang-hoa|Mẫu 4A (Hàng hóa)]], [[documents/tt-79-2025/mau-ho-so/mau-5a-phi-tu-van|Mẫu 5A (Phi tư vấn)]], [[documents/tt-79-2025/mau-ho-so/mau-6a-tu-van|Mẫu 6A (Tư vấn)]]",
    "thuc-tien-bao-dam-du-thau.md": "- **Biểu mẫu bảo lãnh dự thầu mới nhất:** [[documents/tt-79-2025/mau-ho-so/mau-3a-xay-lap/phan-1c-bieu-mau-du-thau#mau-04a|Mẫu số 04A (Nhà thầu độc lập)]] & [[documents/tt-79-2025/mau-ho-so/mau-3a-xay-lap/phan-1c-bieu-mau-du-thau#mau-04b|Mẫu số 04B (Nhà thầu liên danh)]] *(đã cập nhật theo TT 134/2026)*",
    "thuc-tien-danh-gia-ho-so-du-thau.md": "- **Tiêu chuẩn đánh giá chuẩn (Chương III E-HSMT):** [[documents/tt-79-2025/mau-ho-so/mau-3a-xay-lap/phan-1b-tieu-chuan-danh-gia|Xây lắp (Mẫu 3A)]], [[documents/tt-79-2025/mau-ho-so/mau-4a-hang-hoa/phan-1b-tieu-chuan-danh-gia|Hàng hóa (Mẫu 4A)]], [[documents/tt-79-2025/mau-ho-so/mau-5a-phi-tu-van/phan-1b-tieu-chuan-danh-gia|Phi tư vấn (Mẫu 5A)]], [[documents/tt-79-2025/mau-ho-so/mau-6a-tu-van/phan-1b-tieu-chuan-danh-gia|Tư vấn (Mẫu 6A)]]",
    "thuc-tien-hop-dong-va-thanh-toan.md": "- **Điều kiện chung & cụ thể hợp đồng (E-ĐKC, E-ĐKCT):** [[documents/tt-79-2025/mau-ho-so/mau-3a-xay-lap/phan-2-3-ky-thuat-va-hop-dong#chuong-6-e-dkc|Hợp đồng Xây lắp (Mẫu 3A)]], [[documents/tt-79-2025/mau-ho-so/mau-4a-hang-hoa/phan-2-3-4-ky-thuat-va-hop-dong#chuong-6-e-dkc|Hàng hóa (Mẫu 4A)]], [[documents/tt-79-2025/mau-ho-so/mau-5a-phi-tu-van/phan-2-3-4-ky-thuat-va-hop-dong#chuong-6-e-dkc|Phi tư vấn (Mẫu 5A)]], [[documents/tt-79-2025/mau-ho-so/mau-6a-tu-van/phan-2-3-tor-va-hop-dong#chuong-6-e-dkc|Tư vấn (Mẫu 6A)]]",
    "thuc-tien-mua-sam-thuong-xuyen-tap-trung.md": "- **Biểu mẫu mua sắm & thỏa thuận khung:** [[documents/tt-79-2025/mau-ho-so/mau-02a-02b-ke-hoach-lcnt|Mẫu 02A & 02B (KHLCNT dự toán mua sắm)]], [[documents/tt-79-2025/mau-ho-so/mau-4a-hang-hoa/phan-2-3-4-ky-thuat-va-hop-dong#chuong-6-ttk|Thỏa thuận khung Hàng hóa (Mẫu 4A)]], [[documents/tt-79-2025/mau-ho-so/mau-5a-phi-tu-van/phan-2-3-4-ky-thuat-va-hop-dong#chuong-6-ttk|Thỏa thuận khung Phi tư vấn (Mẫu 5A)]]",
}


def patch_articles():
    for fname, bullets in ARTICLE_PATCHES.items():
        fpath = WIKI / "articles" / fname
        txt = fpath.read_text(encoding="utf-8")
        if "mau-ho-so/" in txt:
            print(f"  ✓ Article {fname} already linked")
            continue
        add_block = "\n".join(bullets)
        if "## Văn bản hướng dẫn" in txt:
            idx = txt.index("## Văn bản hướng dẫn")
            # Insert at end of "## Văn bản hướng dẫn" block (before next "---" or "## ")
            rest = txt[idx + len("## Văn bản hướng dẫn") :]
            m_pos = rest.find("\n---")
            next_h = rest.find("\n## ")
            candidates = [p for p in (m_pos, next_h) if p != -1]
            cut = min(candidates) if candidates else len(rest)
            before = txt[: idx + len("## Văn bản hướng dẫn") + cut].rstrip()
            after = txt[idx + len("## Văn bản hướng dẫn") + cut :]
            txt = before + "\n" + add_block + "\n" + after
        elif "## Tình huống thực tiễn" in txt:
            sec = "## Văn bản hướng dẫn\n\n" + add_block + "\n\n---\n\n"
            txt = txt.replace("## Tình huống thực tiễn", sec + "## Tình huống thực tiễn", 1)
        else:
            txt = txt.rstrip() + "\n\n## Văn bản hướng dẫn\n\n" + add_block + "\n"
        fpath.write_text(txt, encoding="utf-8")
        print(f"  ✓ Patched article {fname}")


def patch_concepts():
    for fname, bullets in CONCEPT_PATCHES.items():
        fpath = WIKI / "concepts" / fname
        txt = fpath.read_text(encoding="utf-8")
        if "mau-ho-so/" in txt:
            print(f"  ✓ Concept {fname} already linked")
            continue
        block = "## Biểu mẫu áp dụng\n\n" + "\n".join(bullets) + "\n\n"
        if "## Tham khảo" in txt:
            txt = txt.replace("## Tham khảo", block + "## Tham khảo", 1)
        else:
            txt = txt.rstrip() + "\n\n" + block.rstrip() + "\n"
        fpath.write_text(txt, encoding="utf-8")
        print(f"  ✓ Patched concept {fname}")


def patch_syntheses():
    for fname, bullet_line in SYNTHESIS_PATCHES.items():
        fpath = WIKI / "syntheses" / fname
        txt = fpath.read_text(encoding="utf-8")
        if "mau-ho-so/" in txt:
            print(f"  ✓ Synthesis {fname} already linked")
            continue
        lines = txt.splitlines()
        out = []
        inserted = False
        for line in lines:
            out.append(line)
            if not inserted and line.startswith("- **Văn bản hướng dẫn:**"):
                out.append(bullet_line)
                inserted = True
        if not inserted:
            out.append("")
            out.append(bullet_line)
        fpath.write_text("\n".join(out) + "\n", encoding="utf-8")
        print(f"  ✓ Patched synthesis {fname}")


if __name__ == "__main__":
    print("🔗 Patching cross-links to TT-79 templates...")
    patch_articles()
    patch_concepts()
    patch_syntheses()
    print("✅ Done patching cross-links.")
