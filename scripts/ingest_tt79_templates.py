#!/usr/bin/env python3
"""
Ingest 5 raw TT-79 template files into wiki/documents/tt-79-2025/mau-ho-so/
- Preserves 100% verbatim statutory template text
- Converts 2-column layout tables (E-CDNT, E-BDL, E-ĐKC, E-ĐKCT) into clean Markdown headings with anchors
- Sanitizes [[n]](#footnote-k) to <sup>[n]</sup> + per-file footnote section (prevents lint.py false wikilinks)
- Strips broken external URLs (thuvienphapluat.vn) and fixes broken KaTeX formulas
- Applies statutory amendments from Clause 3 Article 6 of Circular 134/2026/TT-BTC:
  * Mẫu 02A: "50 triệu đồng" / "50 triệu" -> "100 triệu đồng" in Table 1 Note (1) & Table 2 Note (1)
  * Mẫu 3A, 4A, 5A: Replaces Mẫu 04A & Mẫu 04B with new Bid Guarantee / Guarantee Insurance templates
- Adds legal cross-reference callouts for Decree 349/2026/NĐ-CP
"""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = ROOT / "raw"
OUT_DIR = ROOT / "wiki" / "documents" / "tt-79-2025" / "mau-ho-so"

MAU_04AB_NEW = """### Mẫu số 04A (Scan đính kèm) {#mau-04a}

> [!IMPORTANT]
> **Mẫu số 04A và Mẫu số 04B dưới đây đã được cập nhật theo điểm a, điểm b khoản 3 Điều 6 [[documents/tt-134-2026|Thông tư 134/2026/TT-BTC]] (hiệu lực từ ngày 09/09/2026):** Bổ sung hình thức *Chứng nhận bảo hiểm bảo lãnh* của doanh nghiệp bảo hiểm phi nhân thọ; bổ sung trường hợp vi phạm từ chối thương thảo hợp đồng (nếu có) trong 05 ngày làm việc và bổ sung *thỏa thuận khung* vào cam kết hoàn thiện, ký kết hợp đồng.

**BẢO LÃNH DỰ THẦU/CHỨNG NHẬN BẢO HIỂM BẢO LÃNH (1)**

*(Áp dụng đối với nhà thầu độc lập)*

**Bên thụ hưởng (Bên nhận bảo lãnh):** \\_\\_\\_ *[ghi tên và địa chỉ của Chủ đầu tư quy định tại Mục 1.1 E-BDL]*

**Ngày phát hành:** \\_\\_\\_ *[ghi ngày phát hành bảo lãnh]*

**BẢO LÃNH DỰ THẦU/CHỨNG NHẬN BẢO HIỂM BẢO LÃNH số:** \\_\\_\\_ *[ghi số trích yếu của bảo lãnh dự thầu]*

**Bên bảo lãnh:** \\_\\_\\_ *[ghi tên và địa chỉ nơi phát hành, nếu những thông tin này chưa được thể hiện ở phần tiêu đề trên giấy in]*

Chúng tôi được thông báo rằng Bên được bảo lãnh là \\_\\_\\_ *[ghi tên nhà thầu]* (sau đây gọi là "Nhà thầu") sẽ tham dự thầu để thực hiện gói thầu \\_\\_\\_ *[ghi tên gói thầu]* thuộc dự án/dự toán mua sắm \\_\\_\\_ *[ghi tên dự án/dự toán mua sắm]* theo Thư mời thầu/E-TBMT số \\_\\_\\_ *[ghi số trích yếu của Thư mời thầu/E-TBMT]*.

Chúng tôi cam kết với Bên thụ hưởng rằng chúng tôi bảo lãnh cho Nhà thầu bằng một khoản tiền là \\_\\_\\_ *[ghi rõ giá trị bằng số, bằng chữ và đồng tiền sử dụng]*.

Bảo lãnh dự thầu/chứng nhận bảo hiểm bảo lãnh này có hiệu lực trong \\_\\_\\_ (2) ngày, kể từ ngày \\_\\_\\_ tháng \\_\\_\\_ năm \\_\\_\\_ (3).

Theo yêu cầu của Nhà thầu, chúng tôi, với tư cách là Bên bảo lãnh, cam kết (4) sẽ thanh toán cho Bên thụ hưởng một khoản tiền là \\_\\_\\_ *[ghi rõ giá trị bằng số, bằng chữ và đồng tiền sử dụng]* khi nhận được văn bản thông báo từ Bên thụ hưởng về vi phạm của Nhà thầu trong các trường hợp sau đây:

1. Sau thời điểm đóng thầu và trong thời gian có hiệu lực của E-HSDT, nhà thầu có văn bản rút E-HSDT hoặc từ chối thực hiện một hoặc các công việc đã đề xuất trong E-HSDT theo yêu cầu của E-HSMT;
2. Nhà thầu có hành vi vi phạm quy định tại [[dieu-16-hanh-vi-cam|Điều 16 của Luật Đấu thầu]] hoặc vi phạm pháp luật về đấu thầu dẫn đến phải hủy thầu;
3. Nhà thầu không thực hiện biện pháp bảo đảm thực hiện hợp đồng theo quy định tại [[dieu-68-bao-dam-thuc-hien-hop-dong|Điều 68 của Luật Đấu thầu]];
4. Nhà thầu không tiến hành hoặc từ chối đối chiếu tài liệu trong thời hạn 05 ngày làm việc kể từ ngày nhận được thông báo mời đối chiếu tài liệu hoặc đã đối chiếu tài liệu nhưng từ chối hoặc không ký biên bản đối chiếu tài liệu, trừ trường hợp bất khả kháng;
5. Nhà thầu không tiến hành hoặc từ chối thương thảo hợp đồng (nếu có) trong thời hạn 05 ngày làm việc kể từ ngày nhận được thông báo mời thương thảo hợp đồng hoặc đã thương thảo hợp đồng nhưng từ chối hoặc không ký biên bản thương thảo hợp đồng, trừ trường hợp bất khả kháng;
6. Nhà thầu không tiến hành hoặc từ chối hoàn thiện hợp đồng, thỏa thuận khung trong thời hạn 10 ngày kể từ ngày nhận được thông báo trúng thầu của Chủ đầu tư, trừ trường hợp quy định tại khoản 4 Điều 34 [[documents/nd-214-2025|Nghị định số 214/2025/NĐ-CP]] hoặc trường hợp bất khả kháng;
7. Nhà thầu không tiến hành hoặc từ chối ký kết hợp đồng, thỏa thuận khung trong thời hạn 10 ngày kể từ ngày hoàn thiện hợp đồng, thỏa thuận khung, trừ trường hợp bất khả kháng.

Trường hợp Nhà thầu trúng thầu, Bảo lãnh dự thầu/Chứng nhận bảo hiểm bảo lãnh này sẽ hết hiệu lực ngay sau khi Nhà thầu ký kết hợp đồng và nộp bảo lãnh thực hiện hợp đồng cho Bên thụ hưởng theo thỏa thuận trong hợp đồng đó.

Trường hợp Nhà thầu không trúng thầu, Bảo lãnh dự thầu/Chứng nhận bảo hiểm bảo lãnh này sẽ hết hiệu lực ngay sau khi chúng tôi nhận được bản chụp văn bản thông báo kết quả lựa chọn nhà thầu hoặc 30 ngày kể từ ngày hết thời hạn hiệu lực của E-HSDT, tùy theo thời điểm nào đến trước.

Bất cứ yêu cầu bồi thường nào theo Bảo lãnh dự thầu/Chứng nhận bảo hiểm bảo lãnh này đều phải được gửi đến văn phòng chúng tôi trước hoặc trong ngày cuối cùng có hiệu lực của bảo lãnh này. Chúng tôi cam kết thanh toán vô điều kiện, không hủy ngang cho Chủ đầu tư bất cứ khoản tiền nào trong giới hạn số tiền bảo lãnh nêu trên khi có yêu cầu bồi thường của Chủ đầu tư.

| | **Đại diện hợp pháp của bên bảo lãnh**<br>*[ghi tên, chức danh, ký tên và đóng dấu]* |
| --- | --- |

*Ghi chú:*

- (1) Bỏ cụm từ "Chứng nhận bảo hiểm bảo lãnh" đối với Bảo lãnh dự thầu; bỏ cụm từ "Bảo lãnh dự thầu" đối với Chứng nhận bảo hiểm bảo lãnh. Trường hợp Bảo lãnh dự thầu/Chứng nhận bảo hiểm bảo lãnh vi phạm một trong các quy định như: có giá trị thấp hơn, thời gian hiệu lực ngắn hơn so với yêu cầu quy định tại Mục 18.2 E-BDL, không đúng tên đơn vị thụ hưởng, không phải là bản gốc, không có chữ ký hợp lệ, ký trước khi Chủ đầu tư phát hành E-HSMT hoặc có kèm theo điều kiện gây bất lợi cho Chủ đầu tư thì Bảo lãnh dự thầu/Chứng nhận bảo hiểm bảo lãnh được coi là không hợp lệ.
- (2) Ghi theo quy định về thời gian hiệu lực tại Mục 18.2 E-BDL.
- (3) Ghi ngày có thời điểm đóng thầu theo quy định tại E-TBMT. Thời gian có hiệu lực của Bảo lãnh dự thầu/Chứng nhận bảo hiểm bảo lãnh được tính kể từ ngày có thời điểm đóng thầu đến ngày cuối cùng có hiệu lực của bảo lãnh dự thầu/Chứng nhận bảo hiểm bảo lãnh (thời điểm kết thúc hiệu lực của Bảo lãnh dự thầu/Chứng nhận bảo hiểm bảo lãnh nằm trong ngày cuối cùng có hiệu lực của Bảo lãnh dự thầu/Chứng nhận bảo hiểm bảo lãnh mà không cần thiết phải đến hết 24 giờ của ngày đó).
- (4) Trường hợp Bảo lãnh dự thầu/Chứng nhận bảo hiểm bảo lãnh thiếu một hoặc một số cam kết trong các nội dung cam kết nêu trên thì bị coi là điều kiện gây bất lợi cho Chủ đầu tư theo quy định tại Mục 18.3 E-CDNT và Bảo lãnh dự thầu/Chứng nhận bảo hiểm bảo lãnh được coi là không hợp lệ.

---

### Mẫu số 04B (Scan đính kèm) {#mau-04b}

**BẢO LÃNH DỰ THẦU/CHỨNG NHẬN BẢO HIỂM BẢO LÃNH (1)**

*(Áp dụng đối với nhà thầu liên danh)*

**Bên thụ hưởng (Bên nhận bảo lãnh):** \\_\\_\\_ *[ghi tên và địa chỉ của Chủ đầu tư quy định tại Mục 1.1 E-BDL]*

**Ngày phát hành:** \\_\\_\\_ *[ghi ngày phát hành bảo lãnh]*

**BẢO LÃNH DỰ THẦU/CHỨNG NHẬN BẢO HIỂM BẢO LÃNH số:** \\_\\_\\_ *[ghi số trích yếu của Bảo lãnh dự thầu]*

**Bên bảo lãnh:** \\_\\_\\_ *[ghi tên và địa chỉ nơi phát hành, nếu những thông tin này chưa được thể hiện ở phần tiêu đề trên giấy in]*

Chúng tôi được thông báo rằng Bên được bảo lãnh là \\_\\_\\_ *[ghi tên nhà thầu] (2)* (sau đây gọi là "Nhà thầu") sẽ tham dự thầu để thực hiện gói thầu \\_\\_\\_ *[ghi tên gói thầu]* thuộc dự án/dự toán mua sắm \\_\\_\\_ *[ghi tên dự án/dự toán mua sắm]* theo Thư mời thầu/E-TBMT số \\_\\_\\_ *[ghi số trích yếu của Thư mời thầu/E-TBMT]*.

Chúng tôi cam kết với Bên thụ hưởng rằng chúng tôi bảo lãnh cho Nhà thầu tham dự thầu gói thầu này bằng một khoản tiền là \\_\\_\\_ *[ghi rõ giá trị bằng số, bằng chữ và đồng tiền sử dụng]*.

Bảo lãnh dự thầu/chứng nhận bảo hiểm bảo lãnh này có hiệu lực trong \\_\\_\\_ (3) ngày, kể từ ngày \\_\\_\\_ tháng \\_\\_\\_ năm \\_\\_\\_ (4).

Theo yêu cầu của Nhà thầu, chúng tôi, với tư cách là Bên bảo lãnh, cam kết (5) sẽ thanh toán cho Bên thụ hưởng một khoản tiền là \\_\\_\\_ *[ghi rõ giá trị bằng số, bằng chữ và đồng tiền sử dụng]* khi nhận được văn bản thông báo từ Bên thụ hưởng về vi phạm của Nhà thầu trong các trường hợp sau đây:

1. Sau thời điểm đóng thầu và trong thời gian có hiệu lực của E-HSDT, nhà thầu có văn bản rút E-HSDT hoặc từ chối thực hiện một hoặc các công việc đã đề xuất trong E-HSDT theo yêu cầu của E-HSMT;
2. Nhà thầu có hành vi vi phạm quy định tại [[dieu-16-hanh-vi-cam|Điều 16 của Luật Đấu thầu]] hoặc vi phạm pháp luật về đấu thầu dẫn đến phải hủy thầu;
3. Nhà thầu không thực hiện biện pháp bảo đảm thực hiện hợp đồng theo quy định tại [[dieu-68-bao-dam-thuc-hien-hop-dong|Điều 68 của Luật Đấu thầu]];
4. Nhà thầu không tiến hành hoặc từ chối đối chiếu tài liệu trong thời hạn 05 ngày làm việc kể từ ngày nhận được thông báo mời đối chiếu tài liệu hoặc đã đối chiếu tài liệu nhưng từ chối hoặc không ký biên bản đối chiếu tài liệu, trừ trường hợp bất khả kháng;
5. Nhà thầu không tiến hành hoặc từ chối thương thảo hợp đồng (nếu có) trong thời hạn 05 ngày làm việc kể từ ngày nhận được thông báo mời thương thảo hợp đồng hoặc đã thương thảo hợp đồng nhưng từ chối hoặc không ký biên bản thương thảo hợp đồng, trừ trường hợp bất khả kháng;
6. Nhà thầu không tiến hành hoặc từ chối hoàn thiện hợp đồng, thỏa thuận khung trong thời hạn 10 ngày kể từ ngày nhận được thông báo trúng thầu của Chủ đầu tư, trừ trường hợp quy định tại khoản 4 Điều 34 [[documents/nd-214-2025|Nghị định số 214/2025/NĐ-CP]] hoặc trường hợp bất khả kháng;
7. Nhà thầu không tiến hành hoặc từ chối ký kết hợp đồng, thỏa thuận khung trong thời hạn 10 ngày kể từ ngày hoàn thiện hợp đồng, thỏa thuận khung, trừ trường hợp bất khả kháng;
8. Nếu bất kỳ thành viên nào trong liên danh \\_\\_\\_ *[ghi đầy đủ tên của nhà thầu liên danh]* vi phạm quy định của pháp luật dẫn đến không được hoàn trả bảo đảm dự thầu theo quy định tại Mục 18.5 E-CDNT thì bảo đảm dự thầu của tất cả thành viên trong liên danh sẽ không được hoàn trả.

Trường hợp Nhà thầu trúng thầu, Bảo lãnh dự thầu/Chứng nhận bảo hiểm bảo lãnh này sẽ hết hiệu lực ngay sau khi Nhà thầu ký kết hợp đồng và nộp bảo lãnh thực hiện hợp đồng cho Bên thụ hưởng theo thỏa thuận trong hợp đồng đó.

Trường hợp Nhà thầu không trúng thầu, Bảo lãnh dự thầu/Chứng nhận bảo hiểm bảo lãnh này sẽ hết hiệu lực ngay sau khi chúng tôi nhận được bản chụp văn bản thông báo kết quả lựa chọn nhà thầu hoặc 30 ngày kể từ khi hết thời hạn hiệu lực của E-HSDT, tùy theo thời điểm nào đến trước.

Bất cứ yêu cầu bồi thường nào theo Bảo lãnh dự thầu/Chứng nhận bảo hiểm bảo lãnh này đều phải được gửi đến văn phòng chúng tôi trước hoặc trong ngày cuối cùng có hiệu lực của bảo lãnh. Chúng tôi cam kết thanh toán vô điều kiện, không hủy ngang cho Chủ đầu tư bất cứ khoản tiền nào trong giới hạn số tiền bảo lãnh nêu trên khi có yêu cầu bồi thường của Chủ đầu tư.

| | **Đại diện hợp pháp của bên bảo lãnh**<br>*[ghi tên, chức danh, ký tên và đóng dấu]* |
| --- | --- |

*Ghi chú:*

- (1) Bỏ cụm từ "Chứng nhận bảo hiểm bảo lãnh" đối với Bảo lãnh dự thầu; bỏ cụm từ "Bảo lãnh dự thầu" đối với Chứng nhận bảo hiểm bảo lãnh. Trường hợp Bảo lãnh dự thầu/Chứng nhận bảo hiểm bảo lãnh vi phạm một trong các quy định như: có giá trị thấp hơn, thời gian hiệu lực ngắn hơn so với yêu cầu quy định tại Mục 18.2 **E-BDL**, không đúng tên đơn vị thụ hưởng, không phải là bản gốc, không có chữ ký hợp lệ, ký trước khi Chủ đầu tư phát hành E-HSMT hoặc có kèm theo điều kiện gây bất lợi cho Chủ đầu tư thì Bảo lãnh dự thầu/Chứng nhận bảo hiểm bảo lãnh được coi là không hợp lệ.
- (2) Tên nhà thầu có thể là một trong các trường hợp sau đây:
  + Tên của cả nhà thầu liên danh, ví dụ nhà thầu liên danh A + B tham dự thầu thì tên nhà thầu ghi là "Nhà thầu liên danh A + B";
  + Tên của thành viên chịu trách nhiệm thực hiện bảo đảm dự thầu cho cả liên danh hoặc cho thành viên khác trong liên danh, ví dụ nhà thầu liên danh A + B + C tham dự thầu, trường hợp trong thỏa thuận liên danh phân công cho nhà thầu A thực hiện bảo đảm dự thầu cho cả liên danh thì tên nhà thầu ghi là "nhà thầu A (thay mặt cho nhà thầu liên danh A + B + C)", trường hợp trong thỏa thuận liên danh phân công nhà thầu B thực hiện bảo đảm dự thầu cho nhà thầu B và C thì tên nhà thầu ghi là "Nhà thầu B (thay mặt cho nhà thầu B + C)";
  + Tên của thành viên liên danh thực hiện riêng rẽ bảo đảm dự thầu;
  + Trường hợp trong thỏa thuận liên danh không phân công cụ thể trách nhiệm thực hiện bảo đảm dự thầu của các thành viên trong liên danh nhưng tổng giá trị bảo đảm dự thầu của các thành viên liên danh đã thực hiện, đính kèm trong E-HSDT đáp ứng yêu cầu của E-HSMT thì vẫn được đánh giá là đáp ứng về giá trị bảo đảm dự thầu.
- (3) Ghi theo quy định về thời gian hiệu lực tại Mục 18.2 **E-BDL**.
- (4) Ghi ngày có thời điểm đóng thầu theo quy định tại E-TBMT. Thời gian có hiệu lực của Bảo lãnh dự thầu/Chứng nhận bảo hiểm bảo lãnh được tính kể từ ngày có thời điểm đóng thầu đến ngày cuối cùng có hiệu lực của Bảo lãnh dự thầu/Chứng nhận bảo hiểm bảo lãnh (thời điểm kết thúc hiệu lực của Bảo lãnh dự thầu/Chứng nhận bảo hiểm bảo lãnh nằm trong ngày cuối cùng có hiệu lực của Bảo lãnh dự thầu/Chứng nhận bảo hiểm bảo lãnh mà không cần thiết phải đến hết 24 giờ của ngày đó).
- (5) Trường hợp Bảo lãnh dự thầu/Chứng nhận bảo hiểm bảo lãnh thiếu một hoặc một số cam kết trong các nội dung cam kết nêu trên thì bị coi là điều kiện gây bất lợi cho Chủ đầu tư theo quy định tại Mục 18.3 **E-CDNT** và Bảo lãnh dự thầu/Chứng nhận bảo hiểm bảo lãnh được coi là không hợp lệ.
"""

