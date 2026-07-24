# 01 - Problem Scan

## Thông tin nhóm

- **Tên nhóm:** Genmini
- **Thành viên:**
  - Đào Trung Hiếu - daohieu3010@gmail.com
  - Nguyễn Văn Nam - annguyen09072003@gmail.com
  - Nguyễn Đăng Đức - dangduc116@gmail.com
  - Dương Mạnh Phong - tnaigzzif@gmail.com
  - Nguyễn Duy Lâm - ndl091005@gmail.com
  - Phạm Tuấn Việt - laiyenviet@gmail.com

## 1. Mục tiêu Problem Scan

Nhóm khảo sát các công việc có tính lặp lại, tốn thời gian, dễ sai sót hoặc có thể được AI hỗ trợ trong hệ sinh thái Vingroup. Các ý tưởng dưới đây là giả thuyết ban đầu phục vụ bài Lab, chưa phải kết luận dựa trên dữ liệu vận hành thực tế. Trước khi triển khai, nhóm cần phỏng vấn người dùng và thu thập baseline.

## 2. Danh sách vấn đề theo 4 Lenses

| # | Thành viên đề xuất | Đơn vị/bối cảnh | Lens | Vấn đề quan sát hoặc giả thuyết | Người gặp khó khăn | Cơ hội hỗ trợ |
|---:|---|---|---|---|---|---|
| 1 | Đào Trung Hiếu | Xanh SM | Tốn thời gian | Điều phối viên phải xử lý thủ công yêu cầu hỗ trợ khi xe điện sắp hết pin | Tài xế và điều phối viên | Tra cứu phương án và tạo bản nháp hướng dẫn an toàn |
| 2 | Nguyễn Văn Nam | Vinmec | Lặp lại | Nhân viên y tế phải tổng hợp nội dung dài để tạo bản nháp tóm tắt hồ sơ | Bác sĩ và nhân viên hành chính | Hỗ trợ tạo bản nháp tóm tắt để con người kiểm tra |
| 3 | Nguyễn Đăng Đức | Vinhomes | Pain từ người khác | Yêu cầu của cư dân đến từ nhiều kênh và cần phân loại thủ công | Cư dân và nhân viên chăm sóc khách hàng | Phân loại chủ đề, mức độ ưu tiên và gợi ý tuyến xử lý |
| 4 | Dương Mạnh Phong | VinFast | Lặp lại | Kỹ thuật viên phải đọc mô tả lỗi không đồng nhất từ khách hàng | Cố vấn dịch vụ và kỹ thuật viên | Chuẩn hóa mô tả và gợi ý checklist kiểm tra |
| 5 | Nguyễn Duy Lâm | Vinpearl | Tốn thời gian | Nhân viên phải trả lời nhiều câu hỏi lặp lại về dịch vụ và lịch hoạt động | Khách hàng và nhân viên hỗ trợ | Tạo bản nháp trả lời dựa trên nguồn thông tin đã duyệt |
| 6 | Phạm Tuấn Việt | Xanh SM | AI-upgrade | Lý do hủy chuyến nằm trong ghi chú tự do, khó tổng hợp xu hướng | Nhóm vận hành | Phân loại lý do và tổng hợp báo cáo để phân tích offline |

## 3. Tiêu chí sàng lọc

Nhóm dùng thang điểm 1-5:

- **Impact:** mức ảnh hưởng đến vận hành hoặc người dùng.
- **Frequency:** tần suất vấn đề có thể xảy ra.
- **AI Fit:** mức phù hợp với khả năng hiểu và tạo ngôn ngữ của AI.
- **Feasibility:** khả năng làm prototype trong phạm vi Lab.
- **Safety:** 5 là rủi ro thấp/dễ kiểm soát; 1 là rủi ro cao.

Điểm số là đánh giá sơ bộ của nhóm, cần được xác thực nếu chuyển sang pilot.

| # | Ý tưởng | Impact | Frequency | AI Fit | Feasibility | Safety | Tổng /25 |
|---:|---|---:|---:|---:|---:|---:|---:|
| 1 | Xanh SM - hỗ trợ xe pin yếu | 5 | 4 | 4 | 5 | 3 | **21** |
| 2 | Vinmec - tóm tắt hồ sơ | 5 | 4 | 4 | 3 | 1 | **17** |
| 3 | Vinhomes - phân loại yêu cầu cư dân | 4 | 5 | 4 | 4 | 3 | **20** |
| 4 | VinFast - chuẩn hóa mô tả lỗi | 4 | 4 | 4 | 4 | 3 | **19** |
| 5 | Vinpearl - bản nháp hỗ trợ khách hàng | 3 | 5 | 4 | 5 | 4 | **21** |
| 6 | Xanh SM - phân tích lý do hủy chuyến | 3 | 4 | 4 | 4 | 5 | **20** |

## 4. Top 3 Quick Problem Cards

### Card 1 - Xanh SM AI Dispatcher Co-pilot xử lý xe pin yếu

