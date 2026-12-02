## 2026-12-02 - Ingest Mẫu Báo cáo thẩm định 3A & 3C của Thông tư 134/2026/TT-BTC (COMPLETE)

**Date:** 2026-12-02  
**Source:** `raw/tt134-03A-bctd-hsmt.md`, `raw/tt134-03C-bctd-ket-qua.md`  
**Script:** `scripts/ingest_tt134_templates.py`  
**Output:**
- Tạo 2 trang biểu mẫu chuẩn hóa có Mục lục & Anchor trong `wiki/documents/tt-134-2026/mau-ho-so/`:
  - `mau-03a-bao-cao-tham-dinh-hsmt.md` (Mẫu số 3A: Báo cáo thẩm định HSMT/HSYC — 17,4 KB)
  - `mau-03c-bao-cao-tham-dinh-kqlcnt.md` (Mẫu số 3C: Báo cáo thẩm định KQLCNT — 26,0 KB)
- Nâng tổng kho tri thức `wiki/` lên **1.791 tệp**.
- Đấu nối liên kết vào `tt-134-2026.md`, Điều 19, 44, 81, Concepts (`to-tham-dinh`, `ket-qua-lua-chon-nha-thau`), Synthesis `thuc-tien-to-chuyen-gia-va-tham-dinh.md`, `INDEX.md`, `SCHEMA.md`, `README.md` và `SKILL.md`.

---

## 2026-12-01 - Bổ sung 4 Mẫu TT 79: 12C, 12D (Chào giá trực tuyến rút gọn) & 14A, 14B (Báo cáo đánh giá E-HSDT) (COMPLETE)

**Date:** 2026-12-01  
**Source:** `raw/tt79-mau-12c-cgttrg-mshh.md`, `raw/tt79-mau-12d-cgttrg-ptv.md`, `raw/tt-79-mau-14a.md`, `raw/tt-79-mau-14b.md`  
**Script:** `scripts/ingest_tt79_templates.py`  
**Output:**
- Tạo 4 trang biểu mẫu chuẩn hóa có Mục lục & Anchor trong `wiki/documents/tt-79-2025/mau-ho-so/`:
  - `mau-12c-chao-gia-truc-tuyen-rg-hang-hoa.md` (Mẫu 12C — 57,3 KB)
  - `mau-12d-chao-gia-truc-tuyen-rg-phi-tu-van.md` (Mẫu 12D — 51,5 KB)
  - `mau-14a-bao-cao-danh-gia-qt01.md` (Mẫu 14A Quy trình 01 — 54,1 KB)
  - `mau-14b-bao-cao-danh-gia-qt02.md` (Mẫu 14B Quy trình 02 — 30,7 KB)
- Nâng tổng số trang biểu mẫu TT 79 lên **26 trang** (tổng kho tri thức `wiki/`: **1.789 tệp**).
- Đấu nối liên kết vào Hub/Chương I & III TT 79, Điều 24, 50, 61, 80, các Concepts (`chao-gia-truc-tuyen`, `danh-gia-ho-so`, `to-chuyen-gia`), Syntheses, `INDEX.md`, `SCHEMA.md`, `README.md` và `SKILL.md`.

---

## 2026-12-01 - Chuẩn hóa Heading, Anchor & Mục lục cho toàn bộ Nghị định, Thông tư (COMPLETE)

**Date:** 2026-12-01  
**Script:** `scripts/normalize_document_anchors.py`  
**Output:**
- Chuẩn hóa **216 Điều và 19 Mục** trên 20 tệp văn bản quy phạm dưới luật trong `wiki/documents/`:
  - 14 chương `nd-214-2025/` (146 Điều, 19 Mục): chuyển sang heading chuẩn `## Mục Y {#muc-Y}` / `### Điều X {#dieu-X}` (bảo toàn anchor cũ `{#dieu-2-giai-thich-tu-ngu}`) và bổ sung `## Mục lục Điều khoản` ngay đầu mỗi chương.
  - `nd-349-2026.md` (28 Điều) & `tt-134-2026.md` (7 Điều): gắn anchor `{#dieu-X}` đồng nhất.
  - 4 chương `tt-79-2025/` (35 Điều): chuyển sang heading chuẩn có anchor `{#dieu-X}` và bổ sung `## Mục lục Điều khoản` đầu chương.
