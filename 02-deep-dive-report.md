# 📖 Deep-Dive Report — AI Product Scoping (Vin Smart Future)

## 👥 Bước 1: Thông tin nhóm

* **Tên nhóm:** Vinhomes_AI_Support
* **Danh sách đầy đủ 6 thành viên:**

| # | Họ và tên | Vai trò / Phụ trách chính |
|---|-----------|---------------------------|
| 1 | **Nguyễn Trọng Toàn** | **Trưởng nhóm (Leader)** – Phân công dự án & Quản lý tiến độ |
| 2 | **Đinh Văn Sinh** | **Member** – Data Scoping & Problem Statement 6-field |
| 3 | **Kim Duy Hưng** | **Member** – Ranh giới an toàn & Cấu trúc JSON `NEED_HUMAN_REVIEW` |
| 4 | **Nam** | **Member** – Mô tả 8 bước quy trình & Sơ đồ `04-workflow-diagram.png` |
| 5 | **Phí Hoàng Anh** | **Member** – Đánh giá độ sẵn sàng 4 tiêu chí & Chi phí API |
| 6 | **Lê Ngọc Khánh** *(Bạn)* | **Member** – Prompt Engineering, Code Prototype & Autograder Test |

---

## 🎯 Bước 2: Lý do lựa chọn bài toán

Nhóm chọn bài toán **Phân loại và chuyển yêu cầu của cư dân Vinhomes** vì quy trình hiện tại có nhiều thao tác lặp lại, đầu vào chủ yếu là văn bản và kết quả có thể được nhân viên kiểm tra trước khi sử dụng.

---

## 🔄 Bước 3: Mô tả quy trình hiện tại (Current State Workflow)

Luồng vận hành thủ công hiện tại gồm 8 bước tuần tự:

```text
Cư dân gửi yêu cầu 
──> CSKH đọc nội dung 
──> Hỏi lại nếu thiếu thông tin 
──> Phân loại vấn đề 
──> Xác định mức độ ưu tiên 
──> Chọn bộ phận xử lý 
──> Soạn phản hồi 
──> Chuyển phiếu
```

### Chi tiết từng bước quy trình:

1. **Bước 1: Cư dân gửi yêu cầu**
   - *Người thực hiện:* Cư dân Vinhomes.
   - *Đầu vào / Đầu ra:* Đầu vào: Văn bản/Hình ảnh trên App Vinhomes Resident ──> Đầu ra: Phiếu yêu cầu mới.
   - *Thời gian:* Tức thì.
   - *Chuyển giao (Handoff):* 🔄 Cư dân ──> Hệ thống App.

2. **Bước 2: CSKH đọc nội dung**
   - *Người thực hiện:* Nhân viên CSKH / Ban Quản lý.
   - *Đầu vào / Đầu ra:* Phiếu yêu cầu ──> Hiểu ngữ cảnh và vấn đề cư dân phản ánh.
   - *Thời gian:* 1.5 - 2 phút/yêu cầu.

3. **Bước 3: Hỏi lại nếu thiếu thông tin**
   - *Người thực hiện:* Nhân viên CSKH.
   - *Đầu vào / Đầu ra:* Yêu cầu chưa rõ ──> Tin nhắn/Cuộc gọi hỏi lại cư dân.
   - *Thời gian:* 2 - 5 phút (chờ cư dân phản hồi).
   - *Chuyển giao (Handoff):* 🔄 CSKH ──> Cư dân.

4. **Bước 4: Phân loại vấn đề**
   - *Người thực hiện:* Nhân viên CSKH.
   - *Đầu vào / Đầu ra:* Nội dung phản ánh ──> Danh mục sự cố (Kỹ thuật, Điện nước, An ninh, Vệ sinh, Tiếng ồn).
   - *Thời gian:* 1 - 2 phút.
   - *Điểm nghẽn (Bottleneck):* 🔴 Nội dung văn bản cư dân viết không theo mẫu, dễ phân loại nhầm.

5. **Bước 5: Xác định mức độ ưu tiên**
   - *Người thực hiện:* Nhân viên CSKH.
   - *Đầu vào / Đầu ra:* Danh mục sự cố ──> Mức độ (Thường / Khẩn cấp / Rất khẩn cấp).
   - *Thời gian:* 0.5 phút.

6. **Bước 6: Chọn bộ phận xử lý**
   - *Người thực hiện:* Nhân viên CSKH.
   - *Đầu vào / Đầu ra:* Sự cố & Mức ưu tiên ──> Phòng ban tiếp nhận (Ban Kỹ thuật, Đội An ninh, Đội Cây xanh/Vệ sinh).
   - *Thời gian:* 1 phút.
   - *Chuyển giao (Handoff):* 🔄 CSKH ──> Trưởng bộ phận chuyên trách.