ND349_CALLOUT_EHSMT = """> [!NOTE]
> **Đối chiếu quy định mới tại [[documents/nd-349-2026|Nghị định 349/2026/NĐ-CP]] (hiệu lực từ 09/09/2026) khi áp dụng E-CDNT & E-BDL:**
> - **Quản lý nhà thầu phụ (Điều 17 NĐ 349 sửa khoản 2 Điều 141 NĐ 214):** Trường hợp khi dự thầu chưa xác định được tên nhà thầu phụ thì nhà thầu có thể không nêu tên nhưng phải nêu rõ phần công việc và giá trị dự kiến dành cho nhà thầu phụ; khi thương thảo/hoàn thiện hợp đồng được đề xuất thay đổi tên, tăng/giảm phần việc thầu phụ trong phạm vi tỷ lệ tối đa. Hợp đồng mua vật tư, thiết bị, thuê thiết bị thi công, nhân sự từ nhà cung cấp/cá nhân **không tính là nhà thầu phụ**.
> - **Xử lý tình huống trong đánh giá E-HSDT (Điều 16 NĐ 349 bổ sung khoản 33a, 33b Điều 140 NĐ 214):** Cho phép chủ đầu tư yêu cầu **khôi phục hiệu lực E-HSDT và bảo đảm dự thầu** khi quá trình đánh giá kéo dài làm hết hiệu lực; đối với gói thầu chỉ có 01 nhà thầu dự thầu mà hạng mục vật tư, thiết bị thông dụng chiếm ≤ 1% giá gói thầu chưa đáp ứng kỹ thuật thì chủ đầu tư được xem xét cho bổ sung, thay thế không vượt đơn giá đã chào.
> - **Giải quyết kiến nghị (Điều 15 NĐ 349 sửa Điều 138 NĐ 214):** Cập nhật quy trình đăng tải công khai và thời hạn giải quyết kiến nghị của Chủ đầu tư (07 ngày làm việc), Người có thẩm quyền và Hội đồng giải quyết kiến nghị."""


