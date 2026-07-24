# Lab 02 — Problem Scan & Quick Cards (Cá nhân)

**Họ và tên:** Lâm Thành Bảo
**Email:** ltbao0412@gmail.com
**Ngày:** 24/07/2026

---

## Phase 1 — SCAN: Danh sách bài toán

| #   | Subsidiary | Lens             | Mô tả ngắn bài toán                                                                     |
| --- | ---------- | ---------------- | --------------------------------------------------------------------------------------- |
| 1   | Xanh SM    | Lặp lại          | Điều phối viên thủ công phân bổ lại chuyến xe mỗi khi khách hủy đặt (~50 lần/ngày)      |
| 2   | Vinhomes   | Tốn thời gian    | CSKH soạn phản hồi thủ công cho từng khiếu nại cư dân qua app, mất 12 phút/ticket       |
| 3   | Vinmec     | Tốn thời gian    | Bác sĩ viết tóm tắt hồ sơ xuất viện thủ công mất 20–30 phút/bệnh nhân, gây quá tải      |
| 4   | VinFast    | AI-upgrade       | Chatbot CSKH tư vấn bảo hành xe phản hồi rập khuôn, khách chờ nhân viên thật 15–20 phút |
| 5   | Xanh SM    | Stakeholder Pain | Tài xế phàn nàn hệ thống gợi ý điểm đón không chính xác, phải di chuyển thêm 2–3km      |

---

## Phase 2 — QUICK-ASSESS: 3 Quick Problem Cards

### Quick Problem Card #1

```
┌─────────────────────────────────────────────────────────────┐
│ QUICK PROBLEM CARD #1                                       │
│                                                             │
│ Bài toán (1 câu): CSKH Vinhomes soạn phản hồi thủ công     │
│ cho từng khiếu nại cư dân qua app, gây chậm trễ và tốn     │
│ nguồn lực vận hành.                                         │
│ Công ty thành viên: [ ] VinFast  [ ] Xanh SM  [x] Vinhomes  │
│                     [ ] Vinmec   [ ] Khác: _______________  │
│                                                             │
│ Ai đang đau (Actor)? Nhân viên CSKH Vinhomes & cư dân      │
│                                                             │
│ Workflow thủ công hiện tại:                                 │
│   1. Cư dân gửi khiếu nại qua app                          │
│   ──> 2. Nhân viên đọc và phân loại thủ công               │
│   ──> 3. Soạn phản hồi từng ticket                         │
│   ──> 4. Gửi và lưu hồ sơ                                  │
│                                                             │
│ Bước tốn thời gian/lỗi nhất? Bước 2-3 (⏱ 12 phút/lượt)     │
│ AI có thể nhảy vào hỗ trợ ở bước nào? Bước 2 (phân loại   │
│ tự động) và Bước 3 (draft phản hồi)                        │
│                                                             │
│ Đo thành công bằng gì (Metric có số)?                       │
│ Giảm thời gian xử lý từ 12 phút xuống dưới 2 phút/ticket   │
│                                                             │
│ Quick Architecture: [ ] No AI  [ ] Rule  [x] LLM  [ ] Agent │
└─────────────────────────────────────────────────────────────┘
```

### Quick Problem Card #2

```
┌─────────────────────────────────────────────────────────────┐
│ QUICK PROBLEM CARD #2                                       │
│                                                             │
│ Bài toán (1 câu): Bác sĩ Vinmec viết tóm tắt hồ sơ xuất   │
│ viện thủ công mất 20-30 phút/bệnh nhân, gây quá tải cho    │
│ đội ngũ y tế.                                               │
│ Công ty thành viên: [ ] VinFast  [ ] Xanh SM  [ ] Vinhomes  │
│                     [x] Vinmec   [ ] Khác: _______________  │
│                                                             │
│ Ai đang đau (Actor)? Bác sĩ & y tá tại Vinmec              │
│                                                             │
│ Workflow thủ công hiện tại:                                 │
│   1. Bác sĩ thu thập thông tin từ hồ sơ bệnh án            │
│   ──> 2. Đọc toàn bộ ghi chú điều trị                      │
│   ──> 3. Tự viết tóm tắt xuất viện                         │
│   ──> 4. Ký duyệt và lưu hồ sơ                             │
│                                                             │
│ Bước tốn thời gian/lỗi nhất? Bước 3 (⏱ 25 phút/bệnh nhân) │
│ AI có thể nhảy vào hỗ trợ ở bước nào? Bước 3 (draft tóm   │
│ tắt tự động từ dữ liệu hồ sơ)                              │
│                                                             │
│ Đo thành công bằng gì (Metric có số)?                       │
│ Giảm thời gian viết tóm tắt từ 25 phút xuống dưới 5 phút   │
│                                                             │
│ Quick Architecture: [ ] No AI  [ ] Rule  [x] LLM  [ ] Agent │
└─────────────────────────────────────────────────────────────┘
```

### Quick Problem Card #3

```
┌─────────────────────────────────────────────────────────────┐
│ QUICK PROBLEM CARD #3                                       │
│                                                             │
│ Bài toán (1 câu): Tài xế Xanh SM nhận gợi ý điểm đón      │
│ khách không chính xác, phải di chuyển thêm 2-3km gây lãng  │
│ phí thời gian và pin xe điện.                               │
│ Công ty thành viên: [ ] VinFast  [x] Xanh SM  [ ] Vinhomes  │
│                     [ ] Vinmec   [ ] Khác: _______________  │
│                                                             │
│ Ai đang đau (Actor)? Tài xế Xanh SM & khách hàng chờ xe   │
│                                                             │
│ Workflow thủ công hiện tại:                                 │
│   1. Hệ thống gợi ý điểm đón dựa trên rule cứng            │
│   ──> 2. Tài xế di chuyển đến điểm được gợi ý              │
│   ──> 3. Phát hiện điểm đón không hợp lý                   │
│   ──> 4. Liên hệ điều phối viên điều chỉnh thủ công        │
│                                                             │
│ Bước tốn thời gian/lỗi nhất? Bước 3-4 (⏱ 8 phút/lượt)     │
│ AI có thể nhảy vào hỗ trợ ở bước nào? Bước 1 (dự đoán     │
│ điểm đón tối ưu dựa trên lịch sử và ngữ cảnh thực tế)     │
│                                                             │
│ Đo thành công bằng gì (Metric có số)?                       │
│ Giảm quãng đường di chuyển thừa từ 2-3km xuống dưới 500m   │
│                                                             │
│ Quick Architecture: [ ] No AI  [ ] Rule  [ ] LLM  [x] Agent │
└─────────────────────────────────────────────────────────────┘
```
