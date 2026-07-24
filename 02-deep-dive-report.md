Với đề tài đã chọn là **“AI hỗ trợ phân loại và chuyển yêu cầu cư dân Vinhomes”**, nhóm bạn có thể viết `02-deep-dive-report.md` theo mẫu dưới đây.

Các số liệu thời gian và chi phí là **giả định cho bài tập**. Nhóm cần thay bằng kết quả khảo sát hoặc ghi rõ “giả định cần xác minh”.

---

# DEEP-DIVE REPORT

## 1. Thông tin nhóm

- **Tên nhóm:*ai-product-lab-vinno
*   
- **Đề tài:** AI hỗ trợ phân loại và chuyển yêu cầu cư dân Vinhomes

- **Người phụ trách**: Nguyễn Trọng Toàn

## 2. Quyết định lựa chọn

Nhóm quyết định chọn bài toán:

> **Ứng dụng AI hỗ trợ nhân viên CSKH Vinhomes phân loại, xác định mức độ ưu tiên và chuyển yêu cầu của cư dân đến bộ phận phù hợp.**

### Lý do lựa chọn

- Nhân viên phải xử lý nhiều yêu cầu dạng văn bản.
- Nội dung cư dân gửi thường không theo biểu mẫu thống nhất.
- Việc đọc, phân loại và chuyển từng yêu cầu có tính lặp lại.
- LLM phù hợp với việc hiểu, tóm tắt và phân loại văn bản.
- AI chỉ tạo đề xuất, nhân viên vẫn kiểm tra trước khi xử lý nên rủi ro có thể kiểm soát.

## 3. Current-State Workflow

Quy trình hiện tại được nhóm giả định như sau:

```text
Cư dân gửi yêu cầu qua ứng dụng/hotline
→ Hệ thống tạo ticket
→ Nhân viên CSKH đọc nội dung
→ Kiểm tra thông tin còn thiếu
→ Xác định loại yêu cầu và mức độ ưu tiên
→ Tìm bộ phận phụ trách
→ Soạn phản hồi cho cư dân
→ Chuyển ticket đến bộ phận xử lý
```

### Thời gian xử lý giả định

| Bước | Người thực hiện | Thời gian |
|---|---|---:|
| Tiếp nhận ticket | Hệ thống/CSKH | 0,5 phút |
| Đọc và tóm tắt nội dung | CSKH | 1,5 phút |
| Phân loại và xác định ưu tiên | CSKH | 1,5 phút |
| Tìm bộ phận phụ trách | CSKH | 1,5 phút |
| Soạn phản hồi | CSKH | 1 phút |
| Chuyển ticket | CSKH | 0,5 phút |
| **Tổng thời gian thao tác** | | **Khoảng 6,5 phút/ticket** |

Thời gian trên chưa tính thời gian chờ cư dân bổ sung thông tin.

### Bottleneck và Handoff

- 🔴 **Bottleneck:** Phân loại yêu cầu và xác định bộ phận phụ trách.
- 🔴 **Bottleneck:** Kiểm tra yêu cầu có thiếu thông tin hay không.
- 🔄 **Handoff:** Từ cư dân sang bộ phận CSKH.
- 🔄 **Handoff:** Từ CSKH sang kỹ thuật, an ninh, kế toán hoặc ban quản lý.

Phần này cần được vẽ thành file riêng:

```text
04-workflow-diagram.png
```

## 4. Problem Statement 6-field

| Field | Nội dung |
|---|---|
| **1. Actor / Operator** | Nhân viên CSKH và nhân viên ban quản lý tại các khu đô thị Vinhomes. |
| **2. Current Workflow** | Khi cư dân gửi phản ánh, nhân viên phải đọc nội dung, kiểm tra thông tin, phân loại vấn đề, xác định mức độ ưu tiên, tìm bộ phận phụ trách, soạn phản hồi và chuyển ticket. Quy trình hiện tại chủ yếu dựa trên thao tác thủ công. |
| **3. Bottleneck** | Nội dung do cư dân nhập không theo mẫu, có thể thiếu thông tin hoặc chứa nhiều vấn đề trong cùng một yêu cầu. Nhân viên mất nhiều thời gian để xác định loại vấn đề, mức độ khẩn cấp và bộ phận xử lý. |
| **4. Business Impact** | Thời gian phản hồi kéo dài, ticket có thể bị chuyển nhầm bộ phận, cư dân phải cung cấp lại thông tin và nhân viên CSKH phải thực hiện nhiều thao tác lặp lại. |
| **5. Success Metric** | Giảm thời gian thao tác trung bình từ giả định 6,5 phút xuống dưới 2 phút/ticket; độ chính xác phân loại đạt ít nhất 90%; recall đối với yêu cầu khẩn cấp đạt ít nhất 95%; 100% phản hồi do AI tạo phải được nhân viên duyệt. |
| **6. Operational Boundary** | AI được tóm tắt, phân loại, phát hiện thông tin thiếu, đề xuất mức độ ưu tiên, đề xuất bộ phận và soạn phản hồi dạng nháp. AI không được tự gửi phản hồi, tự chuyển ticket, tự hứa thời gian xử lý, tự quyết định bồi thường hoặc xử lý các trường hợp liên quan đến cháy, y tế, an ninh và pháp lý. |

