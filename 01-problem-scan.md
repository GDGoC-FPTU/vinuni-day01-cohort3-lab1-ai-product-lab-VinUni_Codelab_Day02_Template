# 01 - Problem Scan & Quick Assess

Vai trò: AI Product Engineer tại Vin Smart Future.
Mục tiêu: quét nhanh các bottleneck vận hành trong hệ sinh thái Vingroup, sau đó chọn 3 bài toán tiềm năng nhất để lập Quick Problem Card.

---

## Phase 1 - Scan

| # | Subsidiary | Lens | Mô tả ngắn bài toán |
|---|---|---|---|
| 1 | VinFast | Stakeholder Pain | **Sai lệch trạng thái sạc/phí phạt đỗ quá giờ**: khách phản ánh app/trụ báo khác nhau, xe chưa đầy nhưng hệ thống tính đã đầy hoặc phát sinh phí đỗ không sạc. AI có thể phát hiện bất thường giữa dữ liệu xe, trụ sạc, app và log thanh toán trước khi phát sinh khiếu nại. |
| 2 | Xanh SM | AI-upgrade | **Gợi ý điểm đón/route chưa ổn, tài xế/khách hủy chuyến**: vị trí xe có thể cập nhật chậm, route không tối ưu, điểm đón khó tiếp cận hoặc tài xế hủy chuyến. AI có thể tối ưu pickup point, dự đoán rủi ro hủy chuyến và gợi ý điều phối lại. |
| 3 | Vinhomes | Time-consuming | **Phân loại và xử lý ticket cư dân**: BQL có thể bị quá tải bởi ticket lặp lại như hóa đơn, intercom, booking tiện ích, đồng bộ thông tin cư dân. AI có thể tự phân loại, ưu tiên, gợi ý phản hồi và route đúng bộ phận. |
| 4 | Vinmec | Time-consuming | **Đặt lịch khám và điều phối luồng bệnh nhân**: bệnh nhân cần được gợi ý chuyên khoa, khung giờ, bác sĩ và hướng dẫn trước khi đến viện. AI có thể triage triệu chứng ở mức hành chính, dự báo no-show/late arrival và tối ưu lịch bác sĩ/phòng khám. |
| 5 | VinWonders / Vinpearl | AI-upgrade | **Booking vé, đăng nhập, thanh toán và hỗ trợ tại công viên**: người dùng có thể gặp lỗi login, chưa nhận vé, không hiểu chính sách vé hoặc cần thông tin trò chơi theo thời gian thực. AI chatbot + trợ lý hành trình có thể giải thích vé/chính sách, xử lý lỗi booking và cập nhật lịch trình. |

---

## Phase 2 - Quick Assess

### Quick Problem Card #1

| Trường | Nội dung |
|---|---|
| Bài toán (1 câu) | Phát hiện và xử lý sớm sai lệch trạng thái sạc/phí đỗ quá giờ tại trạm sạc VinFast trước khi khách hàng phải gửi khiếu nại. |
| Công ty thành viên | VinFast |
| Ai đang đau (Actor)? | Khách hàng dùng xe điện, nhân viên CSKH VinFast/V-Green, đội vận hành trạm sạc và kế toán đối soát giao dịch sạc. |
| Workflow thủ công hiện tại | 1. Khách cắm sạc và theo dõi trạng thái trên app/trụ sạc -> 2. Hệ thống ghi log phiên sạc, thời điểm đầy pin, thời điểm rút sạc và phí phát sinh -> 3. Nếu khách thấy sai lệch, khách gửi ticket/khiếu nại -> 4. CSKH tra cứu log xe, log trụ, hóa đơn, thanh toán -> 5. Bộ phận vận hành/kế toán xác minh và phản hồi/hoàn phí nếu có lỗi. |
| Bước tốn thời gian/lỗi nhất | Tra cứu và đối chiếu log xe - trụ sạc - app - hóa đơn sau khi có khiếu nại. Ước tính 15 phút/lượt. |
| AI có thể hỗ trợ ở bước nào? | Sau bước 2 và trước bước 3: AI/anomaly detector tự phát hiện phiên sạc có dấu hiệu bất thường, gom bằng chứng, tạo case nháp và gợi ý hành động cho nhân viên. |
| Metric thành công | Giảm thời gian xử lý một khiếu nại sạc từ khoảng 15 phút xuống dưới 4 phút; phát hiện tự động ít nhất 80% phiên sạc bất thường trước khi khách gửi ticket; giảm 30% ticket lặp lại liên quan đến phí sạc/phí đỗ. |
| Quick Architecture | [ ] No AI  [ ] Rule  [ ] LLM  [x] Agent |