def extract_footnotes(lines, fn_start_line_1based):
    """Parse numbered footnotes at the end of a raw file into {int_num: text}."""
    fn_block = "\n".join(lines[fn_start_line_1based - 1 :])
    # Split on lines starting with "N. "
    entries = re.split(r"(?m)^(\d+)\.\s+", fn_block)
    footnotes = {}
    for i in range(1, len(entries), 2):
        num = int(entries[i])
        body = entries[i + 1]
        body = re.sub(r"\s*\[↑\]\(#footnote-ref-\d+\)\s*", "", body).strip()
        body = re.sub(r"\n\s+", " ", body)
        if body:
            footnotes[num] = clean_inline(body)
    return footnotes


def clean_inline(text):
    """Clean external broken links, broken KaTeX, excessive underscores, stray non-breaking spaces."""
    # Strip external hyperlinks [Label](https://...)
    text = re.sub(r"\[([^\]]+)\]\(https?://[^\)]+\)", r"\1", text)
    # Fix broken KaTeX formula in E-BDL 5.1(c)
    text = re.sub(
        r"\$\$Tỷ lệ sở hữu vốn\s*=\s*\\sum\\?_\{i=1\}\^\{n\}Xi\s*x\s*Yi\$\$",
        r"$$\\text{Tỷ lệ sở hữu vốn} = \\sum_{i=1}^{n} X_i \\times Y_i$$",
        text,
    )
    # Cap ultra-long escaped underscore runs (10+) to 6 escaped underscores
    text = re.sub(r"(?:\\_){10,}", lambda m: r"\_\_\_\_\_\_", text)
    return text


def apply_footnotes_to_slice(content, footnotes_map):
    """Replace [[n]](#footnote-k) with <sup>[n]</sup> and append referenced footnotes."""
    used = []

    def repl(m):
        num = int(m.group(1))
        if num in footnotes_map and num not in used:
            used.append(num)
        if num in footnotes_map:
            return f"<sup>[{num}]</sup>"
        return ""

    content = re.sub(r"\[\[(\d+)\]\]\(#footnote-\d+\)", repl, content)
    if used:
        fn_lines = ["", "---", "", "## Chú thích hướng dẫn áp dụng", ""]
        for n in sorted(used):
            fn_lines.append(f"- **[{n}]** {footnotes_map[n]}")
        content = content.rstrip() + "\n" + "\n".join(fn_lines) + "\n"
    return content


def format_cell_body(body):
    """Break a giant single-line Pandoc table cell into clean multi-line paragraphs."""
    body = body.replace("<br>", "\n\n")
    # Pandoc uses two spaces "  " inside table cells to represent paragraph breaks
    body = re.sub(r" {2,}", "\n\n", body)
    # Also ensure numbered subclauses glued after punctuation like ";1.2." get split
    body = re.sub(r";\s*(\d+\.\d+\.\s+)", r";\n\n\1", body)
    # Clean stray bullet artifacts like "* 1. a)" -> "- a)"
    body = re.sub(r"(?m)^\*\s+\d+\.\s+([a-zđ]\))", r"- \1", body)
    return body.strip()


def slugify_anchor(prefix, raw_label):
    cleaned = re.sub(r"[*_`]", "", raw_label)
    cleaned = re.sub(r"<sup>.*?</sup>", "", cleaned)
    cleaned = re.sub(r"\[\[\d+\]\]\(#footnote-\d+\)", "", cleaned)
    nums = re.findall(r"\d+(?:\.\d+)*(?:\s*\([a-zđ0-9]+\))?", cleaned.lower())
    if nums:
        s = nums[0].replace(".", "-").replace("(", "").replace(")", "").replace(" ", "-")
        s = re.sub(r"-+", "-", s).strip("-")
        return f"{prefix}-{s}"
    s = re.sub(r"[^\w\s-]", "", cleaned.lower())
    s = re.sub(r"[\s_]+", "-", s).strip("-")[:32]
    return f"{prefix}-{s}" if s else prefix