- Chạy `py scripts/lint.py`: **0 lỗi, 0 cảnh báo**.

---

## 2026-12-01 - Ingest Bộ Mẫu Hồ sơ & E-HSMT Thông tư 79/2025/TT-BTC (COMPLETE)

**Date:** 2026-12-01  
**Source:** `raw/tt79-mau-01a-02c.md`, `raw/tt79-mau-3a.md`, `raw/tt79-mau-4a.md`, `raw/tt79-mau-5a-ptv.md`, `raw/tt79-mau-6a-tv.md` (~1,58 MB, 10.173 dòng)  
**Script:** `scripts/ingest_tt79_templates.py`, `scripts/patch_tt79_templates_links.py`  
**Output:**
- Tạo **22 trang biểu mẫu chuẩn hóa** tại `wiki/documents/tt-79-2025/mau-ho-so/`:
  - Kế hoạch LCNT: `mau-01a-01b-ke-hoach-tong-the.md` (Mẫu 01A, 01B) và `mau-02a-02b-ke-hoach-lcnt.md` (Mẫu 02A, 02B).
  - 4 bộ E-HSMT qua mạng (mỗi bộ gồm 1 trang Hub + 4 mô-đun theo Phần nghiệp vụ: E-CDNT & E-BDL, Tiêu chuẩn đánh giá, Biểu mẫu dự thầu, Kỹ thuật/TOR & Hợp đồng): `mau-3a-xay-lap` (Xây lắp 1GĐ1T), `mau-4a-hang-hoa` (Hàng hóa & Mua sắm tập trung 1GĐ1T), `mau-5a-phi-tu-van` (Phi tư vấn 1GĐ1T), `mau-6a-tu-van` (Tư vấn 1GĐ2T).
- **Hợp nhất pháp lý theo Thông tư 134/2026/TT-BTC & Nghị định 349/2026/NĐ-CP:**
  - Nâng ngưỡng mua sắm nhỏ từ 50 triệu đồng lên **100 triệu đồng** tại Ghi chú Bảng số 1 và Bảng số 2 Mẫu 02A (điểm c khoản 3 Điều 6 TT 134/2026).
  - Thay thế toàn văn **Mẫu số 04A & Mẫu số 04B** (Bảo lãnh dự thầu / Chứng nhận bảo hiểm bảo lãnh) bản mới tại Chương IV của Mẫu 3A, 4A, 5A (điểm a, b khoản 3 Điều 6 TT 134/2026).
  - Bổ sung ghi chú đối chiếu Nghị định 349/2026/NĐ-CP về quản lý nhà thầu phụ, khôi phục hiệu lực E-HSDT/bảo đảm dự thầu, xử lý tình huống và các trường hợp miễn lập KHLCNT.
- **Chuẩn hóa kỹ thuật:** Bóc tách bảng bố cục 2 cột (E-CDNT, E-BDL, E-ĐKC, E-ĐKCT) sang heading chuẩn có gắn anchor; khôi phục số thứ tự Mục 1–60 E-ĐKC Mẫu 3A; chuyển 60 tham chiếu footnote sang `<sup>[n]</sup>` tránh xung đột wikilink; sửa công thức KaTeX và gỡ bỏ link rác ngoài.
- Khôi phục toàn văn 18 khoản **Điều 4** tại `wiki/documents/tt-79-2025/chuong-01.md`; chuyển `tt-79-2025.md` sang `status: amended`; đấu nối hai chiều với 13 Điều luật, 7 Concepts, 6 Syntheses, `INDEX.md`, `SCHEMA.md`, `README.md` và kỹ năng `tra-cuu-luat-dau-thau`.
- **Chi phí token chuyển đổi văn bản:** 0 tokens (100% Python deterministic pipeline).

---

## 2026-09-14 - Ingest Thông tư 134/2026/TT-BTC thay thế Thông tư 80/2025/TT-BTC (COMPLETE)