## 5. AI Fit

Nhóm đánh giá ba phương án:

| Phương án | Ưu điểm | Hạn chế | Quyết định |
|---|---|---|---|
| Rule/State Machine | Dễ kiểm soát, phù hợp từ khóa khẩn cấp | Khó hiểu nội dung tự do, cách diễn đạt đa dạng | Dùng làm lớp kiểm tra an toàn |
| LLM Feature | Có thể tóm tắt, phân loại và soạn phản hồi từ văn bản tự do | Có nguy cơ phân loại sai hoặc tạo thông tin không có thật | **Lựa chọn chính** |
| Agentic Loop | Có thể tự thực hiện nhiều bước | Rủi ro cao vì có thể tự chuyển hoặc gửi ticket sai | Chưa sử dụng |

### Quyết định AI Fit

Nhóm chọn kiến trúc kết hợp:

> **Rule-based safety layer + LLM Feature + Human-in-the-loop**

- Rule kiểm tra các từ khóa khẩn cấp như “cháy”, “khói”, “ngất”, “đột nhập”.
- LLM tóm tắt, phân loại và tạo bản nháp.
- Nhân viên CSKH kiểm tra và thực hiện hành động cuối cùng.
- Không sử dụng Agent tự trị trong giai đoạn đầu.

## 6. Future-State Flow

```text
Cư dân gửi yêu cầu
        ↓
Hệ thống tạo ticket
        ↓
Rule kiểm tra từ khóa khẩn cấp
        ↓
🔵 AI tóm tắt nội dung
        ↓
🔵 AI phân loại và phát hiện thông tin thiếu
        ↓
🔵 AI đề xuất mức độ ưu tiên và bộ phận phụ trách
        ↓
🔵 AI soạn phản hồi dạng DRAFT
        ↓
🟢 Nhân viên CSKH kiểm tra
        ↓
🟢 Nhân viên chỉnh sửa và phê duyệt
        ↓
Nhân viên gửi phản hồi và chuyển ticket
```

### Structured output đề xuất

```json
{
  "status": "DRAFT_ONLY",
  "summary": "Cư dân báo rò rỉ nước tại nhà vệ sinh",
  "category": "TECHNICAL_WATER_LEAK",
  "priority": "HIGH",
  "missing_information": [
    "Mã căn hộ",
    "Hình ảnh vị trí rò rỉ"
  ],
  "suggested_team": "Bộ phận kỹ thuật",
  "draft_response": "Ban quản lý đã tiếp nhận phản ánh...",
  "requires_human_review": true
}
```

## 7. Human-in-the-loop

Con người bắt buộc phải phê duyệt ở các bước:

- Kiểm tra loại yêu cầu.
- Kiểm tra mức độ ưu tiên.
- Kiểm tra bộ phận được đề xuất.
- Chỉnh sửa phản hồi nếu cần.
- Quyết định gửi phản hồi.
- Quyết định chuyển ticket.

AI không có quyền tự gửi hoặc tự chuyển ticket.

## 8. Fallback

Hệ thống chuyển sang xử lý thủ công nếu:

- Không gọi được API AI.
- Kết quả không đúng cấu trúc JSON.
- Yêu cầu chứa nhiều vấn đề không thể phân loại rõ ràng.
- Thiếu mã căn hộ hoặc thông tin liên hệ.
- Nội dung liên quan đến an ninh, y tế, cháy nổ, pháp lý hoặc tài chính.
- Category nằm ngoài danh sách cho phép.

Quy trình fallback:

```text
AI lỗi hoặc kết quả không hợp lệ
→ Không gửi và không chuyển ticket
→ Đánh dấu NEED_HUMAN_REVIEW
→ Đưa ticket vào hàng chờ xử lý thủ công
→ Nhân viên CSKH tiếp tục theo quy trình cũ
```

Ví dụ kết quả fallback:

```json
{
  "status": "NEED_HUMAN_REVIEW",
  "reason": "Yêu cầu có dấu hiệu liên quan đến an toàn",
  "requires_human_review": true
}
```