def convert_layout_tables_in_section(lines, prefix="e-cdnt", fix_seq_1_bug=False):
    """
    Convert 2-col (or 3-col with empty trailing col) layout tables in E-CDNT, E-BDL, E-ĐKC, E-ĐKCT
    into clean Markdown headings + paragraphs. Non-table lines pass through cleanly.
    """
    out = []
    seq_num = 0
    current_prefix = prefix
    seen_anchors = set()

    for line in lines:
        stripped = line.strip()
        if stripped.startswith("|"):
            # Skip separator rows
            if re.match(r"^\|\s*---", stripped):
                continue
            cols = [c.strip() for c in stripped.strip("|").split("|")]
            # Trim trailing empty columns (e.g., 3-column layout tables with empty 3rd col)
            while len(cols) > 2 and cols[-1] == "":
                cols.pop()
            if len(cols) == 1 and cols[0] == "":
                continue
            if len(cols) <= 2:
                c0 = cols[0] if len(cols) >= 1 else ""
                c1 = cols[1] if len(cols) == 2 else ""
                if not c0 and not c1:
                    continue
                c0_plain = re.sub(r"[*_]", "", c0).strip()
                c1_plain = re.sub(r"[*_]", "", c1).strip()

                # Detect embedded Chương II heading inside table (in 4A and 6A)
                if re.match(r"^Chương\s+II\b", c0_plain, flags=re.I):
                    out.append("")
                    out.append("## Chương II. Bảng dữ liệu đấu thầu (E-BDL) {#chuong-2-e-bdl}")
                    out.append("")
                    current_prefix = "e-bdl"
                    continue

                # Group header row (e.g., A. Tổng quát in col0 with empty col1, or in col1 with empty col0)
                if (c0 and not c1) or (not c0 and c1):
                    grp = c0_plain or c1_plain
                    if fix_seq_1_bug and grp.startswith("1. Các quy định chung"):
                        grp = "A. Các quy định chung"
                    out.append("")
                    out.append(f"### {grp}")
                    out.append("")
                    continue

                # Clause row (both c0 and c1 non-empty)
                if fix_seq_1_bug and re.match(r"^1\.\s+", c0_plain):
                    seq_num += 1
                    title_rest = re.sub(r"^1\.\s+", "", c0_plain)
                    heading_label = f"E-ĐKC {seq_num}. {title_rest}"
                    anchor = f"{current_prefix}-{seq_num}"
                else:
                    # Clean bold markers from heading label
                    label_clean = re.sub(r"\*\*([^*]+)\*\*", r"\1", c0).strip()
                    label_clean = re.sub(r"  +", " / ", label_clean)
                    if current_prefix == "e-cdnt":
                        heading_label = f"E-CDNT {label_clean}"
                        anchor = slugify_anchor("e-cdnt", label_clean)
                    elif current_prefix == "e-bdl":
                        heading_label = f"E-BDL — {label_clean}"
                        anchor = slugify_anchor("e-bdl", label_clean)
                    elif current_prefix.startswith("e-dkc") and not current_prefix.startswith("e-dkct"):
                        prefix_disp = "E-ĐKC (TTK)" if "ttk" in current_prefix else "E-ĐKC"
                        heading_label = f"{prefix_disp} {label_clean}"
                        anchor = slugify_anchor(current_prefix, label_clean)
                    else:
                        prefix_disp = "E-ĐKCT (TTK)" if "ttk" in current_prefix else "E-ĐKCT"
                        heading_label = f"{prefix_disp} — {label_clean}"
                        anchor = slugify_anchor(current_prefix, label_clean)

                base_anchor = anchor
                dup = 2
                while anchor in seen_anchors:
                    anchor = f"{base_anchor}-{dup}"
                    dup += 1
                seen_anchors.add(anchor)

                out.append("")
                out.append(f"#### {heading_label} {{#{anchor}}}")
                out.append("")
                out.append(format_cell_body(c1))
                out.append("")
                continue

        # Non-layout-table line: detect chapter transitions
        plain_line = re.sub(r"^[#\s*_]+|[#*_]+$", "", stripped)
        if re.match(r"^Chương\s+I\.\s*CHỈ DẪN", plain_line, flags=re.I):
            current_prefix = "e-cdnt"
            out.append("## Chương I. Chỉ dẫn nhà thầu (E-CDNT) {#chuong-1-e-cdnt}")
            continue
        if re.match(r"^Chương\s+II\.\s*BẢNG DỮ LIỆU", plain_line, flags=re.I):
            current_prefix = "e-bdl"
            out.append("## Chương II. Bảng dữ liệu đấu thầu (E-BDL) {#chuong-2-e-bdl}")
            continue
        if re.match(r"^Chương\s+VI\.\s*ĐIỀU KIỆN CHUNG CỦA THỎA THUẬN KHUNG", plain_line, flags=re.I):
            current_prefix = "e-dkc-ttk"
            out.append("## Chương VI (Phần 3B). Điều kiện chung của thỏa thuận khung {#chuong-6-ttk}")
            continue
        if re.match(r"^Chương\s+VII\.\s*ĐIỀU KIỆN CỤ THỂ CỦA THỎA THUẬN KHUNG", plain_line, flags=re.I):
            current_prefix = "e-dkct-ttk"
            out.append("## Chương VII (Phần 3B). Điều kiện cụ thể của thỏa thuận khung {#chuong-7-ttk}")
            continue
        if re.match(r"^Chương\s+VI\.\s*ĐIỀU KIỆN CHUNG CỦA HỢP ĐỒNG", plain_line, flags=re.I):
            current_prefix = "e-dkc"
            out.append("## Chương VI. Điều kiện chung của hợp đồng (E-ĐKC) {#chuong-6-e-dkc}")
            continue
        if re.match(r"^Chương\s+VII\.\s*ĐIỀU KIỆN CỤ THỂ CỦA HỢP ĐỒNG", plain_line, flags=re.I):
            current_prefix = "e-dkct"
            out.append("## Chương VII. Điều kiện cụ thể của hợp đồng (E-ĐKCT) {#chuong-7-e-dkct}")
            continue

        out.append(line)

    return "\n".join(out)


def replace_mau_04ab_in_chuong4(text):
    """Replace old Mẫu 04A & Mẫu 04B in Chương IV (3A, 4A, 5A) with TT 134/2026 version."""
    # Update summary table rows in Chương IV
    text = re.sub(
        r"Mẫu số 04A\.\s*Bảo lãnh dự thầu",
        "Mẫu số 04A. Bảo lãnh dự thầu/Chứng nhận bảo hiểm bảo lãnh",
        text,
    )
    text = re.sub(
        r"Mẫu số 04B\.\s*Bảo lãnh dự thầu",
        "Mẫu số 04B. Bảo lãnh dự thầu/Chứng nhận bảo hiểm bảo lãnh",
        text,
    )
    # Replace the body block from "**Mẫu số 04A (Scan đính kèm)**" up to "**Mẫu số 05"
    pattern = re.compile(
        r"\*\*Mẫu số 04A \(Scan đính kèm\)\*\*.*?(?=\*\*Mẫu số 05)",
        flags=re.S,
    )
    new_text, count = pattern.subn(MAU_04AB_NEW.strip() + "\n\n", text, count=1)
    if count != 1:
        raise RuntimeError(f"Expected 1 replacement of Mẫu 04A/04B, got {count}")
    return new_text


def write_wiki_page(rel_path, frontmatter_dict, body):
    full_path = OUT_DIR / rel_path
    full_path.parent.mkdir(parents=True, exist_ok=True)
    fm_lines = ["---"]
    for k, v in frontmatter_dict.items():
        if isinstance(v, list):
            items = ", ".join(f'"{x}"' if ("/" in str(x) or ":" in str(x) or " " in str(x) or "[" in str(x)) else str(x) for x in v)
            fm_lines.append(f"{k}: [{items}]")
        elif isinstance(v, (int, bool)):
            fm_lines.append(f"{k}: {v}")
        else:
            val_s = str(v).replace('"', '\\"')
            fm_lines.append(f'{k}: "{val_s}"')
    fm_lines.append("---")
    content = "\n".join(fm_lines) + "\n\n" + body.strip() + "\n"
    full_path.write_text(content, encoding="utf-8")
    kb = len(content.encode("utf-8")) / 1024
    print(f"  ✓ Wrote {rel_path} ({kb:.1f} KB)")