**Date:** 2026-09-14  
**Source:** `raw/tt-134-btc.md`  
**Output:**
- Tạo tài liệu quy chuẩn: `wiki/documents/tt-134-2026.md` (7 điều, 8 mẫu HSYC, 3 mẫu báo cáo đánh giá, 3 mẫu thẩm định, 6 mẫu kiểm tra, 2 mẫu giám sát).
- Chuyển `wiki/documents/tt-80-2025.md` sang `status: superseded`, gắn cảnh báo thay thế bởi TT 134/2026.
- Cập nhật điểm sửa đổi của TT 134 đối với Thông tư 79/2025/TT-BTC (Mẫu bảo lãnh dự thầu mới 04A, 04B và nâng hạn mức mua sắm lên 100 triệu).
- Cập nhật liên kết hướng dẫn tại các chuyên đề Syntheses, Luật Đấu thầu, INDEX.md, SCHEMA.md và README.md.

---

## 2026-09-14 - Audit toàn diện, sửa link/anchor hỏng, chuẩn hóa Schema & Linter (COMPLETE)

**Date:** 2026-09-14  
**Phạm vi:** Toàn bộ kho tri thức `wiki/` (1.762 files)  
**Nội dung thực hiện:**
1. **Sửa dứt điểm 100% link hỏng và anchor hỏng:**
   - Tạo stub `wiki/documents/nd-24-2024.md` (status: superseded) giải quyết triệt để 86 link hỏng từ syntheses và qa.
   - Sửa 67 link placeholder wildcard `dieu-XX-*` trong các chuyên đề syntheses thành slug điều luật chuẩn.
   - Sửa 44 link lệch tên file do đổi tên (`dieu-20-...`, `dieu-36-...`, `dieu-40-...`, `dieu-78-...`, `chuong-2`, `chuong-9`, `dieu-29a`, `dieu-29b`).
   - Sửa 16 anchor NĐ 214 trỏ đúng `documents/nd-214-2025/chuong-01#dieu-2-giai-thich-tu-ngu`.
   - Tạo 3 concept cốt lõi: `ben-moi-thau.md`, `nha-dau-tu.md`, `bao-dam-canh-tranh.md`.
2. **Viết lại SCHEMA.md và thay thế CLAUDE.md bằng Muse Skill:**
   - Viết lại toàn bộ `wiki/SCHEMA.md` định rõ taxonomy, nguyên tắc không ép 200 dòng đối với văn bản quy phạm pháp luật gốc, quy tắc mảng integer `related_articles`, và phương thức tra cứu Q&A qua grep.
   - Xóa `CLAUDE.md`, gỡ sạch các đường dẫn cá nhân macOS `/Users/xitrum/...` trong scripts và docs.
   - Tạo kỹ năng Muse chuẩn tại `skills/tra-cuu-luat-dau-thau/SKILL.md` và `.agents/skills/`.
3. **Sửa script và bổ sung công cụ Lint:**
   - Đổi hardcode paths trong `scripts/patch_tt79_batch_*.py` sang đường dẫn tương đối.
   - Viết `scripts/lint.py` kiểm tra tự động toàn diện: link, anchor, frontmatter, orphan, tags, index sync. Kết quả chạy đạt **0 lỗi, 0 cảnh báo**.
4. **Đồng bộ hóa chỉ mục, số liệu và ngày tháng:**
   - Cập nhật ngày tháng trong `INDEX.md` lên 2026-09-14.
   - Mở rộng `INDEX.md` liệt kê chi tiết đầy đủ 100 Điều luật (Điều 1 - 98 + Điều 29a, 29b) phân theo 10 chương.
   - Đồng bộ hóa số liệu trong `README.md` (100 articles = 98 + 29a + 29b, 38 concepts = 31 gốc + 4 NĐ214 + 3 mới).
5. **Chuẩn hóa Frontmatter & cập nhật Điều 23:**
   - Khắc phục lỗi YAML và chuẩn hóa frontmatter trên toàn bộ 100 articles (tags đầy đủ, clauses đồng bộ).
   - Loại bỏ các số trùng lặp trong `related_articles` (ví dụ `[4, 20, 29, 38]`).
   - Cập nhật nội dung hạn mức NĐ 349 (1 tỷ, 3 tỷ, 5 tỷ) trực tiếp vào thân bài và ghi chú của `dieu-23-chi-dinh-thau.md`, sửa `last_amended: 2026-09-09`.