**Kiến trúc sơ bộ:** dùng rule/anomaly detection để bắt tín hiệu lệch rõ ràng, sau đó Agent gom log từ hệ thống sạc, app, hóa đơn và tạo bản tóm tắt điều tra. Human-in-the-loop bắt buộc trước mọi quyết định hoàn tiền, xóa phí hoặc nhắn khách.

---

### Quick Problem Card #2

| Trường | Nội dung |
|---|---|
| Bài toán (1 câu) | Giảm hủy chuyến và thời gian chờ bằng cách gợi ý điểm đón/route khả thi hơn cho chuyến Xanh SM. |
| Công ty thành viên | Xanh SM |
| Ai đang đau (Actor)? | Khách đặt xe, tài xế Xanh SM, điều phối vận hành khu vực và CSKH xử lý phản ánh chuyến đi. |
| Workflow thủ công hiện tại | 1. Khách nhập điểm đón/điểm đến trên app -> 2. Hệ thống gán tài xế và route mặc định -> 3. Tài xế tự gọi/chat để xác nhận điểm đón nếu vị trí không rõ -> 4. Nếu điểm đón khó tiếp cận hoặc route không hợp lý, tài xế/khách chờ lâu hoặc hủy chuyến -> 5. CSKH/điều phối xử lý phản ánh sau chuyến. |
| Bước tốn thời gian/lỗi nhất | Tài xế và khách phải tự xác nhận lại điểm đón khi GPS/pin map không đúng hoặc điểm đón khó dừng xe. Ước tính 5 phút/lượt có vấn đề. |
| AI có thể hỗ trợ ở bước nào? | Ở bước 1-2: AI gợi ý pickup point dễ đón hơn dựa trên bản đồ, lịch sử hủy/chờ, loại đường, điểm cấm dừng và hành vi tài xế; đồng thời cảnh báo chuyến có rủi ro hủy. |
| Metric thành công | Giảm thời gian chờ trung bình của nhóm chuyến có rủi ro từ 7 phút xuống dưới 4 phút; giảm tỷ lệ hủy do sai/khó tìm điểm đón ít nhất 20%; tăng tỷ lệ tài xế đến đúng điểm đón trong 3 phút đầu lên trên 85%. |
| Quick Architecture | [ ] No AI  [ ] Rule  [ ] LLM  [x] Agent |

**Kiến trúc sơ bộ:** kết hợp rule địa lý với mô hình dự đoán rủi ro hủy/chờ; Agent điều phối chỉ gợi ý lại điểm đón/route và gửi prompt xác nhận cho khách/tài xế. Không tự ý đổi điểm đón nếu khách chưa xác nhận.

---

### Quick Problem Card #3

| Trường | Nội dung |
|---|---|
| Bài toán (1 câu) | Tự động phân loại, ưu tiên và soạn phản hồi nháp cho ticket cư dân Vinhomes để giảm tải cho Ban quản lý. |
| Công ty thành viên | Vinhomes |
| Ai đang đau (Actor)? | Cư dân, nhân viên lễ tân/BQL, đội kỹ thuật tòa nhà, bộ phận kế toán phí dịch vụ và CSKH khu đô thị. |
| Workflow thủ công hiện tại | 1. Cư dân gửi yêu cầu qua app/hotline/lễ tân -> 2. Nhân viên đọc nội dung và xác định nhóm vấn đề -> 3. Nhân viên hỏi thêm thông tin nếu thiếu ảnh, mã căn hộ, thời gian, loại lỗi -> 4. Ticket được chuyển cho kỹ thuật/kế toán/an ninh/dịch vụ cư dân -> 5. Nhân viên soạn phản hồi cập nhật trạng thái cho cư dân. |
| Bước tốn thời gian/lỗi nhất | Đọc nội dung tự do, phân loại ticket và soạn phản hồi đầu tiên. Ước tính 8 phút/lượt. |
| AI có thể hỗ trợ ở bước nào? | Ở bước 2-3-5: LLM phân loại intent, trích xuất thông tin chính, kiểm tra thiếu dữ liệu, gợi ý mức ưu tiên/SLA và soạn phản hồi nháp cho nhân viên duyệt. |
| Metric thành công | Giảm thời gian phân loại + soạn phản hồi đầu tiên từ 8 phút xuống dưới 2 phút; tự phân loại đúng ít nhất 85% ticket phổ biến; 90% ticket khẩn cấp được gắn nhãn ưu tiên trong dưới 30 giây. |
| Quick Architecture | [ ] No AI  [ ] Rule  [x] LLM  [ ] Agent |

**Kiến trúc sơ bộ:** LLM feature có retrieval từ FAQ/quy trình nội bộ và template phản hồi theo từng loại ticket. Rule-based vẫn dùng cho SLA, phân quyền và ticket khẩn cấp; nhân viên BQL duyệt trước khi gửi phản hồi ra ngoài.