def ingest_01_02():
    raw_lines = (RAW_DIR / "tt79-mau-01a-02c.md").read_text(encoding="utf-8").splitlines()
    fn_map = extract_footnotes(raw_lines, 501)

    # --- File 1: Mẫu 01A & 01B (lines 9..183, 1-based) ---
    slice_01 = "\n".join(raw_lines[8:183])
    slice_01 = clean_inline(slice_01)
    # Fix OCR numbering 1, 1, 1, 1 -> 1, 2, 3, 4 in Mục III of Mẫu 01A
    slice_01 = slice_01.replace(
        "1. Đánh giá năng lực, nguồn lực và kinh nghiệm thực hiện của chủ đầu tư",
        "2. Đánh giá năng lực, nguồn lực và kinh nghiệm thực hiện của chủ đầu tư",
    )
    slice_01 = slice_01.replace("1. Phân tích, tham vấn thị trường", "3. Phân tích, tham vấn thị trường")
    slice_01 = slice_01.replace("1. Xác định, quản lý rủi ro trong đấu thầu", "4. Xác định, quản lý rủi ro trong đấu thầu")
    slice_01 = slice_01.replace("| ***ơ***  ***Nơi nhận:***", "| ***Nơi nhận:***")
    slice_01 = slice_01.replace(
        "***Mẫu số 01A. Mẫu Tờ trình kế hoạch tổng thể lựa chọn nhà thầu***",
        "## Mẫu số 01A. Mẫu Tờ trình kế hoạch tổng thể lựa chọn nhà thầu {#mau-01a}",
    )
    slice_01 = slice_01.replace(
        "***Mẫu số 01B. Mẫu Quyết định phê duyệt kế hoạch tổng thể lựa chọn nhà thầu***",
        "---\n\n## Mẫu số 01B. Mẫu Quyết định phê duyệt kế hoạch tổng thể lựa chọn nhà thầu {#mau-01b}",
    )
    slice_01 = apply_footnotes_to_slice(slice_01, fn_map)

    body_01 = f"""# Mẫu số 01A & 01B — Kế hoạch tổng thể lựa chọn nhà thầu

**Thuộc:** [[documents/tt-79-2025|Thông tư 79/2025/TT-BTC]] (Khoản 1 Điều 4)  
**Điều luật liên quan:** [[dieu-36-ke-hoach-tong-the|Điều 36 Luật Đấu thầu 2023]] | **Khái niệm:** [[ke-hoach-lua-chon-nha-thau|Kế hoạch lựa chọn nhà thầu]]  
**Xem thêm:** [[documents/tt-79-2025/mau-ho-so/mau-02a-02b-ke-hoach-lcnt|Mẫu số 02A & 02B — Kế hoạch lựa chọn nhà thầu]]

---

{slice_01}"""

    write_wiki_page(
        "mau-01a-01b-ke-hoach-tong-the.md",
        {
            "type": "document-template",
            "document_id": "tt-79-2025",
            "template_codes": ["01A", "01B"],
            "title": "Mẫu số 01A & 01B: Lập, phê duyệt kế hoạch tổng thể lựa chọn nhà thầu",
            "effective_date": "2025-10-01",
            "status": "active",
            "related_law_articles": [36, 37],
            "tags": ["thông-tư-79", "biểu-mẫu", "kế-hoạch-tổng-thể", "mau-01a", "mau-01b"],
        },
        body_01,
    )

    # --- File 2: Mẫu 02A & 02B (lines 184..500, 1-based) ---
    slice_02 = "\n".join(raw_lines[183:500])
    slice_02 = clean_inline(slice_02)
    # Fix Mục I.2 OCR item "1. *Phần kinh phí không dùng để mua sắm;*" -> "*c) Phần kinh phí không dùng để mua sắm;*"
    slice_02 = slice_02.replace(
        "1. *Phần kinh phí không dùng để mua sắm;*",
        "*c) Phần kinh phí không dùng để mua sắm;*",
    )
    # Apply TT 134/2026 Clause 3c Article 6: replace 50 triệu (đồng) -> 100 triệu đồng in Mẫu 02A Table 1 & Table 2 notes
    slice_02 = slice_02.replace("có giá không quá 50 triệu đã thực hiện", "có giá không quá 100 triệu đồng đã thực hiện")
    slice_02 = slice_02.replace("có giá không quá 50 triệu đồng", "có giá không quá 100 triệu đồng")
    slice_02 = slice_02.replace("có giá không quá 50 triệu mà dự kiến", "có giá không quá 100 triệu đồng mà dự kiến")

    slice_02 = slice_02.replace(
        "***Mẫu số 02A. Mẫu tờ trình kế hoạch lựa chọn nhà thầu***",
        "## Mẫu số 02A. Mẫu Tờ trình kế hoạch lựa chọn nhà thầu {#mau-02a}",
    )
    slice_02 = slice_02.replace(
        "***Mẫu số 02B. Mẫu Quyết định phê duyệt kế hoạch lựa chọn nhà thầu***",
        "---\n\n## Mẫu số 02B. Mẫu Quyết định phê duyệt kế hoạch lựa chọn nhà thầu {#mau-02b}",
    )
    slice_02 = apply_footnotes_to_slice(slice_02, fn_map)

    body_02 = f"""# Mẫu số 02A & 02B — Kế hoạch lựa chọn nhà thầu

**Thuộc:** [[documents/tt-79-2025|Thông tư 79/2025/TT-BTC]] (Khoản 2 Điều 4) — *Đã sửa đổi, bổ sung bởi [[documents/tt-134-2026|Thông tư 134/2026/TT-BTC]]*  
**Điều luật liên quan:** [[dieu-37-nguyen-tac-lap-ke-hoach|Điều 37]], [[dieu-38-lap-ke-hoach|Điều 38]], [[dieu-39-noi-dung-ke-hoach|Điều 39]], [[dieu-40-phe-duyet-du-an|Điều 40]], [[dieu-41-phe-duyet-du-toan|Điều 41]] | **Chuyên đề:** [[thuc-tien-ke-hoach-lua-chon-nha-thau|Thực tiễn KHLCNT]]  
**Xem thêm:** [[documents/tt-79-2025/mau-ho-so/mau-01a-01b-ke-hoach-tong-the|Mẫu số 01A & 01B — Kế hoạch tổng thể lựa chọn nhà thầu]]

> [!IMPORTANT]
> **Cập nhật sửa đổi từ ngày 09/09/2026 theo [[documents/tt-134-2026|Thông tư 134/2026/TT-BTC]] & [[documents/nd-349-2026|Nghị định 349/2026/NĐ-CP]]:**
> - **Nâng ngưỡng mua sắm nhỏ không bắt buộc lập KHLCNT lên 100 triệu đồng:** Theo điểm c khoản 3 Điều 6 TT 134/2026 (đồng bộ với khoản 4 Điều 6 NĐ 349/2026 sửa khoản 4 Điều 80 NĐ 214), cụm từ *"50 triệu đồng"* tại Ghi chú (1) Bảng số 1 Mục III và Ghi chú (1) Bảng số 2 Mục IV của Mẫu số 02A đã được thay thế thành **"100 triệu đồng"** trực tiếp trong văn bản dưới đây.
> - **Hạn mức chỉ định thầu mới khi lập Bảng số 3:** Mua sắm thường xuyên không hình thành dự án ≤ **01 tỷ đồng**; gói thầu dịch vụ tư vấn thuộc dự án ≤ **03 tỷ đồng**; gói thầu phi tư vấn, hàng hóa, xây lắp, hỗn hợp thuộc dự án ≤ **05 tỷ đồng** (khoản 5 Điều 4 NĐ 349/2026).
> - **Các trường hợp mới không phải lập, phê duyệt KHLCNT:** Mua vé máy bay đoàn công tác trong nước và quốc tế (điểm c khoản 5 Điều 85 NĐ 214 sửa bởi Điều 8 NĐ 349); mua sắm CSDL pháp luật quốc tế (khoản 8a Điều 85); đặt hàng theo điểm a, b, c, d, e khoản 2 Điều 106 NĐ 214 (khoản 7 Điều 109 bổ sung bởi Điều 11 NĐ 349).

---

{slice_02}"""

    write_wiki_page(
        "mau-02a-02b-ke-hoach-lcnt.md",
        {
            "type": "document-template",
            "document_id": "tt-79-2025",
            "template_codes": ["02A", "02B"],
            "title": "Mẫu số 02A & 02B: Lập, phê duyệt kế hoạch lựa chọn nhà thầu",
            "effective_date": "2025-10-01",
            "last_amended": "2026-09-09",
            "amended_by": ["[[documents/tt-134-2026|Thông tư 134/2026/TT-BTC]]"],
            "status": "amended",
            "related_law_articles": [37, 38, 39, 40, 41, 42],
            "tags": ["thông-tư-79", "biểu-mẫu", "kế-hoạch-lựa-chọn-nhà-thầu", "mau-02a", "mau-02b", "amended-tt134"],
        },
        body_02,
    )


def ingest_ehsmt_bundle(cfg):
    """
    Generic deterministic splitter & formatter for an E-HSMT bundle (3A, 4A, 5A, 6A).
    """
    raw_lines = (RAW_DIR / cfg["raw_file"]).read_text(encoding="utf-8").splitlines()
    fn_map = extract_footnotes(raw_lines, cfg["fn_start"])

    slug = cfg["slug"]
    code = cfg["code"]
    domain_label = cfg["domain_label"]
    subfiles = cfg["subfiles"]
    has_04ab = cfg["has_04ab"]

    # Build Hub Page
    hub_links_md = "\n".join(
        f"- [[documents/tt-79-2025/mau-ho-so/{slug}/{sf['name']}|{sf['title']}]] — {sf['desc']}"
        for sf in subfiles
    )
    amend_callout = ""
    if has_04ab:
        amend_callout = """
> [!IMPORTANT]
> **Đã hợp nhất sửa đổi theo [[documents/tt-134-2026|Thông tư 134/2026/TT-BTC]] (hiệu lực từ 09/09/2026):**
> Mẫu số 04A và Mẫu số 04B (Bảo lãnh dự thầu / Chứng nhận bảo hiểm bảo lãnh cho nhà thầu độc lập và liên danh) tại **Chương IV** đã được cập nhật toàn văn theo điểm a, điểm b khoản 3 Điều 6 Thông tư 134/2026/TT-BTC.
"""

    intro_raw = clean_inline("\n".join(raw_lines[cfg["intro_range"][0] - 1 : cfg["intro_range"][1]]))
    intro_raw = apply_footnotes_to_slice(intro_raw, fn_map)

    hub_body = f"""# Mẫu số {code} — {cfg['full_title']}

**Thuộc:** [[documents/tt-79-2025|Thông tư 79/2025/TT-BTC]] ({cfg['dieu4_ref']})  
**Áp dụng cho:** {cfg['applies_to']}  
**Điều luật & Khái niệm:** {cfg['related_links']}
{amend_callout}
---

## Cấu trúc Bộ Mẫu số {code} (Chia theo Phần nghiệp vụ)

{hub_links_md}

---

## Mô tả tóm tắt & Quy định áp dụng gốc

{intro_raw}"""

    hub_fm = {
        "type": "document-template-hub",
        "document_id": "tt-79-2025",
        "template_code": code,
        "title": f"Mẫu số {code}: {cfg['full_title']}",
        "effective_date": "2025-10-01",
        "status": "amended" if has_04ab else "active",
        "related_law_articles": cfg["related_articles"],
        "tags": cfg["tags"],
    }
    if has_04ab:
        hub_fm["last_amended"] = "2026-09-09"
        hub_fm["amended_by"] = ["[[documents/tt-134-2026|Thông tư 134/2026/TT-BTC]]"]

    write_wiki_page(f"{slug}.md", hub_fm, hub_body)

    # Generate each subfile
    for idx, sf in enumerate(subfiles):
        s_line, e_line = sf["range"]
        chunk_lines = raw_lines[s_line - 1 : e_line]

        if sf["mode"] == "layout_table":
            chunk_text = convert_layout_tables_in_section(
                chunk_lines,
                prefix=sf.get("prefix", "e-cdnt"),
                fix_seq_1_bug=sf.get("fix_seq_1_bug", False),
            )
        elif sf["mode"] == "mixed_contract":
            # Contains Chương V (prose/tables), Chương VI & VII (layout tables), Chương VIII / Phần 4 (forms)
            c6_start_rel = sf["layout_subrange"][0] - s_line
            c7_end_rel = sf["layout_subrange"][1] - s_line + 1
            before = "\n".join(chunk_lines[:c6_start_rel])
            middle = convert_layout_tables_in_section(
                chunk_lines[c6_start_rel:c7_end_rel],
                prefix="e-dkc",
                fix_seq_1_bug=sf.get("fix_seq_1_bug", False),
            )
            after = "\n".join(chunk_lines[c7_end_rel:])
            chunk_text = before + "\n\n" + middle + "\n\n" + after
        else:
            chunk_text = "\n".join(chunk_lines)

        if sf.get("replace_04ab"):
            chunk_text = replace_mau_04ab_in_chuong4(chunk_text)

        chunk_text = clean_inline(chunk_text)
        chunk_text = apply_footnotes_to_slice(chunk_text, fn_map)

        # Sibling navigation bar
        nav_parts = [f"[[documents/tt-79-2025/mau-ho-so/{slug}|⬅ Hub Mẫu {code} ({domain_label})]]"]
        if idx > 0:
            prev_sf = subfiles[idx - 1]
            nav_parts.append(f"[[documents/tt-79-2025/mau-ho-so/{slug}/{prev_sf['name']}|◀ {prev_sf['short']}]]")
        if idx + 1 < len(subfiles):
            next_sf = subfiles[idx + 1]
            nav_parts.append(f"[[documents/tt-79-2025/mau-ho-so/{slug}/{next_sf['name']}|{next_sf['short']} ▶]]")
        nav_bar = " | ".join(nav_parts)

        top_callout = f"\n{ND349_CALLOUT_EHSMT}\n" if sf.get("add_nd349_callout") else ""

        sf_body = f"""# Mẫu {code} ({domain_label}) — {sf['title']}

{nav_bar}  
**Thuộc:** [[documents/tt-79-2025|Thông tư 79/2025/TT-BTC]]
{top_callout}
---

{chunk_text}"""

        sf_fm = {
            "type": "document-template-section",
            "document_id": "tt-79-2025",
            "template_code": code,
            "title": f"Mẫu {code} ({domain_label}) - {sf['title']}",
            "effective_date": "2025-10-01",
            "status": "amended" if sf.get("replace_04ab") else "active",
            "tags": cfg["tags"] + [sf["tag"]],
        }
        if sf.get("replace_04ab"):
            sf_fm["last_amended"] = "2026-09-09"
            sf_fm["amended_by"] = ["[[documents/tt-134-2026|Thông tư 134/2026/TT-BTC]]"]

        write_wiki_page(f"{slug}/{sf['name']}.md", sf_fm, sf_body)


