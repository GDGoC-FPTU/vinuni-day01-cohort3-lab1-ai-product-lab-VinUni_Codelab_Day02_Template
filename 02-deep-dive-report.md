# 📄 Báo Cáo Phân Tích Sâu (Deep-Dive Report) — Nhóm

## 👥 Thông tin thành viên nhóm:
*   **Tên nhóm:** Gemini
*   **Thành viên:**
    1. Phạm Tuấn Việt - 2A202601987 - (Nhóm trưởng)
    2. Nguyễn Duy Lâm - 2A202601073
    3. Nguyễn Đăng Đức - 2A202601787
    4. Dương Mạnh Phong - 2A202601557
    5. Nguyễn Văn An - 2A202601817
    6. Đào Trung Hiếu - 2A202601059

---

## 🎯 Quyết định lựa chọn

Sau khi cân nhắc và đánh giá ma trận nỗ lực - tác động, nhóm quyết định chọn bài toán: **Phân loại và định tuyến tự động Ticket yêu cầu bảo trì của cư dân Vinhomes** để thực hiện Deep-Dive. 

**Lý do lựa chọn:** 
Bài toán này xảy ra với tần suất rất cao (hàng ngàn lượt mỗi ngày trên toàn hệ thống đô thị), dữ liệu đầu vào có cấu trúc rõ ràng (hình ảnh đính kèm + text mô tả), và có khả năng ứng dụng trực tiếp AI Đa phương thức (Multimodal AI) để mang lại giá trị tức thì. Việc giải quyết nút thắt này không chỉ giảm tải cho bộ phận CSKH mà còn cải thiện trực tiếp SLA (Cam kết chất lượng dịch vụ) với cư dân.

---

## 🏗️ 3.2. Problem Statement (6-field)

| Field | Nội dung chi tiết |
| :--- | :--- |
| **1. Actor / Operator** | Nhân viên Lễ tân / CSKH toà nhà và Đội trưởng các tổ kỹ thuật (Điện, Nước, Mộc, Điều hoà) tại Vinhomes. |
| **2. Current Workflow** | Cư dân gửi yêu cầu sửa chữa (kèm text và ảnh) qua app Vinhomes Resident ➔ Lễ tân mở CRM đọc mô tả và xem ảnh ➔ Phán đoán lỗi thuộc chuyên môn của tổ nào ➔ Phân công cho tổ kỹ thuật tương ứng trên hệ thống ➔ Trạng thái chuyển thành "Đã tiếp nhận". |
| **3. Bottleneck** | Bước Lễ tân đọc hiểu nội dung và định tuyến. Việc này tốn trung bình **3-5 phút/ticket**. Ảnh chụp thường mờ hoặc góc hẹp, cộng thêm mô tả lủng củng khiến Lễ tân dễ phân loại nhầm (VD: Nước rỉ từ ống đồng máy lạnh bị đẩy sang tổ Nước thay vì Điện lạnh). |
| **4. Business Impact** | Chậm trễ SLA tiếp nhận sự cố vào các giờ cao điểm. Việc phân loại sai dẫn đến kỹ thuật viên đi nhầm căn hộ, không mang đúng dụng cụ, phải quay về báo lại. Điều này gây lãng phí hàng ngàn giờ công mỗi tháng và làm cư dân đánh giá thấp chất lượng dịch vụ. |
| **5. Success Metric** | 1. Tỷ lệ định tuyến (Routing) chính xác đạt **> 92%**.<br>2. Giảm thời gian luân chuyển một ticket từ lúc tạo đến máy của kỹ thuật viên từ **3 phút xuống dưới 10 giây**. |
| **6. Operational Boundary** | **Cho phép:** AI được quyền phân tích hình ảnh/text, tự động gắn Tag phân loại và đẩy thẳng ticket cho tổ kỹ thuật.<br>**Cấm Tuyệt Đối:** AI KHÔNG được tự động duyệt các yêu cầu xuất tư trang/thiết bị có phát sinh chi phí, và KHÔNG được tự động phản hồi ấn định thời gian hoàn thành cụ thể cho cư dân. |

---

## 🚀 3.3. Future-State Flow & AI Fit

*   **Mức độ AI Fit:** **LLM Feature (Multimodal Classification)**. Không cần thiết kế Agentic Loop phức tạp vì quy trình luân chuyển có luồng trạng thái cố định. Chỉ cần LLM tham gia vào khâu trích xuất đặc trưng và phân loại.

*   **Sơ đồ Quy trình tương lai (Future-State Flow):**

```text
┌──────────────┐     ┌───────────────┐     ┌───────────────┐
│ Bước 1       │     │ Bước 2 (AI Step)│   │ Bước 3        │
│ Cư dân tạo   │     │ 🔵 LLM Vision │     │ AI trả về     │
│ Ticket trên  │ ──→ │ quét ảnh và   │ ──→ │ Confidence    │
│ App Vinhomes │     │ text mô tả    │     │ Score (Điểm   │
│              │     │ để nhận diện  │     │ tự tin)       │
└──────────────┘     └───────────────┘     └───────────────┘
                                                   │
                             ┌─────────────────────┴─────────────────────┐
                             ▼                                           ▼
                    [Score >= 85%]                              [Score < 85%]
                             │                                           │
                     ┌───────────────┐                           ┌───────────────┐
                     │ Bước 4a       │                           │ Bước 4b       │
                     │ Auto-Assign   │                           │ 🟢 HITL       │
                     │ Đẩy thẳng cho │                           │ Trả về màn    │
                     │ tổ Kỹ thuật   │                           │ hình CRM cho  │
                     │ qua App nội bộ│                           │ Lễ tân duyệt  │
                     └───────────────┘                           └───────────────┘