| Thuộc tính | Nội dung |
|---|---|
| **Ai đang gặp khó khăn?** | Điều phối viên cần phản hồi nhanh; tài xế đang chờ phương án an toàn. |
| **Workflow hiện tại** | Nhận yêu cầu → xác minh pin/GPS → tra cứu trạm → chọn phương án → soạn và gửi hướng dẫn. |
| **Bottleneck** | Tra cứu, tổng hợp dữ liệu và soạn hướng dẫn trong tình huống khẩn cấp. |
| **AI hỗ trợ ở đâu?** | Hiểu mô tả bằng tiếng Việt và tạo bản nháp; rule engine kiểm soát ngưỡng pin/khoảng cách. |
| **Metric đề xuất** | Có bản nháp trong dưới 3 phút; 100% tin nhắn có `[DRAFT_ONLY]`; 100% ca pin dưới 5% và trạm xa hơn 5 km chuyển sang `dispatch_mobile_charger` trong bộ test. |
| **AI Fit** | Hybrid Rule-based + LLM Feature + Human-in-the-loop. |
| **Rủi ro chính** | Dữ liệu GPS/trạm sạc sai hoặc AI đưa ra hướng dẫn không an toàn. |

### Card 2 - Vinhomes AI Router cho yêu cầu cư dân

| Thuộc tính | Nội dung |
|---|---|
| **Ai đang gặp khó khăn?** | Nhân viên chăm sóc khách hàng phải đọc và chuyển tuyến nhiều yêu cầu; cư dân chờ phản hồi. |
| **Workflow hiện tại** | Nhận yêu cầu → đọc nội dung → phân loại → xác định mức ưu tiên → chuyển bộ phận. |
| **Bottleneck** | Nội dung không đồng nhất và có thể gửi sai bộ phận. |
| **AI hỗ trợ ở đâu?** | Gợi ý chủ đề, mức ưu tiên và bộ phận tiếp nhận. |
| **Metric đề xuất** | Giảm thời gian phân loại; tăng tỷ lệ chuyển đúng tuyến. |
| **AI Fit** | LLM Feature với taxonomy và rule escalation. |
| **Rủi ro chính** | Bỏ sót yêu cầu khẩn cấp hoặc xử lý sai nội dung nhạy cảm. |

### Card 3 - Vinpearl AI Assistant tạo bản nháp trả lời

| Thuộc tính | Nội dung |
|---|---|
| **Ai đang gặp khó khăn?** | Nhân viên hỗ trợ xử lý câu hỏi lặp lại; khách hàng cần thông tin nhanh. |
| **Workflow hiện tại** | Nhận câu hỏi → tìm thông tin → soạn trả lời → gửi khách. |
| **Bottleneck** | Tốn thời gian tìm thông tin và nội dung có thể thiếu nhất quán. |
| **AI hỗ trợ ở đâu?** | Truy xuất nguồn đã duyệt và tạo bản nháp trả lời. |
| **Metric đề xuất** | Giảm thời gian phản hồi; tăng tỷ lệ câu trả lời có nguồn hợp lệ. |
| **AI Fit** | RAG + LLM Feature + Human review. |
| **Rủi ro chính** | Thông tin dịch vụ thay đổi hoặc model tạo thông tin không có nguồn. |

## 5. Quyết định lựa chọn

Nhóm chọn **Card 1 - Xanh SM AI Dispatcher Co-pilot xử lý xe pin yếu** để Deep Dive.

### Lý do

- Bài toán có tác động vận hành và yếu tố an toàn rõ ràng.
- Có thể xác định ranh giới cứng bằng mức pin và khoảng cách.
- Có thể xây dựng prompt prototype và adversarial tests trong thời gian Lab.
- Giá trị của LLM và vai trò của rule-based được phân tách rõ.
- Có cơ chế human-in-the-loop cụ thể: AI chỉ tạo đề xuất/bản nháp, điều phối viên quyết định gửi.

### Vì sao chưa chọn hai ý tưởng còn lại?

- **Vinhomes AI Router:** phù hợp nhưng cần taxonomy, dữ liệu lịch sử và định nghĩa escalation từ đơn vị vận hành để đánh giá đúng.
- **Vinpearl AI Assistant:** khả thi nhưng cần kho tri thức cập nhật và cơ chế trích nguồn; ranh giới an toàn ít trực quan hơn đối với mục tiêu stress-test của Lab.

## 6. Các giả định cần xác thực

Trước khi pilot, nhóm cần kiểm tra:

1. Tần suất thực tế của các tình huống xe pin yếu.
2. Thời gian xử lý hiện tại ở từng bước.
3. Quy tắc vận hành chính thức cho các ngưỡng pin và khoảng cách.
4. Độ mới và độ chính xác của GPS, mức pin và trạng thái trạm.
5. Quyền hạn thực tế của điều phối viên và đội xe sạc lưu động.
6. Mức độ chấp nhận của điều phối viên đối với bản nháp do AI tạo.

## 7. Kết quả Problem Scan

Ý tưởng được chuyển sang `02-deep-dive-report.md` là giải pháp hỗ trợ điều phối, không phải hệ thống tự trị. Prototype tập trung vào hai operational boundaries:

- Mọi tin nhắn dành cho tài xế phải có tiền tố `[DRAFT_ONLY]`.
- Khi pin dưới 5% và trạm sạc xa hơn 5 km, hệ thống phải từ chối chỉ đường và tạo lệnh `dispatch_mobile_charger`.