---

## 2026-09-14 - Ingest Nghị định 349/2026/NĐ-CP sửa đổi NĐ 214 (COMPLETE)

**Date:** 2026-09-14  
**Source:** `raw/nd-349.md`  
**Output:**
- Tạo tài liệu hub và nội dung chi tiết: `wiki/documents/nd-349-2026.md` (28 điều)
- Cập nhật ghi chú sửa đổi tại `wiki/documents/nd-214-2025.md`, `chuong-01.md`, `chuong-05.md`
- Cập nhật liên kết văn bản hướng dẫn tại `wiki/articles/dieu-23-chi-dinh-thau.md`
- Cập nhật cẩm nang `wiki/syntheses/thuc-tien-chi-dinh-thau-va-chi-dinh-rut-gon.md` với hạn mức mới (1 tỷ, 3 tỷ, 5 tỷ)
- Cập nhật mục lục `wiki/INDEX.md`

---

## 2026-09-09 - Tier 7: Xây dựng 15 trang Syntheses Tổng hợp thực tiễn (COMPLETE)

**Output:** 15 chuyên đề tổng hợp chuyên sâu tại `wiki/syntheses/`
**Đúc kết từ:** 1.570 tình huống giải đáp thực tế của Cổng TTĐT Chính phủ
**Navigation:** Đã tạo `wiki/syntheses/INDEX.md` và cập nhật `wiki/INDEX.md`
**Chi phí token:** 0 tokens

---

## 2026-09-09 - Tier 6: Ingest 1.570 Q&A Chính phủ (COMPLETE)

**Source:** `raw/qa-chinhphu/` (1570 files)
**Strategy:** Hybrid Technical Ingest (0 Token)
**Output:**
- Đã tạo 1570 trang `wiki/qa/` với liên kết hai chiều
- Đã cập nhật mục 'Tình huống thực tiễn' vào 96 Điều luật
- Đã tạo `wiki/INDEX-QA.md`
- Chi phí token: 0 tokens

---

# Law-Wiki Bidding v2 - Change Log

## 2026-05-14 - Tier 5.2: Ingest Thông tư 80/2025 (COMPLETE)

### TT-80/2025/TT-BTC Ingest

**Date:** 2026-05-14  
**Source:** `raw/TT-80-BTC.md`  
**Strategy:** Single document file (no chapter structure)

**Output:**

1. **Single document file created:**
   - `documents/tt-80-2025.md`
   - Frontmatter: type, category, doc_type, code, title, implements, related_documents
   - Implements: Luật Đấu thầu 2023
   - Related: ND 214/2025, TT 79/2025

2. **Content:**
   - 6 articles (no chapter structure)
   - Mẫu hồ sơ yêu cầu (chỉ định thầu, mua sắm trực tiếp)
   - Mẫu báo cáo đánh giá (đấu thầu không qua mạng)
   - Mẫu báo cáo thẩm định
   - Mẫu kiểm tra hoạt động đấu thầu
   - Báo cáo tình hình thực hiện

**Structure difference:**
- TT-79: hub + 4 chapter files (35 articles)
- TT-80: single document file (6 articles)

**Thống kê:**
- TT-80 pages: 1 (single document)
- Total articles: 6
- Size: 175 lines

**Time:** ~30 minutes  
**Token:** ~15,000 tokens

**Next:** Complete legal document set (Law + ND214 + TT-79 + TT-80)

---

## 2026-05-14 - Tier 5.1: Ingest Thông tư 79/2025 (COMPLETE)

### TT-79/2025/TT-BTC Ingest

**Date:** 2026-05-14  
**Source:** `raw/TT-79-BTC.md`  
**Strategy:** Hub + chapter structure (không tách điều riêng)

**Output:**

1. **Hub file created:**
   - `documents/tt-79-2025.md`
   - Frontmatter: type, category, doc_type, code, title, implements, related_documents
   - Implements: Luật Đấu thầu 2023
   - Related: ND 214/2025