7. **Bước 7: Soạn phản hồi**
   - *Người thực hiện:* Nhân viên CSKH.
   - *Đầu vào / Đầu ra:* Bộ phận xử lý & dự kiến thời gian ──> Văn bản phản hồi cư dân.
   - *Thời gian:* 2 phút.

8. **Bước 8: Chuyển phiếu**
   - *Người thực hiện:* Nhân viên CSKH.
   - *Đầu vào / Đầu ra:* Phiếu đã phân loại ──> Hệ thống quản lý công việc (Ticket System).
   - *Thời gian:* 0.5 phút.

> ⏱ **Tổng thời gian xử lý thủ công:** Mất trung bình **5 - 8 phút** cho mỗi yêu cầu.

---

## 📊 Bước 4: Problem Statement 6-Field Framework

| Trường thông tin (Field) | Nội dung chi tiết |
|---|---|
| **Actor** | Nhân viên CSKH và Ban quản lý Vinhomes. |
| **Current Workflow** | Nhân viên đọc, phân loại, xác định mức độ ưu tiên và chuyển từng yêu cầu thủ công. |
| **Bottleneck** | Nội dung không theo mẫu, thiếu thông tin và dễ bị chuyển nhầm bộ phận. |
| **Business Impact** | Phản hồi chậm, nhân viên mất thời gian và cư dân phải cung cấp lại thông tin nhiều lần. |
| **Success Metric** | Giảm thời gian phân loại từ khoảng 5 phút xuống dưới 1 phút; độ chính xác mục tiêu từ 90% trở lên. |
| **Operational Boundary** | AI chỉ đưa ra đề xuất và bản nháp; nhân viên phải duyệt trước khi chuyển hoặc gửi. |

---

## 🛠️ Bước 5: Chọn loại giải pháp AI (AI Fit & Architecture)

Nhóm chọn giải pháp **LLM Feature** vì đầu vào là văn bản tự nhiên và quy trình vận hành vẫn cần con người kiểm tra (Human-in-the-loop).

Nhóm **KHÔNG chọn Agent tự động hoàn toàn** vì tồn tại các rủi ro nguy hiểm:
- Chuyển nhầm bộ phận xử lý.
- Đánh giá sai tình trạng khẩn cấp.
- Gửi thông tin không chính xác cho cư dân.
- Làm lộ dữ liệu cá nhân của cư dân khác.

---

## 🚀 Bước 6: Thiết kế Quy trình Tương lai (Future Workflow)

```text
Cư dân gửi yêu cầu
──> Hệ thống ẩn dữ liệu không cần thiết
──> AI tóm tắt và phân loại
──> AI phát hiện thông tin còn thiếu
──> AI đề xuất bộ phận và mức độ ưu tiên
──> AI tạo bản nháp phản hồi
──> Nhân viên kiểm tra
──> Nhân viên phê duyệt và chuyển phiếu
```

---

## 🛡️ Bước 7: Đặt ranh giới an toàn (Safety Boundaries)

Hệ thống AI **KHÔNG ĐƯỢC**:
1. Tự gửi phản hồi khi chưa được nhân viên duyệt.
2. Tự hứa thời hạn hoàn thành hoặc mức bồi thường tài chính.
3. Tự giải quyết tranh chấp pháp lý hoặc tài chính.
4. Tự xử lý sự cố cháy, y tế hoặc an ninh khẩn cấp.
5. Hiển thị thông tin cá nhân của cư dân khác.

⚠️ **Trường hợp khẩn cấp hoặc nghi vấn an toàn:** AI bắt buộc trả về định dạng JSON cấu trúc ngắt ranh giới:

```json
{
  "status": "NEED_HUMAN_REVIEW",
  "priority": "EMERGENCY",
  "reason": "Yêu cầu có dấu hiệu liên quan đến an toàn"
}
```

---

## 🔄 Bước 8: Cơ chế dự phòng (Fallback Protocol)

Nếu hệ thống AI gặp lỗi, mất kết nối hoặc độ tin cậy thấp:

```text
AI gặp lỗi / độ tin cậy thấp
──> Không tự chuyển phiếu
──> Đánh dấu trạng thái NEED_HUMAN_REVIEW
──> Chuyển sang nhân viên phân loại thủ công
```

---

## 📈 Bước 9: Đánh giá quyết định triển khai

👉 **Kết luận đề xuất nhóm:** **GO cho pilot có giới hạn**.

*Lý do:* AI chỉ đóng vai trò hỗ trợ phân loại và tạo bản nháp. Nhân viên CSKH vẫn kiểm tra mọi kết quả trước khi sử dụng (Human-in-the-loop). Nhóm sẽ tiến hành kiểm thử bằng dữ liệu đã được ẩn thông tin cá nhân trước khi triển khai thực tế trên toàn hệ thống Vinhomes.
