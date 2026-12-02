---
name: tra-cuu-luat-dau-thau
description: Tra cứu quy định pháp luật Đấu thầu Việt Nam (Luật 22/2023, NĐ 214/2025, NĐ 349/2026, TT 79 + bộ biểu mẫu KHLCNT & E-HSMT, TT 134 (thay TT 80), 1.570 Q&A nghiệp vụ và 15 chuyên đề thực tiễn)
---

# Kỹ năng Tra cứu Pháp luật Đấu thầu (law-wiki-bidding-v2)

Kỹ năng này hướng dẫn Muse / AI Agent truy cập, định vị và giải đáp chính xác các thắc mắc về đấu thầu dựa trên kho tri thức chuẩn `law-wiki-bidding-v2`.

## 1. Bản đồ Kho tri thức (Knowledge Base Layout)

- **Thư mục làm việc:** `wiki/` (Vault Obsidian tại thư mục gốc repository).
- **Văn bản pháp luật gốc & Biểu mẫu hướng dẫn:**
  - `wiki/laws/luat-dau-thau-2023.md`: Luật Đấu thầu số 22/2023/QH15 (hợp nhất Luật 57/2024 và Luật 90/2025).
  - `wiki/articles/`: 100 điều luật chi tiết (Điều 1 đến Điều 98, bao gồm Điều 29a, Điều 29b chèn thêm).
  - `wiki/documents/nd-214-2025/`: Nghị định 214/2025/NĐ-CP (hướng dẫn thi hành Luật Đấu thầu, chia theo 14 chương).
  - `wiki/documents/nd-349-2026.md`: Nghị định 349/2026/NĐ-CP (sửa đổi NĐ 214, điều chỉnh nâng hạn mức chỉ định thầu lên 1 tỷ, 3 tỷ, 5 tỷ).
  - `wiki/documents/nd-24-2024.md`: Nghị định 24/2024/NĐ-CP (*Status: superseded* - lưu vết lịch sử).
  - `wiki/documents/tt-79-2025/`: Thông tư 79/2025/TT-BTC (4 chương điều khoản + thư mục `mau-ho-so/` chứa 26 trang biểu mẫu cốt lõi: KHLCNT Mẫu 01A–02B, 4 bộ E-HSMT `mau-3a-xay-lap`, `mau-4a-hang-hoa`, `mau-5a-phi-tu-van`, `mau-6a-tu-van`, Chào giá trực tuyến rút gọn `12C`, `12D` và Báo cáo đánh giá `14A`, `14B` đã hợp nhất sửa đổi từ TT 134/2026).
  - `wiki/documents/tt-134-2026.md` (thay thế `tt-80-2025.md`): Mẫu HSYC chỉ định thầu, báo cáo đánh giá không qua mạng, thẩm định, kiểm tra, giám sát và sửa đổi TT 79; kèm thư mục `wiki/documents/tt-134-2026/mau-ho-so/` chứa **Mẫu 3A** (Thẩm định HSMT/HSYC) và **Mẫu 3C** (Thẩm định KQLCNT) dùng chung qua mạng & không qua mạng.
- **Khái niệm & Nguyên tắc:**
  - `wiki/concepts/`: 38 khái niệm và chủ thể đấu thầu (Chủ đầu tư, Bên mời thầu, Nhà đầu tư, Bảo đảm cạnh tranh, Chỉ định thầu, v.v.).
- **Tình huống thực tế & Chuyên đề sâu:**
  - `wiki/syntheses/`: 15 chuyên đề cẩm nang tổng hợp thực tiễn chuyên sâu.
  - `wiki/qa/`: 1.570 câu hỏi và giải đáp chính thức từ Cổng TTĐT Chính phủ.
  - `wiki/INDEX.md` & `wiki/INDEX-QA.md`: Mục lục tra cứu phân tầng.

## 2. Quy tắc Điều hướng & Tra cứu Tối ưu

### Tra cứu Điều luật & Khái niệm
- Khi cần tìm quy định cụ thể của Luật: Tìm tệp tương ứng trong `wiki/articles/dieu-X-slug.md`.
- Các khoản, điểm được gắn thẻ anchor trực tiếp trong file (`{#khoan-1}`, `{#khoan-1-diem-a}`). Không tìm kiếm file riêng cho từng khoản.
- Khi cần hiểu rõ bản chất hoặc định nghĩa pháp lý: Đọc trang khái niệm tương ứng trong `wiki/concepts/`.

