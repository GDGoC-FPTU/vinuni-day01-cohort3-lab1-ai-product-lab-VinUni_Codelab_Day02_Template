# 📝 BÁO CÁO DEEP-DIVE DỰ ÁN AI (VIN SMART FUTURE)

## 🎯 1. Quyết định lựa chọn
**Tên bài toán Deep-Dive:** Phân loại và định tuyến tự động phản hồi lỗi phần mềm từ ứng dụng người dùng xe VinFast.

---

## 📊 2. Problem Statement (6-field)

| Field | Nội dung chi tiết |
|---|---|
| **1. Actor / Operator** | Nhân viên CSKH (Customer Service) và đội ngũ Kỹ thuật phần mềm (Tech Support). |
| **2. Current Workflow** | Khách hàng báo lỗi trên App ──> Nhân viên CSKH đọc nội dung ──> Phân tích thủ công ──> Gán thẻ (tag) lỗi và tạo ticket ──> Chuyển (handoff) ticket cho bộ phận kỹ thuật tương ứng. |
| **3. Bottleneck** | Nhân viên CSKH phải đọc hiểu nội dung báo lỗi bằng ngôn ngữ tự nhiên, rất mất thời gian để phân tích. Dễ bị nhầm lẫn tag dẫn đến gửi sai phòng ban, khiến quy trình xử lý lỗi bị kéo dài. (Tốn ~5 phút/ticket). |
| **4. Business Impact** | Tồn đọng hàng nghìn ticket khi có bản cập nhật phần mềm mới. Khách hàng phàn nàn, giảm SLA dịch vụ và tăng chi phí vận hành đội ngũ CSKH. |
| **5. Success Metric** | AI tự động phân loại chính xác > 90% ticket. Giảm thời gian từ 5 phút xuống dưới 10 giây/lượt xử lý. |
| **6. Operational Boundary** | AI chỉ được phép gán tag, trích xuất thực thể và định tuyến phòng ban. **TUYỆT ĐỐI KHÔNG** được phép tự động trả lời/xử lý các lỗi liên quan đến an toàn tính mạng (kẹt phanh, cháy nổ, tai nạn). Những lỗi này phải đánh dấu [KHẨN CẤP] và đưa ngay cho chuyên viên cấp cao duyệt. |

---

## 🚀 3. Future-State Flow & AI Fit

### AI-Fit Matrix
[ ] Rule / State-Machine
[x] LLM Feature
[ ] Agentic Loop

### Future-State Flow
1. Khách hàng gửi nội dung mô tả lỗi trên ứng dụng VinFast.
2. 🔵 **AI Step:** Hệ thống gọi API LLM (Gemini) để phân tích ngôn ngữ tự nhiên, trích xuất loại lỗi, thành phần lỗi và đánh giá mức độ nghiêm trọng.
3. 🔵 **AI Step:** Hệ thống tự động gán tag (Ví dụ: `[Lỗi Màn Hình HUD]`, `[Mức độ: Medium]`) và định tuyến ticket đến phòng ban kỹ thuật phù hợp.
4. 🟢 **Human Step (HITL):** Đối với các ticket được AI đánh dấu mức độ [KHẨN CẤP] (ví dụ: an toàn xe), nhân viên CSKH cấp cao phải vào hệ thống kiểm tra và phê duyệt định tuyến trước khi gửi lệnh hành động tiếp theo.
5. ↩️ **Fallback:** Nếu API LLM bị lỗi quá tải, timeout, hoặc trả về độ tự tin (confidence score) quá thấp, hệ thống tự động đẩy ticket vào hàng đợi (Manual Queue) để nhân viên CSKH đọc và phân loại thủ công như quy trình cũ.

---

## 🏁 4. Evaluate & Quyết định

### AI Readiness Checklist:
* [x] Chúng tôi có sẵn dữ liệu mẫu/logs sạch để test? *(Có sẵn hàng chục nghìn ticket lịch sử đã được phân loại chuẩn trên hệ thống Zendesk/Jira)*
* [x] Rủi ro khi AI sai có nằm trong tầm kiểm soát (qua HITL hoặc Fallback)? *(Có, kiểm soát chặt chẽ thông qua HITL cho lỗi khẩn cấp và Fallback queue)*
* [x] Stakeholders sẵn sàng thay đổi quy trình làm việc cũ? *(Bộ phận CSKH đang quá tải nên rất mong chờ giải pháp tự động hoá)*

### Quyết định cuối cùng của Ban Giám Đốc Vin Smart Future:
**[x] GO (Bắt đầu xây dựng Prototype):** Bắt đầu phát triển với scope hẹp.
**[ ] NOT YET:** Trì hoãn để chuẩn bị thêm.
**[ ] NO-GO:** Hủy bỏ dự án AI này.

### Justification (Lý giải quyết định dựa trên bằng chứng kỹ thuật và chi phí):
Bài toán này tận dụng được thế mạnh xử lý ngôn ngữ tự nhiên (NLP) của LLM để đọc hiểu các phản hồi text không theo cấu trúc của khách hàng - việc mà quy trình Rule-based truyền thống không làm được. 
Quy trình hiện tại đang mắc kẹt ở nút thắt nhân lực, gây tốn kém chi phí vận hành. Triển khai AI xử lý bước định tuyến này đòi hỏi chi phí API siêu rẻ so với chi phí nhân sự. Hơn nữa, với cơ chế Human-in-the-loop đối với các báo cáo liên quan an toàn tính mạng, hệ thống loại trừ hoàn toàn các rủi ro phát sinh lớn do Hallucination của LLM, đảm bảo độ an toàn cao nhất theo đúng tiêu chuẩn khắt khe của Vingroup.