def ingest_single_template(cfg):
    """Ingest a compact standalone template file (12C, 12D, 14A, 14B) with anchors, TOC, and clean footnotes."""
    raw_lines = (RAW_DIR / cfg["raw_file"]).read_text(encoding="utf-8").splitlines()
    fn_start = cfg["fn_start"]
    fn_map = extract_footnotes(raw_lines, fn_start) if fn_start else {}
    body_lines = raw_lines[: fn_start - 1] if fn_start else raw_lines

    out_lines = []
    toc_entries = []
    seen_anchors = set()

    for ln in body_lines:
        s = ln.strip()
        # Normalize stray H1/H2 lines in 14A
        if s == "# BÁO CÁO ĐÁNH GIÁ E-HSDT":
            out_lines.append("**BÁO CÁO ĐÁNH GIÁ E-HSDT**")
            continue
        if s.startswith("## *[Trường hợp không có nội dung này") or s == "## Báo cáo đánh giá này được lập bởi:":
            out_lines.append(s.lstrip("#").strip())
            continue

        # Convert major Roman sections (I., II., III.) to H2 with anchor
        m_sec = re.match(r"^(?:##\s*|\*\*)(I{1,3})\.\s+(.+?)(?:\*\*)?$", s)
        if m_sec:
            roman = m_sec.group(1).lower()
            title = m_sec.group(2).replace("**", "").strip()
            anchor = f"muc-{roman}"
            if anchor not in seen_anchors:
                seen_anchors.add(anchor)
                out_lines.append(f"## {m_sec.group(1)}. {title} {{#{anchor}}}")
                toc_entries.append((f"{m_sec.group(1)}. {title}", anchor))
                continue

        # Convert sub-template headings (**Mẫu số 01...**, **Mẫu số 02A...**) to H2 with anchor
        m_sub = re.match(r"^\*\*Mẫu số\s+(\d+[A-Z]?)(?:\s*\([^)]+\))?\*\*$", s)
        if m_sub:
            mnum = m_sub.group(1).lower()
            anchor = f"mau-{mnum}"
            if anchor not in seen_anchors:
                seen_anchors.add(anchor)
                label = s.replace("**", "").strip()
                out_lines.append(f"---\n\n## {label} {{#{anchor}}}")
                toc_entries.append((label, anchor))
                continue

        out_lines.append(ln)

    body_text = "\n".join(out_lines)
    body_text = clean_inline(body_text)
    body_text = apply_footnotes_to_slice(body_text, fn_map)

    toc_md = ""
    if toc_entries:
        toc_lines = ["## Mục lục biểu mẫu & phần chính", ""]
        for lbl, anc in toc_entries:
            toc_lines.append(f"- [{lbl}](#{anc})")
        toc_md = "\n".join(toc_lines) + "\n\n---\n\n"

    callout = f"\n{cfg['callout']}\n" if cfg.get("callout") else ""

    full_body = f"""# Mẫu số {cfg['code']} — {cfg['full_title']}

**Thuộc:** [[documents/tt-79-2025|Thông tư 79/2025/TT-BTC]] ({cfg['dieu4_ref']})  
**Áp dụng cho:** {cfg['applies_to']}  
**Điều luật & Khái niệm:** {cfg['related_links']}
{callout}
---

{toc_md}{body_text}"""

    write_wiki_page(
        cfg["out_file"],
        {
            "type": "document-template",
            "document_id": "tt-79-2025",
            "template_code": cfg["code"],
            "title": f"Mẫu số {cfg['code']}: {cfg['full_title']}",
            "effective_date": "2025-10-01",
            "status": "active",
            "related_law_articles": cfg["related_articles"],
            "tags": cfg["tags"],
        },
        full_body,
    )


