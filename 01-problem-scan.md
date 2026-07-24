# Phase 1 & 2: Individual Problem Scan & Quick Assessments (Vin Smart Future)

**Họ và tên:** Lê Ngọc Khánh  
**Mã số sinh viên (MSSV):** 20240001  
**Nhánh Git:** `khanh`  
**Chủ đề xuyên suốt:** AI hỗ trợ phân loại và chuyển yêu cầu của cư dân Vinhomes.

---

## 🔍 Bước 1: Liệt kê 5 vấn đề (Problem Scan)

| STT | Công ty | Vấn đề | Lăng kính (Lens) | AI có thể giúp |
|:---:|---|---|---|---|
| 1 | **Vinhomes** | Phân loại phản ánh của cư dân | Lặp lại, tốn thời gian | Phân loại và đề xuất bộ phận xử lý |
| 2 | **Vinpearl** | Trả lời email hỏi về phòng và dịch vụ | Lặp lại | Tóm tắt và soạn phản hồi |
| 3 | **VinFast** | Tiếp nhận mô tả lỗi xe từ khách hàng | Tốn thời gian | Tóm tắt lỗi và phân loại yêu cầu |
| 4 | **Xanh SM** | Xử lý báo cáo đồ thất lạc | Stakeholder Pain | Trích xuất thông tin và đối chiếu báo cáo |
| 5 | **Vinhomes** | Tổng hợp phản ánh lặp lại trong tháng | AI-upgrade | Gom nhóm và tạo báo cáo xu hướng |

---

## 🃏 Bước 2: 3 Quick Problem Cards

### ┌─────────────────────────────────────────────────────────────┐
### │ QUICK PROBLEM CARD #1                                       │
### └─────────────────────────────────────────────────────────────┘
* **Tên bài toán:** Phân loại yêu cầu cư dân
* **Công ty:** Vinhomes
* **Người gặp khó khăn:** Nhân viên CSKH và ban quản lý Vinhomes.
* **Quy trình hiện tại:**  
  Nhận yêu cầu ──> đọc nội dung ──> hỏi thêm thông tin ──> phân loại ──> chọn bộ phận ──> soạn phản hồi ──> chuyển phiếu.
* **Bước tốn thời gian nhất:**  
  Đọc, phân loại và lựa chọn bộ phận xử lý. Giả định mất khoảng 5 phút cho mỗi yêu cầu.
* **AI có thể giúp:**  
  Tóm tắt nội dung, phân loại vấn đề, phát hiện thông tin còn thiếu, đề xuất mức độ ưu tiên và tạo bản nháp phản hồi.
* **Metric thành công:**  
  Giảm thời gian phân loại từ khoảng 5 phút xuống dưới 1 phút. Độ chính xác phân loại mục tiêu đạt ít nhất 90%.
* **Kiến trúc:**  
  LLM Feature, có nhân viên phê duyệt (Human-in-the-loop).

---

### ┌─────────────────────────────────────────────────────────────┐
### │ QUICK PROBLEM CARD #2                                       │
### └─────────────────────────────────────────────────────────────┘
* **Tên bài toán:** Xử lý báo cáo đồ thất lạc trên xe
* **Công ty:** Xanh SM (GSM)
* **Người gặp khó khăn:** Khách hàng đi xe và nhân viên tổng đài Xanh SM.
* **Quy trình hiện tại:**  
  Khách hàng báo thất lạc ──> Nhân viên gọi tài xế kiểm tra ──> Ghi nhận thông tin xe và chuyến đi ──> Đối chiếu mô tả tài sản ──> Phản hồi khách hàng.
* **Bước tốn thời gian nhất:**  
  Trích xuất chi tiết mô tả tài sản và đối chiếu thông tin chuyến đi thủ công (mất ~10 phút/lượt).
* **AI có thể giúp:**  
  Tự động trích xuất đặc điểm tài sản từ mô tả của khách, tự đối chiếu với nhật ký báo cáo đồ nhặt được của tài xế và gợi ý kết quả trùng khớp.
* **Metric thành công:**  
  Giảm thời gian xử lý phản hồi đồ thất lạc từ 10 phút xuống 2 phút; tăng tỉ lệ tìm lại tài sản thành công lên >85%.
* **Kiến trúc:**  
  LLM Feature + Rule Matching Engine.

---

### ┌─────────────────────────────────────────────────────────────┐
### │ QUICK PROBLEM CARD #3                                       │
### └─────────────────────────────────────────────────────────────┘
* **Tên bài toán:** Tự động phản hồi email đặt phòng & hỏi dịch vụ
* **Công ty:** Vinpearl / VinWonders
* **Người gặp khó khăn:** Nhân viên chăm sóc khách hàng và tư vấn phòng Vinpearl.
* **Quy trình hiện tại:**  
  Nhận email khách ──> Đọc yêu cầu ngày/số lượng khách ──> Tra cứu hệ thống trống phòng ──> Soạn email báo giá và chính sách ──> Gửi khách hàng.
* **Bước tốn thời gian nhất:**  
  Soạn thảo văn bản email báo giá cá nhân hóa theo mẫu và chính sách mới nhất (~8 phút/email).
* **AI có thể giúp:**  
  Tóm tắt yêu cầu từ email thô, tra cứu chính sách và tự động tạo bản nháp email phản hồi báo giá chuẩn mực cho nhân viên kiểm tra.
* **Metric thành công:**  
  Giảm thời gian soạn phản hồi từ 8 phút xuống 1.5 phút; tăng tốc độ chốt đơn tư vấn phòng lên 30%.
* **Kiến trúc:**  
  LLM Feature (có nhân viên duyệt trước khi gửi).