### Tra cứu Biểu mẫu KHLCNT & E-HSMT Qua Mạng (Thông tư 79 + Sửa đổi TT 134)
Khi người dùng hỏi về cách lập tờ trình/quyết định KHLCNT, quy định trong E-CDNT, E-BDL, tiêu chuẩn đánh giá E-HSDT, webform dự thầu, mẫu bảo lãnh dự thầu hay điều kiện hợp đồng điện tử, hãy tra cứu trực tiếp trong `wiki/documents/tt-79-2025/mau-ho-so/`:
- **Kế hoạch tổng thể & KHLCNT:** `mau-01a-01b-ke-hoach-tong-the.md` (Mẫu 01A, 01B) và `mau-02a-02b-ke-hoach-lcnt.md` (Mẫu 02A, 02B — đã cập nhật ngưỡng mua sắm nhỏ 100 triệu đồng).
- **4 Bộ E-HSMT (`mau-3a-xay-lap`, `mau-4a-hang-hoa`, `mau-5a-phi-tu-van`, `mau-6a-tu-van`):** Mỗi bộ được chia thành 4 mô-đun gọn nhẹ có gắn anchor (`{#e-cdnt-18}`, `{#e-bdl-18-2}`, `{#mau-04a}`, `{#e-dkc-5}`):
  - `phan-1a-chi-dan-va-bdl.md`: Chỉ dẫn nhà thầu (E-CDNT) & Bảng dữ liệu đấu thầu (E-BDL).
  - `phan-1b-tieu-chuan-danh-gia.md`: Tiêu chuẩn đánh giá tính hợp lệ, năng lực kinh nghiệm, kỹ thuật, tài chính (Chương III).
  - `phan-1c-bieu-mau-du-thau.md`: Webform mời thầu/dự thầu & Mẫu Bảo lãnh dự thầu / Chứng nhận bảo hiểm bảo lãnh `04A`, `04B` bản mới theo TT 134/2026 (Chương IV).
  - `phan-2-3-...`: Yêu cầu kỹ thuật / TOR (Chương V), Điều kiện chung E-ĐKC, Điều kiện cụ thể E-ĐKCT, Thỏa thuận khung và Biểu mẫu hợp đồng.
- **Chào giá trực tuyến rút gọn & Báo cáo đánh giá E-HSDT:** `mau-12c-chao-gia-truc-tuyen-rg-hang-hoa.md` (Mẫu 12C), `mau-12d-chao-gia-truc-tuyen-rg-phi-tu-van.md` (Mẫu 12D), `mau-14a-bao-cao-danh-gia-qt01.md` (Mẫu 14A Quy trình 01), `mau-14b-bao-cao-danh-gia-qt02.md` (Mẫu 14B Quy trình 02).

### Tra cứu Q&A Thực tiễn (BẮT BUỘC)
- **Tuyệt đối không kỳ vọng điều luật chứa link trực tiếp tới 1.570 Q&A:**
  Để tối ưu ngữ cảnh, các câu hỏi Q&A không được gắn liên kết hai chiều vào thân 100 điều luật.
- **Phương pháp 1 - Grep theo `related_articles` (Nhanh & chuẩn xác nhất):**
  Mỗi file Q&A có frontmatter `related_articles: [X]`. Khi muốn tìm các tình huống liên quan đến Điều X, hãy grep:
  ```bash
  grep -rn "related_articles:.*\<X\>" wiki/qa/
  ```
- **Phương pháp 2 - Tra cứu qua Mục lục:**
  Xem `wiki/INDEX-QA.md#dieu-X` để lấy danh sách các Q&A tiêu biểu của Điều X.
- **Phương pháp 3 - Tra cứu qua Chuyên đề Syntheses:**
  Đọc 15 chuyên đề tại `wiki/syntheses/` để nắm trọn vẹn cả căn cứ pháp lý, rủi ro thường gặp và các tình huống giải đáp nổi bật.

## 3. Quy tắc Hiệu lực & Lưu ý Pháp lý Quan trọng

- **Nghị định 349/2026/NĐ-CP (hiệu lực 09/09/2026):** Nâng hạn mức chỉ định thầu lên:
  - **1 tỷ đồng** cho gói thầu thuộc dự toán mua sắm không hình thành dự án (thay mức 500 triệu đồng cũ).
  - **3 tỷ đồng** cho gói thầu dịch vụ tư vấn thuộc dự án (thay mức 800 triệu đồng cũ).
  - **5 tỷ đồng** cho gói thầu dịch vụ phi tư vấn, hàng hóa, xây lắp, hỗn hợp thuộc dự án (thay mức 2 tỷ đồng cũ).
  - Nâng ngưỡng mua sắm nhỏ chỉ cần hóa đơn, chứng từ (không bắt buộc lập KHLCNT) từ 50 triệu lên **100 triệu đồng** (khoản 4 Điều 80 NĐ 214 sửa đổi; đồng bộ tại Mẫu 02A TT 79).
- **Thông tư 134/2026/TT-BTC (hiệu lực 09/09/2026):** Thay thế toàn diện TT 80/2025/TT-BTC và sửa đổi Mẫu bảo lãnh dự thầu 04A, 04B cùng Mẫu 02A của TT 79/2025/TT-BTC.
- **Nghị định 24/2024/NĐ-CP & Thông tư 80/2025/TT-BTC đã hết hiệu lực.**
- **Cơ quan quản lý:** Bộ Kế hoạch và Đầu tư đã sáp nhập vào Bộ Tài chính. Cơ quan quản lý hoạt động đấu thầu hiện nay là Bộ Tài chính.