def main():
    print("🚀 Ingesting TT-79 templates from raw/ into wiki/documents/tt-79-2025/mau-ho-so/ ...")
    ingest_01_02()

    bundles = [
        {
            "raw_file": "tt79-mau-3a.md",
            "slug": "mau-3a-xay-lap",
            "code": "3A",
            "domain_label": "Xây lắp 1GĐ1T",
            "full_title": "Hồ sơ mời thầu xây lắp qua mạng một giai đoạn một túi hồ sơ",
            "dieu4_ref": "Điểm a Khoản 3 Điều 4",
            "applies_to": "Gói thầu xây lắp tổ chức đấu thầu rộng rãi, đấu thầu hạn chế, chào hàng cạnh tranh qua mạng theo phương thức 01 giai đoạn 01 túi hồ sơ",
            "related_links": "[[dieu-44-noi-dung-ho-so|Điều 44]], [[dieu-50-dau-thau-qua-mang|Điều 50]], [[dieu-58-phuong-phap-phi-tu-van|Điều 58]], [[dieu-65-ho-so-hop-dong|Điều 65]] | [[xay-lap|Xây lắp]], [[ho-so-moi-thau|Hồ sơ mời thầu]]",
            "related_articles": [14, 30, 44, 50, 58, 61, 65, 68],
            "tags": ["thông-tư-79", "biểu-mẫu", "e-hsmt", "mau-3a", "xây-lắp"],
            "has_04ab": True,
            "fn_start": 2452,
            "intro_range": (51, 106),
            "subfiles": [
                {
                    "name": "phan-1a-chi-dan-va-bdl",
                    "short": "Phần 1A: E-CDNT & E-BDL",
                    "title": "Chương I (E-CDNT) & Chương II (E-BDL)",
                    "desc": "Chỉ dẫn nhà thầu (Mục 1–38) và Bảng dữ liệu đấu thầu",
                    "range": (107, 180),
                    "mode": "layout_table",
                    "prefix": "e-cdnt",
                    "add_nd349_callout": True,
                    "tag": "e-cdnt-bdl",
                },
                {
                    "name": "phan-1b-tieu-chuan-danh-gia",
                    "short": "Phần 1B: Tiêu chuẩn đánh giá",
                    "title": "Chương III: Tiêu chuẩn đánh giá E-HSDT",
                    "desc": "Đánh giá tính hợp lệ, năng lực kinh nghiệm, kỹ thuật (đạt/không đạt hoặc chấm điểm) và tài chính",
                    "range": (181, 548),
                    "mode": "raw",
                    "tag": "tieu-chuan-danh-gia",
                },
                {
                    "name": "phan-1c-bieu-mau-du-thau",
                    "short": "Phần 1C: Biểu mẫu dự thầu",
                    "title": "Chương IV: Biểu mẫu mời thầu và dự thầu",
                    "desc": "Mẫu số 01A–12C (Đơn dự thầu, Liên danh, Bảo lãnh dự thầu Mẫu 04A/04B mới theo TT 134, Hợp đồng tương tự, Nhân sự, Thiết bị, Giá dự thầu)",
                    "range": (549, 1883),
                    "mode": "raw",
                    "replace_04ab": True,
                    "tag": "bieu-mau-du-thau",
                },
                {
                    "name": "phan-2-3-ky-thuat-va-hop-dong",
                    "short": "Phần 2 & 3: Kỹ thuật & Hợp đồng",
                    "title": "Chương V (Yêu cầu kỹ thuật) & Chương VI–VIII (Điều kiện và Biểu mẫu hợp đồng)",
                    "desc": "Yêu cầu kỹ thuật xây lắp, Điều kiện chung (E-ĐKC Mục 1–60), Điều kiện cụ thể (E-ĐKCT) và Mẫu hợp đồng 13–17",
                    "range": (1884, 2451),
                    "mode": "mixed_contract",
                    "layout_subrange": (1939, 2074),
                    "fix_seq_1_bug": True,
                    "tag": "hop-dong",
                },
            ],
        },
        {
            "raw_file": "tt79-mau-4a.md",
            "slug": "mau-4a-hang-hoa",
            "code": "4A",
            "domain_label": "Hàng hóa 1GĐ1T",
            "full_title": "Hồ sơ mời thầu mua sắm hàng hóa qua mạng một giai đoạn một túi hồ sơ",
            "dieu4_ref": "Điểm a Khoản 4 Điều 4",
            "applies_to": "Gói thầu mua sắm hàng hóa (bao gồm cả mua sắm tập trung / thỏa thuận khung) tổ chức ĐTRR, ĐTHC, CHCT qua mạng theo phương thức 01 giai đoạn 01 túi hồ sơ",
            "related_links": "[[dieu-44-noi-dung-ho-so|Điều 44]], [[dieu-50-dau-thau-qua-mang|Điều 50]], [[dieu-53-mua-sam-tap-trung|Điều 53]], [[dieu-54-thoa-thuan-khung|Điều 54]], [[dieu-58-phuong-phap-phi-tu-van|Điều 58]] | [[hang-hoa|Hàng hóa]], [[ho-so-moi-thau|Hồ sơ mời thầu]]",
            "related_articles": [10, 14, 30, 44, 50, 53, 54, 58, 61, 65, 68],
            "tags": ["thông-tư-79", "biểu-mẫu", "e-hsmt", "mau-4a", "hàng-hóa", "thỏa-thuận-khung"],
            "has_04ab": True,
            "fn_start": 3235,
            "intro_range": (61, 124),
            "subfiles": [
                {
                    "name": "phan-1a-chi-dan-va-bdl",
                    "short": "Phần 1A: E-CDNT & E-BDL",
                    "title": "Chương I (E-CDNT) & Chương II (E-BDL)",
                    "desc": "Chỉ dẫn nhà thầu (Mục 1–38, gồm ưu đãi hàng hóa sản xuất trong nước ≥30%) và Bảng dữ liệu đấu thầu",
                    "range": (125, 199),
                    "mode": "layout_table",
                    "prefix": "e-cdnt",
                    "add_nd349_callout": True,
                    "tag": "e-cdnt-bdl",
                },
                {
                    "name": "phan-1b-tieu-chuan-danh-gia",
                    "short": "Phần 1B: Tiêu chuẩn đánh giá",
                    "title": "Chương III: Tiêu chuẩn đánh giá E-HSDT",
                    "desc": "Tính hợp lệ, năng lực kinh nghiệm (nhà sản xuất vs thương mại), kỹ thuật và tài chính (giá thấp nhất / giá đánh giá)",
                    "range": (200, 768),
                    "mode": "raw",
                    "tag": "tieu-chuan-danh-gia",
                },
                {
                    "name": "phan-1c-bieu-mau-du-thau",
                    "short": "Phần 1C: Biểu mẫu dự thầu",
                    "title": "Chương IV: Biểu mẫu mời thầu và dự thầu",
                    "desc": "Mẫu số 01A–15C (Phạm vi cung cấp, Đơn dự thầu, Bảo lãnh dự thầu Mẫu 04A/04B mới theo TT 134, Kê khai ưu đãi hàng trong nước)",
                    "range": (769, 2288),
                    "mode": "raw",
                    "replace_04ab": True,
                    "tag": "bieu-mau-du-thau",
                },
                {
                    "name": "phan-2-3-4-ky-thuat-va-hop-dong",
                    "short": "Phần 2, 3 & 4: Kỹ thuật, Hợp đồng & TTK",
                    "title": "Chương V (Kỹ thuật), Phần 3A (Hợp đồng), Phần 3B (Thỏa thuận khung), Phần 4 & Phụ lục ví dụ",
                    "desc": "Yêu cầu kỹ thuật hàng hóa, E-ĐKC & E-ĐKCT Hợp đồng, E-ĐKC & E-ĐKCT Thỏa thuận khung, Biểu mẫu 16–20 và Ví dụ tính giá đánh giá",
                    "range": (2289, 3234),
                    "mode": "mixed_contract",
                    "layout_subrange": (2381, 2518),
                    "fix_seq_1_bug": False,
                    "tag": "hop-dong",
                },
            ],
        },
        {
            "raw_file": "tt79-mau-5a-ptv.md",
            "slug": "mau-5a-phi-tu-van",
            "code": "5A",
            "domain_label": "Phi tư vấn 1GĐ1T",
            "full_title": "Hồ sơ mời thầu dịch vụ phi tư vấn qua mạng một giai đoạn một túi hồ sơ",
            "dieu4_ref": "Điểm a Khoản 5 Điều 4",
            "applies_to": "Gói thầu dịch vụ phi tư vấn (bao gồm cả mua sắm tập trung / thỏa thuận khung) tổ chức ĐTRR, ĐTHC, CHCT qua mạng theo phương thức 01 giai đoạn 01 túi hồ sơ",
            "related_links": "[[dieu-44-noi-dung-ho-so|Điều 44]], [[dieu-50-dau-thau-qua-mang|Điều 50]], [[dieu-54-thoa-thuan-khung|Điều 54]], [[dieu-58-phuong-phap-phi-tu-van|Điều 58]] | [[dich-vu-phi-tu-van|Dịch vụ phi tư vấn]], [[ho-so-moi-thau|Hồ sơ mời thầu]]",
            "related_articles": [14, 30, 44, 50, 54, 58, 61, 65, 68],
            "tags": ["thông-tư-79", "biểu-mẫu", "e-hsmt", "mau-5a", "dịch-vụ-phi-tư-vấn"],
            "has_04ab": True,
            "fn_start": 2364,
            "intro_range": (65, 130),
            "subfiles": [
                {
                    "name": "phan-1a-chi-dan-va-bdl",
                    "short": "Phần 1A: E-CDNT & E-BDL",
                    "title": "Chương I (E-CDNT) & Chương II (E-BDL)",
                    "desc": "Chỉ dẫn nhà thầu (Mục 1–38) và Bảng dữ liệu đấu thầu gói dịch vụ phi tư vấn",
                    "range": (131, 201),
                    "mode": "layout_table",
                    "prefix": "e-cdnt",
                    "add_nd349_callout": True,
                    "tag": "e-cdnt-bdl",
                },
                {
                    "name": "phan-1b-tieu-chuan-danh-gia",
                    "short": "Phần 1B: Tiêu chuẩn đánh giá",
                    "title": "Chương III: Tiêu chuẩn đánh giá E-HSDT",
                    "desc": "Đánh giá tính hợp lệ, năng lực kinh nghiệm, kỹ thuật và tài chính dịch vụ phi tư vấn",
                    "range": (202, 554),
                    "mode": "raw",
                    "tag": "tieu-chuan-danh-gia",
                },
                {
                    "name": "phan-1c-bieu-mau-du-thau",
                    "short": "Phần 1C: Biểu mẫu dự thầu",
                    "title": "Chương IV: Biểu mẫu mời thầu và dự thầu",
                    "desc": "Mẫu số 01A–12 (Phạm vi cung cấp, Đơn dự thầu, Bảo lãnh dự thầu Mẫu 04A/04B mới theo TT 134, Hợp đồng tương tự, Bảng giá)",
                    "range": (555, 1460),
                    "mode": "raw",
                    "replace_04ab": True,
                    "tag": "bieu-mau-du-thau",
                },
                {
                    "name": "phan-2-3-4-ky-thuat-va-hop-dong",
                    "short": "Phần 2, 3 & 4: Kỹ thuật, Hợp đồng & TTK",
                    "title": "Chương V (Kỹ thuật), Phần 3 (Hợp đồng), Phần 3B (Thỏa thuận khung), Phần 4 & Phụ lục ví dụ",
                    "desc": "Yêu cầu kỹ thuật, E-ĐKC & E-ĐKCT Hợp đồng, Thỏa thuận khung, Biểu mẫu 13–17 và Ví dụ giảm trừ thanh toán theo chất lượng đầu ra",
                    "range": (1461, 2363),
                    "mode": "mixed_contract",
                    "layout_subrange": (1499, 1623),
                    "fix_seq_1_bug": False,
                    "tag": "hop-dong",
                },
            ],
        },
        {
            "raw_file": "tt79-mau-6a-tv.md",
            "slug": "mau-6a-tu-van",
            "code": "6A",
            "domain_label": "Tư vấn 1GĐ2T",
            "full_title": "Hồ sơ mời thầu dịch vụ tư vấn qua mạng một giai đoạn hai túi hồ sơ",
            "dieu4_ref": "Điểm a Khoản 6 Điều 4",
            "applies_to": "Gói thầu cung cấp dịch vụ tư vấn tổ chức đấu thầu rộng rãi, đấu thầu hạn chế qua mạng theo phương thức 01 giai đoạn 02 túi hồ sơ (E-HSĐXKT & E-HSĐXTC)",
            "related_links": "[[dieu-31-mot-giai-doan-hai-tui|Điều 31]], [[dieu-44-noi-dung-ho-so|Điều 44]], [[dieu-50-dau-thau-qua-mang|Điều 50]], [[dieu-59-phuong-phap-tu-van|Điều 59]], [[dieu-60-xet-duyet-tu-van|Điều 60]] | [[dich-vu-tu-van|Dịch vụ tư vấn]]",
            "related_articles": [31, 44, 50, 59, 60, 65],
            "tags": ["thông-tư-79", "biểu-mẫu", "e-hsmt", "mau-6a", "dịch-vụ-tư-vấn"],
            "has_04ab": False,
            "fn_start": 1550,
            "intro_range": (55, 106),
            "subfiles": [
                {
                    "name": "phan-1a-chi-dan-va-bdl",
                    "short": "Phần 1A: E-CDNT & E-BDL",
                    "title": "Chương I (E-CDNT) & Chương II (E-BDL)",
                    "desc": "Chỉ dẫn nhà thầu tư vấn (Mục 1–34, không áp dụng bảo đảm dự thầu, quy trình mở 2 túi hồ sơ & thương thảo) và Bảng dữ liệu đấu thầu",
                    "range": (107, 170),
                    "mode": "layout_table",
                    "prefix": "e-cdnt",
                    "add_nd349_callout": True,
                    "tag": "e-cdnt-bdl",
                },
                {
                    "name": "phan-1b-tieu-chuan-danh-gia",
                    "short": "Phần 1B: Tiêu chuẩn đánh giá",
                    "title": "Chương III: Tiêu chuẩn đánh giá E-HSDT",
                    "desc": "Tính hợp lệ, tiêu chuẩn chấm điểm kỹ thuật (kinh nghiệm tư vấn, giải pháp & phương pháp luận, nhân sự chủ chốt) và đánh giá tài chính",
                    "range": (171, 324),
                    "mode": "raw",
                    "tag": "tieu-chuan-danh-gia",
                },
                {
                    "name": "phan-1c-bieu-mau-du-thau",
                    "short": "Phần 1C: Biểu mẫu dự thầu",
                    "title": "Chương IV: Biểu mẫu mời thầu và dự thầu (E-HSĐXKT & E-HSĐXTC)",
                    "desc": "Mẫu số 01–15 (Đơn dự thầu kỹ thuật & tài chính, Hợp đồng tương tự, Lý lịch chuyên gia, Phân tích thù lao chuyên gia & chi phí khác)",
                    "range": (325, 899),
                    "mode": "raw",
                    "replace_04ab": False,
                    "tag": "bieu-mau-du-thau",
                },
                {
                    "name": "phan-2-3-tor-va-hop-dong",
                    "short": "Phần 2 & 3: TOR & Hợp đồng",
                    "title": "Chương V (Điều khoản tham chiếu - TOR), Chương VI–VIII (Hợp đồng) & Phụ lục ví dụ",
                    "desc": "Điều khoản tham chiếu (TOR), E-ĐKC (Mục 1–23), E-ĐKCT, Biểu mẫu hợp đồng tư vấn 16–18 và Ví dụ xây dựng tiêu chuẩn chấm điểm",
                    "range": (900, 1549),
                    "mode": "mixed_contract",
                    "layout_subrange": (936, 991),
                    "fix_seq_1_bug": False,
                    "tag": "hop-dong",
                },
            ],
        },
    ]

    for b in bundles:
        ingest_ehsmt_bundle(b)

    single_templates = [
        {
            "raw_file": "tt79-mau-12c-cgttrg-mshh.md",
            "out_file": "mau-12c-chao-gia-truc-tuyen-rg-hang-hoa.md",
            "code": "12C",
            "full_title": "Mẫu mời chào giá trực tuyến gói thầu mua sắm hàng hóa theo quy trình rút gọn",
            "dieu4_ref": "Điểm c Khoản 12 Điều 4",
            "applies_to": "Gói thầu mua sắm hàng hóa áp dụng hình thức chào giá trực tuyến theo quy trình rút gọn trên Hệ thống mạng đấu thầu quốc gia",
            "related_links": "[[dieu-50-dau-thau-qua-mang|Điều 50]], [[documents/nd-214-2025/chuong-07#dieu-99|Điều 99–100 NĐ 214/2025]] | [[chao-gia-truc-tuyen|Chào giá trực tuyến]], [[hang-hoa|Hàng hóa]]",
            "related_articles": [24, 50, 64, 65],
            "tags": ["thông-tư-79", "biểu-mẫu", "chào-giá-trực-tuyến", "rút-gọn", "hàng-hóa", "mau-12c"],
            "fn_start": 646,
            "callout": "> [!NOTE]\n> **Đối chiếu quy định liên quan:** Điều kiện và hạn mức áp dụng chào giá trực tuyến quy trình rút gọn thực hiện theo [[documents/nd-214-2025/chuong-07#dieu-99|Điều 99 Nghị định 214/2025/NĐ-CP]] và [[documents/nd-349-2026#dieu-9|Điều 9 Nghị định 349/2026/NĐ-CP]].",
        },
        {
            "raw_file": "tt79-mau-12d-cgttrg-ptv.md",
            "out_file": "mau-12d-chao-gia-truc-tuyen-rg-phi-tu-van.md",
            "code": "12D",
            "full_title": "Mẫu mời chào giá trực tuyến gói thầu dịch vụ phi tư vấn theo quy trình rút gọn",
            "dieu4_ref": "Điểm d Khoản 12 Điều 4",
            "applies_to": "Gói thầu dịch vụ phi tư vấn áp dụng hình thức chào giá trực tuyến theo quy trình rút gọn trên Hệ thống mạng đấu thầu quốc gia",
            "related_links": "[[dieu-50-dau-thau-qua-mang|Điều 50]], [[documents/nd-214-2025/chuong-07#dieu-99|Điều 99–100 NĐ 214/2025]] | [[chao-gia-truc-tuyen|Chào giá trực tuyến]], [[dich-vu-phi-tu-van|Dịch vụ phi tư vấn]]",
            "related_articles": [24, 50, 64, 65],
            "tags": ["thông-tư-79", "biểu-mẫu", "chào-giá-trực-tuyến", "rút-gọn", "dịch-vụ-phi-tư-vấn", "mau-12d"],
            "fn_start": 639,
            "callout": "> [!NOTE]\n> **Đối chiếu quy định liên quan:** Điều kiện áp dụng chào giá trực tuyến quy trình rút gọn thực hiện theo [[documents/nd-214-2025/chuong-07#dieu-99|Điều 99 Nghị định 214/2025/NĐ-CP]] và [[documents/nd-349-2026#dieu-9|Điều 9 Nghị định 349/2026/NĐ-CP]].",
        },
        {
            "raw_file": "tt-79-mau-14a.md",
            "out_file": "mau-14a-bao-cao-danh-gia-qt01.md",
            "code": "14A",
            "full_title": "Mẫu Báo cáo đánh giá E-HSDT theo quy trình 01 (01 giai đoạn 01 túi hồ sơ)",
            "dieu4_ref": "Điểm a Khoản 14 Điều 4 & Điểm a Khoản 1 Điều 30",
            "applies_to": "Gói thầu dịch vụ phi tư vấn, mua sắm hàng hóa, xây lắp, EPC, EP, EC, PC, máy đặt/máy mượn, chào giá trực tuyến quy trình thông thường (1GĐ1T) đánh giá theo Quy trình 01",
            "related_links": "[[dieu-19-to-chuyen-gia|Điều 19]], [[dieu-58-phuong-phap-phi-tu-van|Điều 58]], [[dieu-61-xet-duyet-trung-thau-phi-tu-van|Điều 61]], [[documents/tt-79-2025/chuong-03#dieu-30|Điều 30 TT 79]] | [[danh-gia-ho-so|Đánh giá hồ sơ]], [[to-chuyen-gia|Tổ chuyên gia]]",
            "related_articles": [19, 30, 50, 58, 61, 80],
            "tags": ["thông-tư-79", "biểu-mẫu", "báo-cáo-đánh-giá", "quy-trình-01", "mau-14a"],
            "fn_start": 703,
            "callout": "> [!NOTE]\n> **Đối chiếu Quy trình 01 vs Quy trình 02:** Quy trình 01 (Mẫu 14A) đánh giá tuần tự Tính hợp lệ → Năng lực kinh nghiệm → Kỹ thuật → Tài chính cho tất cả nhà thầu (áp dụng cho mọi gói 1GĐ1T). Xem thêm [[documents/tt-79-2025/mau-ho-so/mau-14b-bao-cao-danh-gia-qt02|Mẫu số 14B (Quy trình 02)]] và mẫu báo cáo đánh giá không qua mạng tại [[documents/tt-134-2026#dieu-2|Thông tư 134/2026/TT-BTC]].",
        },
        {
            "raw_file": "tt-79-mau-14b.md",
            "out_file": "mau-14b-bao-cao-danh-gia-qt02.md",
            "code": "14B",
            "full_title": "Mẫu Báo cáo đánh giá E-HSDT theo quy trình 02 (01 giai đoạn 01 túi hồ sơ)",
            "dieu4_ref": "Điểm b Khoản 14 Điều 4 & Điểm b Khoản 1 Điều 30",
            "applies_to": "Gói thầu dịch vụ phi tư vấn, mua sắm hàng hóa, máy đặt/máy mượn (1GĐ1T) dùng phương pháp giá thấp nhất, các nhà thầu/E-HSDT không có ưu đãi và không có từ 02 nhà thầu cùng xếp thứ nhất",
            "related_links": "[[dieu-19-to-chuyen-gia|Điều 19]], [[dieu-58-phuong-phap-phi-tu-van|Điều 58]], [[dieu-61-xet-duyet-trung-thau-phi-tu-van|Điều 61]], [[documents/tt-79-2025/chuong-03#dieu-30|Điều 30 TT 79]] | [[danh-gia-ho-so|Đánh giá hồ sơ]], [[to-chuyen-gia|Tổ chuyên gia]]",
            "related_articles": [19, 30, 50, 58, 61, 80],
            "tags": ["thông-tư-79", "biểu-mẫu", "báo-cáo-đánh-giá", "quy-trình-02", "mau-14b"],
            "fn_start": 404,
            "callout": "> [!NOTE]\n> **Điều kiện áp dụng Quy trình 02 ([[documents/tt-79-2025/chuong-03#dieu-30|Điều 30 TT 79]]):** Hệ thống tự động xếp hạng theo giá dự thầu sau giảm giá thấp nhất, tổ chuyên gia đánh giá nhà thầu xếp thứ nhất (Hợp lệ → Năng lực KN → Kỹ thuật); nếu có từ 02 nhà thầu cùng xếp thứ nhất hoặc có ưu đãi thì phải chuyển sang [[documents/tt-79-2025/mau-ho-so/mau-14a-bao-cao-danh-gia-qt01|Mẫu số 14A (Quy trình 01)]].",
        },
    ]

    for st in single_templates:
        ingest_single_template(st)

    print("\n✅ Completed generating 26 TT-79 template wiki files.")


if __name__ == "__main__":
    main()