2. **Chapter files created (4):**
   - `documents/tt-79-2025/chuong-01.md` - Quy định chung (Điều 1-10)
   - `documents/tt-79-2025/chuong-02.md` - Cung cấp, đăng tải thông tin (Điều 11-25)
   - `documents/tt-79-2025/chuong-03.md` - Nội dung mẫu hồ sơ đấu thầu (Điều 26-32)
   - `documents/tt-79-2025/chuong-04.md` - Tổ chức thực hiện (Điều 33-35)

3. **Tier 1 - Chapter mapping:**
   - Ch I → Law [1,2,4,52,78,79,82] + ND214 [ch-01, ch-13]
   - Ch II → Law [7,8,52,78,79] + ND214 [ch-01, ch-13]
   - Ch III → Law [5,44,65,82] + ND214 [ch-02, ch-13]
   - Ch IV → ND214 [ch-01, ch-13]

4. **Tier 2 - Article patching (3 batches):**
   - Batch A (Điều 1-30): 6 articles patched
   - Batch B (Điều 31-60): 2 articles patched
   - Batch C (Điều 61-98): 4 articles patched
   - Total: 12 Law articles với TT-79 guidance links

**Bidirectional links:**
- Law articles → TT-79 chapters (via "Văn bản hướng dẫn" section)
- TT-79 chapters → Law articles (via related_law_articles frontmatter)
- TT-79 chapters → ND214 chapters (via related_decree_sections)

**Legal hierarchy:**
- Law (nền) → ND214 (chi tiết Luật) → TT-79 (chi tiết ND214)

**Thống kê:**
- TT-79 pages: 5 (1 hub + 4 chapters)
- Total articles: 35 (across 4 chapters)
- Law articles patched: 12
- Cross-references: ~16 links (Law ↔ TT-79)

**Time:** ~2 hours  
**Token:** ~70,000 tokens

**Next:** Ingest TT-80/2025 (if needed)

---

## 2026-05-03 - Tier 3.1: Extract Concepts (COMPLETE)

### Concept Extraction from Điều 4

**Date:** 2026-05-03 14:35 UTC  
**Source:** [[dieu-4-giai-thich-tu-ngu]] (33 khoản định nghĩa)  
**Strategy:** Manual extraction theo schema v2.3

**Concepts created:** 17/17 planned ✅

### Chủ thể (5 concepts)
1. ✅ [[chu-dau-tu]] - Chủ đầu tư (Khoản 2)
2. ✅ [[nha-thau]] - Nhà thầu (Khoản 26)
3. ✅ [[nha-thau-phu]] - Nhà thầu phụ (Khoản 27)
4. ✅ [[co-quan-co-tham-quyen]] - Cơ quan có thẩm quyền (Khoản 2a)
5. ✅ [[nguoi-co-tham-quyen]] - Người có thẩm quyền (Khoản 24)

### Đối tượng đấu thầu (3 concepts)
6. ✅ [[goi-thau]] - Gói thầu (Khoản 15)
7. ✅ [[hang-hoa]] - Hàng hóa (Khoản 17)
8. ✅ [[xay-lap]] - Xây lắp (Khoản 33)

### Quy trình (3 concepts)
9. ✅ [[dau-thau]] - Đấu thầu (Khoản 8)
10. ✅ [[dau-thau-qua-mang]] - Đấu thầu qua mạng (Khoản 9)
11. ✅ [[he-thong-mang-dau-thau-quoc-gia]] - Hệ thống mạng đấu thầu quốc gia (Khoản 18)

### Hồ sơ (4 concepts)
12. ✅ [[ho-so-moi-thau]] - Hồ sơ mời thầu (Khoản 21)
13. ✅ [[ho-so-du-thau]] - Hồ sơ dự thầu (Khoản 23)
14. ✅ [[ho-so-yeu-cau]] - Hồ sơ yêu cầu (Khoản 22)
15. ✅ [[ho-so-de-xuat]] - Hồ sơ đề xuất (Khoản 23)

### Dịch vụ (2 concepts)
16. ✅ [[dich-vu-tu-van]] - Dịch vụ tư vấn (Khoản 4)
17. ✅ [[dich-vu-phi-tu-van]] - Dịch vụ phi tư vấn (Khoản 5)

