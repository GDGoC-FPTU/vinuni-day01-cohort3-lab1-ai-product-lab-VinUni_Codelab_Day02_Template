### 📝 List bài toán của tôi:
| # | Subsidiary (VinFast/Xanh SM...) | Lens | Mô tả ngắn bài toán |
|---|----------------------------------|------|---------------------|
| 1 | VinFast | Lặp lại (Repetitive) | Phân loại và định tuyến phản hồi báo cáo lỗi phần mềm xe EV từ ứng dụng người dùng. |
| 2 | Xanh SM | Pain từ người khác | Xử lý và kiểm tra khiếu nại của tài xế về lỗi định vị sai lệch cuốc xe. |
| 3 | Vinhomes | Tốn thời gian | Giải đáp thắc mắc lặp đi lặp lại của cư dân về quy định tòa nhà, phí dịch vụ và thủ tục. |
| 4 | Vinmec | AI-upgrade | Tóm tắt nhanh hồ sơ bệnh án, lịch sử khám bệnh dài hạn cho bác sĩ trước ca khám. |
| 5 | Vinpearl | Lặp lại | Tư vấn lịch trình du lịch, gợi ý tiện ích và hỗ trợ đặt phòng cá nhân hóa cho du khách. |

---

### 🃏 QUICK PROBLEM CARDS (Chọn 3 bài)

```text
┌─────────────────────────────────────────────────────────────┐
│ QUICK PROBLEM CARD #1                                       │
│                                                             │
│ Bài toán (1 câu): Phân loại và định tuyến tự động hàng ngàn │
│ phản hồi lỗi phần mềm từ ứng dụng người dùng xe VinFast.    │
│ Công ty thành viên: [x] VinFast  [ ] Xanh SM  [ ] Vinhomes  │
│                     [ ] Vinmec   [ ] Khác (Ghi rõ)________  │
│                                                             │
│ Ai đang đau (Actor)? Nhân viên CSKH và Kỹ thuật viên.       │
│                                                             │
│ Workflow thủ công hiện tại (3-5 bước):                      │
│   1. KH gửi lỗi ──> 2. Đọc báo cáo ──> 3. Gán tag ──> 4. Gửi│
│                                                             │
│ Bước nào tốn thời gian/lỗi nhất? Bước 2 & 3 (⏱ 5 phút/lượt) │
│ AI có thể nhảy vào hỗ trợ ở bước nào? Phân tích text, tự    │
│ động gán tag (VD: Lỗi pin) và định tuyến ticket.            │
│                                                             │
│ Đo thành công bằng gì (Metric có số)?                       │
│   Giảm thời gian phân loại ticket từ 5 phút ──> dưới 10s    │
│                                                             │
│ Quick Architecture: [ ] No AI  [ ] Rule  [x] LLM  [ ] Agent │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│ QUICK PROBLEM CARD #2                                       │
│                                                             │
│ Bài toán (1 câu): Trả lời nhanh chóng thắc mắc lặp lại của  │
│ cư dân về nội quy, phí dịch vụ, thủ tục tại khu đô thị.     │
│ Công ty thành viên: [ ] VinFast  [ ] Xanh SM  [x] Vinhomes  │
│                     [ ] Vinmec   [ ] Khác (Ghi rõ)________  │
│                                                             │
│ Ai đang đau (Actor)? Ban quản lý tòa nhà, CSKH.             │
│                                                             │
│ Workflow thủ công hiện tại (3-5 bước):                      │
│   1. Nhận tin ──> 2. Tra cứu quy định ──> 3. Soạn tin ──>   │
│   4. Trả lời                                                │
│                                                             │
│ Bước nào tốn thời gian/lỗi nhất? Bước 2 & 3 (⏱ 10 phút/lượt)│
│ AI có thể nhảy vào hỗ trợ ở bước nào? Trực tiếp tra cứu     │
│ Database nội quy và tự động sinh dự thảo phản hồi (draft).  │
│                                                             │
│ Đo thành công bằng gì (Metric có số)?                       │
│   Giảm thời gian phản hồi cư dân từ 10 phút ──> dưới 1 phút │
│                                                             │
│ Quick Architecture: [ ] No AI  [ ] Rule  [x] LLM  [ ] Agent │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│ QUICK PROBLEM CARD #3                                       │
│                                                             │
│ Bài toán (1 câu): Tự động tóm tắt hồ sơ bệnh án lịch sử dài │
│ hạn để bác sĩ nắm bắt nhanh thông tin trước ca khám.        │
│ Công ty thành viên: [ ] VinFast  [ ] Xanh SM  [ ] Vinhomes  │
│                     [x] Vinmec   [ ] Khác (Ghi rõ)________  │
│                                                             │
│ Ai đang đau (Actor)? Bác sĩ khám bệnh.                      │
│                                                             │
│ Workflow thủ công hiện tại (3-5 bước):                      │
│   1. Mở hồ sơ ──> 2. Đọc bệnh án cũ ──> 3. Tìm thông tin dị │
│   ứng/bệnh nền ──> 4. Bắt đầu ca khám                       │
│                                                             │
│ Bước nào tốn thời gian/lỗi nhất? Bước 2 & 3 (⏱ 7 phút/lượt) │
│ AI có thể nhảy vào hỗ trợ ở bước nào? Đọc toàn bộ hồ sơ cũ  │
│ và trích xuất thành 1 trang tóm tắt, highlight rủi ro y khoa│
│                                                             │
│ Đo thành công bằng gì (Metric có số)?                       │
│   Tiết kiệm 5 phút tra cứu hồ sơ cũ cho mỗi ca khám.        │
│                                                             │
│ Quick Architecture: [ ] No AI  [ ] Rule  [x] LLM  [ ] Agent │
└─────────────────────────────────────────────────────────────┘
