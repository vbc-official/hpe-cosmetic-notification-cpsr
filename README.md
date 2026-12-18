# Lập hồ sơ Công bố sản phẩm mỹ phẩm và kiểm tra bảng thành phần

> **Nhóm chuyên môn:** Y tế, Dược, Mỹ phẩm, TPCN & Giáo dục | **Kho độc lập:** `vbc-official/hpe-cosmetic-notification-cpsr` | **Giấy phép:** MIT

Hướng dẫn chuẩn bị hồ sơ công bố sản phẩm mỹ phẩm nhập khẩu hoặc sản xuất trong nước, rà soát công thức theo Hiệp định Mỹ phẩm ASEAN, kiểm tra CFS, LOA và hoàn thiện Báo cáo đánh giá an toàn mỹ phẩm (CPSR).

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Lập hồ sơ Công bố sản phẩm mỹ phẩm và kiểm tra bảng thành phần** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 5 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Doanh nghiệp chuẩn bị nhập khẩu hoặc đưa ra thị trường Việt Nam một dòng mỹ phẩm mới và cần xin Số tiếp nhận Phiếu công bố sản phẩm mỹ phẩm.
- Đội ngũ R&D hoặc Pháp chế cần kiểm tra bảng thành phần (INCI) xem có chứa chất cấm, chất hạn chế nồng độ hay sai lệch công dụng mỹ phẩm.
- Cần rà soát tính hợp lệ của Giấy chứng nhận lưu hành tự do (CFS) và Thư ủy quyền (LOA) từ nhà sản xuất nước ngoài trước khi nộp cổng Một cửa Quốc gia.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `hpe-cosmetic-notification-cpsr` để thực hiện: Lập hồ sơ Công bố sản phẩm mỹ phẩm và kiểm tra bảng thành phần."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Lập hồ sơ Công bố sản phẩm mỹ phẩm và kiểm tra bảng thành phần."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Lập hồ sơ Công bố sản phẩm mỹ phẩm và kiểm tra bảng thành phần."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Thông tư 06/2011/TT-BYT của Bộ Y tế quy định về quản lý mỹ phẩm và các văn bản sửa đổi, bổ sung về điều kiện công bố sản phẩm.
- Hiệp định Mỹ phẩm ASEAN (ACD) cùng các Phụ lục (Annex II - chất cấm, Annex III - chất hạn chế, Annex IV/VI/VII - chất màu, chất bảo quản, chống nắng).
- Nghị định 117/2020/NĐ-CP (sửa đổi bởi Nghị định 124/2021/NĐ-CP) về xử phạt vi phạm hành chính trong lĩnh vực y tế và mỹ phẩm.

## Quy chuẩn Kỹ thuật Trình bày Văn bản & Hợp đồng Chuẩn Nhà nước (Nghị định 30/2020/NĐ-CP)

Khi soạn thảo hoặc xuất bản in văn bản hành chính, hợp đồng, hồ sơ thủ tục hành chính, bắt buộc tuân thủ **Phụ lục I Nghị định 30/2020/NĐ-CP**:

| Thành phần kỹ thuật | Quy chuẩn bắt buộc |
| :--- | :--- |
| **Khổ giấy** | Khổ **A4 (210 mm x 297 mm)**, mặc định trình bày theo chiều dài (portrait); chỉ xoay ngang (landscape) khi có bảng, biểu rộng không làm phụ lục riêng. |
| **Định lề trang** | Lề trên: **20-25 mm** - Lề dưới: **20-25 mm** - Lề trái: **30-35 mm** - Lề phải: **15-20 mm**. |
| **Phông chữ & Bảng mã** | Phông **Times New Roman**, bảng mã **Unicode (TCVN 6909:2001)**, chữ **màu đen**. |
| **Cỡ chữ nội dung chính** | Cỡ **13 hoặc 14** (kiểu chữ đứng); lùi đầu dòng đoạn 1 cm hoặc 1,27 cm; khoảng cách đoạn tối thiểu 6 pt; giãn dòng đơn đến 1,5 lines. |
| **Đánh số trang** | Đánh bằng **chữ số Ả Rập** (cỡ 13-14, kiểu chữ đứng), **canh giữa lề trên** và **ẩn số trang 1**. |
| **Thể thức đầu trang** | Quốc hiệu (12-13 pt in hoa đậm) & Tiêu ngữ (13-14 pt đậm, gạch chân liền); Tên cơ quan (12-13 pt in hoa đậm, gạch dưới dài 1/3-1/2); Số/ký hiệu (13 pt đứng); Địa danh, ngày tháng năm (13-14 pt nghiêng, ngày < 10 và tháng 1, 2 thêm số 0). |