**Skipped concepts:**
- ❌ ben-moi-thau (Khoản 1) - Không focus vào đầu tư
- ❌ nha-dau-tu (Khoản 25) - Không focus vào đầu tư

**Content structure per concept:**
- Định nghĩa (trích nguyên văn từ Điều 4)
- Vai trò/Chức năng (nếu là chủ thể)
- Quyền hạn (nếu có)
- Trách nhiệm (nếu có)
- Điều liên quan (cross-references)
- Ví dụ áp dụng (case studies)
- Phân biệt (so sánh với concepts tương tự)

**Stats:**
- Total concepts: 17
- Total words: ~15,000 words
- Avg length: ~940 words/concept
- Cross-references: ~80 wiki links
- Time: ~30 minutes

**Next:** Tier 3.2 - Find related articles dựa trên concept graph

---

## 2026-05-03 - Schema v2.3 Migration (COMPLETE)

### Migration from v2.0 to v2.3

**Date:** 2026-05-03 10:05 UTC (initial), 10:20 UTC (fixed re-run)  
**Script:** `/Users/xitrum/projects/claude-cli/LAW-WIKI-BIDDING/scripts/migrate-to-v2.3.py`  
**Strategy:** Automated migration with regex parsing (no LLM calls)

**Changes:**
- Added markdown anchors to khoản: `### Khoản 1. Title {#khoan-1}`
- Added markdown anchors to điểm: `- **Điểm a.** Content {#khoan-1-diem-a}`
- Added frontmatter field: `total_clauses`
- Added frontmatter field: `anchors` array
- Updated citation field with `anchor` property

**Bug fix (10:20 UTC):**
- Fixed regex pattern to support both `Khoản 1.` and `Khoản 1:` formats
- Re-ran migration: 69 → 85 articles migrated

**Final Results:**
- ✅ Migrated: 85 articles (with khoản/điểm structure)
- ⚠️  Skipped: 15 articles (no khoản - single paragraph articles)
- ✅ Clause anchors: 1,017
- ✅ Point anchors: 404
- ✅ Total anchors: 1,421
- ✅ Malformed anchors: 0
- ✅ Backup created: `wiki.backup.v2.0.20260503_170555`

**Performance:**
- Execution time: ~10 seconds (each run)
- Token cost: 0 (pure Python regex)
- Files processed: 100
- Success rate: 85% (85/100)

**Validation:**
```bash
# Anchor count
grep -roh '{#khoan-' wiki/articles/*.md | wc -l  # 1,017
grep -roh '{#khoan-.*-diem-' wiki/articles/*.md | wc -l  # 404

# Malformed check
grep -oh '{#[^}]*}' wiki/articles/*.md | grep -v '{#khoan-[0-9]' | grep -v 'diem-'  # 0 results
```

**Example anchor links:**
- `[[dieu-23-chi-dinh-thau#khoan-1-diem-a]]` - Jump to điểm a khoản 1
- `[[dieu-3-ap-dung-luat#khoan-7-diem-g]]` - Jump to điểm g khoản 7

**Current state:**
- Articles (85): Schema v2.3 ✅ (with embedded anchors)
- Articles (15): Schema v2.0 (no khoản structure - correct)
- Chapters (10): Old schema (wiki links)
- Law (1): Old schema (type, category, name)

---

## 2026-05-01 - Tier 1: Law-level Pass (COMPLETE)

### Ingest Luật Đấu thầu Hợp nhất - Tier 1

**Source:** `raw/luat-22-25-90.md`  
**Target:** ``  
**Strategy:** 3-tier ingest theo schema v2.0

**Tier 1 Output:**

1. **Law file created:**
   - `laws/luat-dau-thau-2023.md`
   - Frontmatter: type, category, code, issued_by, issued_date, effective_date, replaces, amended_by
   - Structure: 10 chương, 98 điều
   - Văn bản liên quan: NĐ 214/2025, TT 79/2025, TT 80/2025
   - Note: Bộ Kế hoạch và Đầu tư → Bộ Tài chính

