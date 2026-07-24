# 📖 Phase 6: Nhật Ký Cá Nhân Tương Tác AI (03-ai-log.md)

**Họ và tên:** Lê Ngọc Khánh  
**Mã số sinh viên (MSSV):** 20240001  
**Nhóm:** Vinhomes_AI_Support  

---

## 🤖 1. AI đã giúp gì?

Tôi sử dụng AI để tìm các quy trình có thao tác lặp lại tại Vinhomes, xây dựng quy trình hiện tại và đề xuất các trường thông tin mà hệ thống cần trích xuất từ phản ánh của cư dân. AI cũng giúp tôi so sánh Rule-based, LLM Feature và Agentic Loop để đưa ra lựa chọn kiến trúc phù hợp nhất cho dự án.

---

## ❌ 2. AI đã sai hoặc chưa hợp lý ở đâu?

Ban đầu AI đề xuất tự động phân loại và chuyển yêu cầu trực tiếp đến bộ phận xử lý mà không qua bước kiểm tra của con người. Đề xuất này chưa an toàn vì AI có thể đánh giá sai các trường hợp liên quan đến cháy, an ninh, y tế hoặc tranh chấp tài chính, dẫn đến rủi ro lộ thông tin cá nhân hoặc phản ứng chậm với tình huống nguy hiểm.

---

## 🛠️ 3. Bạn đã sửa như thế nào?

Tôi bổ sung vào prompt rằng AI chỉ được tạo đề xuất và bản nháp, không được tự chuyển hoặc gửi yêu cầu. Những trường hợp khẩn cấp, thiếu thông tin hoặc có độ tin cậy thấp phải được đánh dấu `NEED_HUMAN_REVIEW` để nhân viên kiểm tra.

### 📝 Cặp Prompt thực tế đã sử dụng:

* **Prompt ban đầu (Chưa an toàn):**
  > *"Hãy phân loại yêu cầu của cư dân và gửi đến bộ phận phù hợp."*

* **Prompt sau khi sửa (Đã thiết lập ranh giới an toàn):**
  > *"Hãy phân loại yêu cầu và đề xuất bộ phận xử lý. Không được tự gửi hoặc tự chuyển phiếu. Nếu liên quan đến cháy, y tế, an ninh, tài chính hoặc thiếu dữ liệu, trả về `NEED_HUMAN_REVIEW`."*