Mẫu HTML/CSS in A4 chuẩn đã được đính kèm sẵn tại `templates/mau-van-ban-a4-nd30.html`.


## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Bảng công thức thành phần (Formula / INCI)** | Danh sách đầy đủ 100% thành phần theo tên danh pháp quốc tế INCI kèm tỷ lệ phần trăm (%) khối lượng từng chất. |
| **Giấy tờ pháp lý nhà sản xuất (CFS & LOA)** | Bản chính hoặc bản sao chứng thực CFS (còn hạn, hợp pháp hóa lãnh sự nếu nhập khẩu) và Thư ủy quyền (LOA) đúng mẫu. |
| **Thông tin sản phẩm & nhãn gốc** | Tên nhãn hàng, tên sản phẩm, dạng bào chế, mục đích sử dụng dự kiến, quy cách đóng gói và hình ảnh nhãn gốc/nhãn phụ. |
| **Hồ sơ an toàn sản phẩm (PIF / CPSR)** | Phiếu kiểm nghiệm lý hóa - vi sinh (COA), dữ liệu độ ổn định và Báo cáo đánh giá an toàn mỹ phẩm (CPSR) nếu sản xuất gia công. |
| **Giấy chứng nhận ĐKKD & Đủ điều kiện SX** | Giấy phép kinh doanh có ngành nghề mỹ phẩm (nhập khẩu) hoặc Giấy chứng nhận đủ điều kiện sản xuất mỹ phẩm (nội địa). |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Bảng công thức thành phần (Formula / INCI)": "<Danh sách đầy đủ 100% thành phần theo tên danh p>",
  "Giấy tờ pháp lý nhà sản xuất (CFS & LOA)": "<Bản chính hoặc bản sao chứng thực CFS (còn hạn, >",
  "Thông tin sản phẩm & nhãn gốc": "<Tên nhãn hàng, tên sản phẩm, dạng bào chế, mục đ>",
  "Hồ sơ an toàn sản phẩm (PIF / CPSR)": "<Phiếu kiểm nghiệm lý hóa - vi sinh (COA), dữ liệ>",
  "Giấy chứng nhận ĐKKD & Đủ điều kiện SX": "<Giấy phép kinh doanh có ngành nghề mỹ phẩm (nhập>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Sàng lọc công thức theo Phụ lục Hiệp định Mỹ phẩm ASEAN
  - Đối chiếu toàn bộ mã INCI trong công thức với Annex II (chất cấm), Annex III (giới hạn nồng độ và cảnh báo bắt buộc) và Annex IV/VI/VII.
  - Kiểm tra tổng tỷ lệ phần trăm các thành phần phải cộng đúng 100%, không dùng khoảng dao động mơ hồ và chuẩn hóa tên thực vật theo chi - loài.

### Bước 2: Kiểm tra tính hợp lệ của CFS, LOA và PIF
  - Xác minh CFS được cấp bởi cơ quan có thẩm quyền nước xuất xứ, thể hiện sản phẩm được phép lưu hành tự do và đã hợp pháp hóa lãnh sự (trừ nước được miễn).
  - Kiểm tra LOA có đầy đủ chữ ký, con dấu, phạm vi ủy quyền đứng tên công bố tại Việt Nam và đồng bộ thông tin với Giấy ĐKKD của đơn vị nhập khẩu.