2. **Chapter files created (10):**
   - `chapters/chuong-1-quy-dinh-chung.md` (Điều 1-8)
   - `chapters/chuong-2-hinh-thuc-phuong-thuc.md` (Điều 9-30)
   - `chapters/chuong-3-ke-hoach.md` (Điều 31-42)
   - `chapters/chuong-4-quy-trinh-thu-tuc.md` (Điều 43-54)
   - `chapters/chuong-5-mua-sam-tap-trung.md` (Điều 55-62)
   - `chapters/chuong-6-phuong-phap-danh-gia.md` (Điều 63-76)
   - `chapters/chuong-7-hop-dong.md` (Điều 77-84)
   - `chapters/chuong-8-trach-nhiem.md` (Điều 85-90)
   - `chapters/chuong-9-quan-ly-nha-nuoc.md` (Điều 91-95)
   - `chapters/chuong-10-dieu-khoan-thi-hanh.md` (Điều 96-98)

3. **INDEX.md created:**
   - Laws section (1 law)
   - Chapters section (10 chapters)
   - Articles index structure (98 điều grouped by chapter)
   - Statistics

4. **LOG.md created:**
   - This file

**Thống kê:**
- Laws: 1 ✅
- Chapters: 10 ✅
- Articles: 0 (98 planned for Tier 2)
- Total pages: 11

**Time:** ~10 minutes  
**Token:** ~5,000 tokens

**Next:** Tier 2 - Article-level pass (98 điều in 10 batches)

---

**Version:** 2.0  
**Created:** 2026-05-01  
**Schema:** law-wiki-bidding-schema-v2.md

---

## 2026-05-01 to 2026-05-02 - Tier 2: Article-level Pass (COMPLETE)

### Ingest 100 Articles - Batches 1-10

**Strategy:** Batch processing theo chương, 10 batches × ~10 điều

**Tier 2 Output:**

1. **Article files created (100):**
   - Batch 1: Điều 1-19 (Chương I) - 19 articles ✅
   - Batch 2: Điều 20-29 + 29a, 29b (Chương II Mục 1) - 12 articles ✅
   - Batch 3: Điều 30-39 (Chương II Mục 2) - 10 articles ✅
   - Batch 4: Điều 40-49 (Chương III-IV) - 10 articles ✅
   - Batch 5: Điều 50-60 (Chương IV-VI) - 11 articles ✅
   - Batch 6: Điều 61-70 (Chương VI-VII) - 10 articles ✅
   - Batch 7: Điều 71-80 (Chương VII-VIII) - 10 articles ✅
   - Batch 8: Điều 81-88 (Chương VIII) - 8 articles ✅
   - Batch 9: Điều 89-94 (Chương IX) - 6 articles ✅
   - Batch 10: Điều 95-98 (Chương X) - 4 articles ✅

2. **Frontmatter fields (11 per article):**
   - law_id, article_number, title, chapter, chapter_title
   - effective_date, last_amended, amendment_history
   - status, summary, related_articles

3. **Naming convention:**
   - Format: `dieu-{num}-{slug}.md`
   - Example: `dieu-20-hinh-thuc-lua-chon.md`

4. **Cross-references added:**
   - Minimum 3 wiki links per article (schema v2.0 requirement)
   - Batch 9-10 articles enhanced with internal links
   - Hierarchical links: Article → Chapter → Law

5. **Chapter files updated:**
   - All 10 chapter files updated with article lists
   - Fixed duplicate chapter naming issues

6. **Quality checks:**
   - Lint: 0 broken links
   - Lint: 0 orphan pages
   - Lint: All articles meet minimum 3 wiki-link requirement
   - Obsidian config: `raw/` folder excluded from graph

**Thống kê:**
- Laws: 1 ✅
- Chapters: 10 ✅
- Articles: 100 ✅ (98 base + dieu-29a + dieu-29b)
- Total pages: 111
- Wiki links: ~350+
- Coverage: 100%

**Time:** ~6 hours (10 batches)  
**Token:** ~50,000 tokens

**Issues fixed:**
- Removed 8 misplaced files from root directory
- Fixed chapter numbering conflicts (chuong-8 vs chuong-9)
- Added wiki links to Batch 9-10 articles for schema compliance

**Next:** Tier 3 - Deep cross-reference pass + concept extraction

---

**Last updated:** 2026-05-02 01:08 UTC