## 9. AI Readiness Checklist

| Tiêu chí | Trạng thái | Giải thích |
|---|---|---|
| Có dữ liệu mẫu/log sạch để kiểm thử? | ⚠️ Chưa xác nhận | Nhóm chưa có dữ liệu thật từ Vinhomes. Có thể bắt đầu bằng dữ liệu giả lập và cần thu thập ticket đã ẩn thông tin cá nhân. |
| Rủi ro khi AI sai có thể kiểm soát? | ✅ Có | AI chỉ tạo đề xuất; nhân viên duyệt mọi kết quả. Các trường hợp rủi ro cao được chuyển sang xử lý thủ công. |
| Stakeholder sẵn sàng thay đổi quy trình? | ⚠️ Chưa xác nhận | Cần phỏng vấn nhân viên CSKH và ban quản lý trước khi pilot. |
| Có metric đo lường? | ✅ Có | Thời gian xử lý, độ chính xác phân loại, recall của trường hợp khẩn cấp và tỷ lệ nhân viên sửa kết quả AI. |
| Có fallback? | ✅ Có | Khi AI lỗi hoặc gặp yêu cầu nhạy cảm, hệ thống quay lại quy trình thủ công. |
| Có bảo vệ dữ liệu cá nhân? | ⚠️ Cần bổ sung | Cần ẩn tên, số điện thoại, địa chỉ và thiết lập quyền truy cập dữ liệu. |

## 10. Ước lượng chi phí pilot

### Giả định

- Thời gian pilot: 4 tuần.
- Chỉ thử nghiệm nội bộ, chưa tự động gửi ticket.
- Dữ liệu được ẩn thông tin cá nhân.
- Chi phí nhân sự là mức giả định cho bài tập.
- Chưa bao gồm thuế và tích hợp hệ thống production.

| Hạng mục | Cách tính giả định | Chi phí |
|---|---:|---:|
| Phân tích nghiệp vụ và chuẩn bị dữ liệu | 6 ngày × 1,2 triệu | 7,2 triệu |
| Phát triển backend và prompt | 15 ngày × 2 triệu | 30 triệu |
| Xây dựng giao diện/tích hợp thử nghiệm | 8 ngày × 2 triệu | 16 triệu |
| Kiểm thử, bảo mật và đánh giá | 5 ngày × 2 triệu | 10 triệu |
| API AI, logging và hạ tầng pilot | Ngân sách cố định | 3 triệu |
| **Tạm tính** | | **66,2 triệu** |
| Dự phòng 15% | 66,2 × 15% | **9,93 triệu** |
| **Tổng ngân sách pilot** | | **Khoảng 76,13 triệu đồng** |

### Công thức tính chi phí API

Nếu pilot xử lý 500 ticket/ngày trong 30 ngày:

```text
Số ticket = 500 × 30 = 15.000 ticket

Input token giả định:
15.000 × 500 token = 7.500.000 token

Output token giả định:
15.000 × 250 token = 3.750.000 token

Chi phí API =
7,5 × giá một triệu input token
+ 3,75 × giá một triệu output token
```

Nhóm cần điền giá API tại thời điểm nộp bài thay vì ghi một mức giá không có nguồn.

## 11. Quyết định cuối cùng

Đánh dấu:

```text
[ ] GO
[x] NOT YET
[ ] NO-GO
```

### Justification

Nhóm lựa chọn **NOT YET đối với triển khai vận hành thực tế**, nhưng có thể tiếp tục xây dựng prototype offline.

Lý do:

- Bài toán phù hợp với LLM vì đầu vào là văn bản tự do.
- Rủi ro có thể giảm bằng rule, HITL và fallback.
- Nhóm chưa có dữ liệu ticket thật đã được ẩn thông tin cá nhân.
- Chưa xác nhận baseline thời gian xử lý hiện tại.
- Chưa có ý kiến của nhân viên CSKH và ban quản lý.
- Chưa kiểm thử độ chính xác trên các trường hợp cháy, an ninh, y tế, tài chính và pháp lý.

Dự án có thể chuyển từ **NOT YET sang GO** khi đáp ứng đủ:

1. Có ít nhất một tập ticket đã ẩn thông tin cá nhân để kiểm thử.
2. Đo được baseline thời gian và độ chính xác của quy trình hiện tại.
3. Xây dựng danh sách category và bộ phận phụ trách được stakeholder phê duyệt.
4. Recall đối với yêu cầu khẩn cấp đạt ít nhất 95%.
5. Không có trường hợp AI tự gửi hoặc tự chuyển ticket.
6. Có cơ chế logging, phân quyền và fallback sang xử lý thủ công.



sdfs