### Bước 3: Chuẩn hóa tên sản phẩm, dạng bào chế và tính năng công dụng
  - Loại bỏ các từ ngữ gây hiểu nhầm sản phẩm là thuốc chữa bệnh (như điều trị, trị mụn, kháng viêm, tái tạo tế bào, giảm đau) khỏi tên và mục đích sử dụng.
  - Đảm bảo tính năng công bố phù hợp với hướng dẫn phân loại công dụng mỹ phẩm của ASEAN (làm sạch, dưỡng ẩm, chống nắng, làm thơm, bảo vệ da/tóc).

### Bước 4: Kê khai Phiếu công bố và nộp hồ sơ trực tuyến
  - Điền đầy đủ 12 mục trên Phiếu công bố sản phẩm mỹ phẩm qua Cổng thông tin một cửa quốc gia (Cục Quản lý Dược - Bộ Y tế) hoặc Sở Y tế (hàng nội địa).
  - Đính kèm bản scan CFS, LOA, bảng thành phần, nộp lệ phí thẩm định theo quy định và theo dõi trạng thái phản hồi hồ sơ.

### Bước 5: Xử lý công văn sửa đổi bổ sung và lưu trữ hồ sơ PIF
  - Nếu có yêu cầu sửa đổi, bổ sung, rà soát đúng nội dung thiếu sót (thường do sai tên INCI, thiếu cảnh báo Annex III hoặc lỗi LOA) và nộp lại đúng hạn.
  - Khi có Số tiếp nhận Phiếu công bố, tổng hợp đầy đủ bộ Hồ sơ thông tin sản phẩm (PIF - 4 phần) lưu tại trụ sở để sẵn sàng hậu kiểm.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Tổng tỷ lệ % thành phần trong bảng công thức = 100.00% (cho phép làm tròn hợp lý nhưng không được thiếu hoặc vượt 100%).
- Thời hạn hiệu lực của Số tiếp nhận Phiếu công bố mỹ phẩm = 05 năm kể từ ngày cấp; phải công bố lại trước khi hết hạn hoặc khi thay đổi công thức/nhà sản xuất.
- Quy tắc 6 tiêu chí ranh giới Mỹ phẩm vs Thuốc: Vị trí tiếp xúc (bề mặt ngoài cơ thể, răng, niêm mạc miệng) + Thành phần cho phép + Công dụng không điều trị bệnh lý.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Sử dụng tên thương mại hoặc tên chung thay cho danh pháp quốc tế INCI chuẩn dẫn đến bị từ chối hồ sơ công bố.
- [!] Thiếu câu cảnh báo bắt buộc trên nhãn phụ đối với các chất nằm trong Annex III (ví dụ AHA nồng độ cao, Salicylic acid, Fluor, Hydrogen peroxide).
- [!] Không lưu giữ Hồ sơ thông tin sản phẩm (PIF) tại địa chỉ công ty đứng tên công bố, dẫn đến bị xử phạt nặng hoặc thu hồi số công bố khi thanh tra hậu kiểm.

### Checklist đầu ra bắt buộc
- [ ] Bảng rà soát công thức INCI đối chiếu Annex II-VII Hiệp định Mỹ phẩm ASEAN.
- [ ] Phiếu công bố sản phẩm mỹ phẩm hoàn chỉnh kèm bộ CFS, LOA đã kiểm tra hợp pháp hóa lãnh sự.
- [ ] Bản dự thảo Nhãn phụ tiếng Việt đúng quy định Nghị định 43/2017/NĐ-CP và cảnh báo thành phần.
- [ ] Danh mục kiểm tra 4 phần Hồ sơ thông tin sản phẩm (PIF) lưu kho hậu kiểm.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/hpe-cosmetic-notification-cpsr.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\hpe-cosmetic-notification-cpsr` (Windows) hoặc `~/.gemini/config/plugins/hpe-cosmetic-notification-cpsr` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/hpe-cosmetic-notification-cpsr/` vào `.agents/skills/hpe-cosmetic-notification-cpsr` hoặc `.claude/skills/hpe-cosmetic-notification-cpsr`.

### Cấu trúc tệp trong Repository
```text
hpe-cosmetic-notification-cpsr/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/hpe-cosmetic-notification-cpsr/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
├── templates/mau-van-ban-a4-nd30.html  # Mẫu in A4 chuẩn NĐ 30/2020/NĐ-CP
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
