# 01 — Problem Scan & Quick Problem Cards

> Vai trò: AI Product Engineer tại Vin Smart Future  
> Phạm vi khảo sát: VinFast, Xanh SM, Vinhomes và Vinmec

## Phase 1 — SCAN

| # | Công ty thành viên | Lens | Mô tả bài toán / bottleneck |
|---:|---|---|---|
| 1 | Xanh SM | Tốn thời gian | Khi tài xế báo hết pin hoặc lỗi sạc giữa đường, điều phối viên phải tra GPS, tìm trạm sạc phù hợp và soạn hướng dẫn thủ công, mất khoảng 15 phút mỗi lượt. |
| 2 | Vinhomes | Lặp lại | Phản ánh của cư dân trên ứng dụng phải được nhân viên đọc, phân loại và chuyển đến đúng ban quản lý/tòa nhà; các nhóm lỗi lặp lại như mất nước, hỏng đèn và tiếng ồn chiếm nhiều thời gian. |
| 3 | Vinmec | Tốn thời gian | Bác sĩ phải đọc bệnh án, kết quả xét nghiệm và ghi chú để tự viết bản tóm tắt xuất viện, khoảng 20–30 phút mỗi bệnh nhân. |
| 4 | VinFast | Lặp lại | Nhân viên tài chính đối chiếu dữ liệu phiên sạc từ nhiều đối tác với hóa đơn hàng tuần, dễ bỏ sót chênh lệch và phải kiểm tra thủ công hàng nghìn dòng dữ liệu. |
| 5 | Xanh SM | Stakeholder Pain | Trung tâm vận hành phải nghe lại cuộc gọi và đọc ghi chú để phân loại lý do khách hủy chuyến, khiến việc tìm nguyên nhân hệ thống bị chậm và tài xế không nhận được phản hồi kịp thời. |
| 6 | Vinpearl | AI-upgrade | Quản lý khách sạn phải đọc review từ nhiều nền tảng để phát hiện phàn nàn khẩn cấp như phòng bẩn, thái độ phục vụ hoặc sự cố tiện nghi. |

### Lựa chọn top 3

Ba bài toán được chọn để phân tích nhanh là:

1. Xử lý sự cố pin/sạc thực địa của Xanh SM — tác động trực tiếp đến thời gian xe ngừng hoạt động.
2. Phân loại và điều hướng phản ánh cư dân Vinhomes — dữ liệu ngôn ngữ đa dạng nhưng workflow lặp lại.
3. Soạn tóm tắt hồ sơ xuất viện Vinmec — tiết kiệm thời gian bác sĩ, nhưng cần Human-in-the-loop vì thuộc lĩnh vực y tế.

## Phase 2 — QUICK-ASSESS

### Quick Problem Card #1 — Xanh SM: Trợ lý xử lý sự cố pin/sạc

**Bài toán:** Tài xế Xanh SM báo hết pin hoặc lỗi sạc giữa đường nhưng điều phối viên phải xử lý thủ công, làm xe chờ lâu và có thể mất chuyến tiếp theo.

**Công ty:** Xanh SM (GSM)

**Actor đang gặp khó khăn:** Tài xế cần được hướng dẫn an toàn; điều phối viên tại trung tâm vận hành phải tra cứu và ra phương án hỗ trợ.

**Workflow thủ công hiện tại:**

```text
Tài xế gọi báo sự cố
  → Điều phối viên ghi nhận biển số và tình trạng pin
  → Tra vị trí GPS xe trên bản đồ
  → Tra cứu trạm sạc còn chỗ và loại cổng phù hợp
  → Soạn tin chỉ dẫn hoặc gọi xe cứu hộ
  → Gửi hướng dẫn cho tài xế
```

**Bước tốn thời gian/lỗi nhất:** Tra cứu trạm phù hợp và soạn hướng dẫn, khoảng 10–12 phút/lượt; dễ chọn nhầm trạm xa hoặc sai loại cổng khi pin thấp.

**AI có thể hỗ trợ:** Trích xuất thông tin từ cuộc gọi/ghi chú, kết hợp dữ liệu GPS và dữ liệu trạm đã xác thực để tạo bản nháp hướng dẫn tại bước tra cứu và soạn tin.

**Metric thành công:** Giảm thời gian xử lý từ 15 phút xuống dưới 3 phút/lượt; ít nhất 98% bản nháp chọn đúng loại trạm; 100% tin nhắn được điều phối viên duyệt trước khi gửi.

**Quick Architecture:** LLM Feature kết hợp Rule-based safety gate. Rule kiểm tra pin, khoảng cách và loại cổng; LLM chỉ diễn giải dữ liệu thành tin nhắn dễ hiểu.

### Quick Problem Card #2 — Vinhomes: Phân loại và điều hướng phản ánh cư dân

**Bài toán:** Nhân viên CSKH Vinhomes phải đọc từng phản ánh tự do của cư dân rồi phân loại và chuyển thủ công đến đúng bộ phận.

**Công ty:** Vinhomes

**Actor đang gặp khó khăn:** Nhân viên CSKH và ban quản lý tòa nhà; cư dân phải chờ phản ánh được chuyển đúng nơi.

**Workflow thủ công hiện tại:**

```text
Cư dân gửi phản ánh trên ứng dụng
  → Nhân viên CSKH đọc nội dung và kiểm tra tòa/căn hộ
  → Gắn nhóm vấn đề: kỹ thuật, an ninh, vệ sinh, phí hoặc dịch vụ
  → Chuyển ticket đến ban quản lý phù hợp
  → Nhân viên phụ trách xử lý và cập nhật trạng thái
```

**Bước tốn thời gian/lỗi nhất:** Đọc và phân loại ticket, khoảng 5–8 phút/ticket; phản ánh viết tắt, dùng tiếng lóng hoặc có nhiều vấn đề dễ bị route sai.

**AI có thể hỗ trợ:** Phân loại chủ đề, trích xuất tòa/căn hộ và mức độ khẩn cấp, sau đó đề xuất queue/bộ phận nhận ticket. Ticket có thông tin pháp lý, tranh chấp hoặc đe dọa an toàn phải chuyển người duyệt.

**Metric thành công:** 90% ticket được phân loại trong dưới 10 giây; độ chính xác route đạt ít nhất 95%; giảm thời gian xử lý ban đầu từ 8 phút xuống dưới 1 phút/ticket.

**Quick Architecture:** Rule + LLM Feature. Rule xử lý mã tòa, nhóm SLA và từ khóa khẩn cấp; LLM xử lý cách diễn đạt tự nhiên và tạo lý do phân loại để nhân viên kiểm tra.

### Quick Problem Card #3 — Vinmec: Draft tóm tắt hồ sơ xuất viện

**Bài toán:** Bác sĩ mất nhiều thời gian tổng hợp thông tin lâm sàng thành bản tóm tắt xuất viện dễ hiểu cho bệnh nhân.

**Công ty:** Vinmec

**Actor đang gặp khó khăn:** Bác sĩ điều trị và điều dưỡng; bệnh nhân cần bản tóm tắt chính xác về chẩn đoán, thuốc và lịch tái khám.

**Workflow thủ công hiện tại:**

```text
Bác sĩ mở bệnh án điện tử
  → Đọc diễn biến điều trị và kết quả xét nghiệm
  → Đối chiếu thuốc, thủ thuật và hướng dẫn theo dõi
  → Tự viết tóm tắt xuất viện
  → Bác sĩ rà soát, ký và bàn giao cho bệnh nhân
```

**Bước tốn thời gian/lỗi nhất:** Tổng hợp dữ liệu từ nhiều phần của bệnh án và viết bản nháp, khoảng 20–30 phút/bệnh nhân; có rủi ro bỏ sót hoặc diễn đạt sai thông tin thuốc.

**AI có thể hỗ trợ:** Trích xuất các trường dữ liệu đã được phép sử dụng và tạo bản nháp theo mẫu bệnh viện. Bác sĩ bắt buộc kiểm tra từng trường, chỉnh sửa và ký trước khi phát hành.

**Metric thành công:** Giảm thời gian soạn nháp từ trung bình 25 phút xuống dưới 8 phút/bệnh nhân; 100% bản tóm tắt được bác sĩ phê duyệt; tỷ lệ thiếu trường bắt buộc dưới 2%.

**Quick Architecture:** LLM Feature có schema cố định, kết hợp Rule validation. Không dùng Agent tự trị vì đây là tác vụ y tế có rủi ro cao; AI không được chẩn đoán, kê đơn hoặc tự phát hành hồ sơ.

## So sánh nhanh và ranh giới ban đầu

| Bài toán | Giá trị tiềm năng | Rủi ro chính | Quyết định sơ bộ |
|---|---|---|---|
| Xanh SM — sự cố pin | Cao, ảnh hưởng trực tiếp đến uptime và SLA | Chỉ dẫn sai có thể khiến xe cạn pin giữa đường | Ưu tiên prototype với rule safety gate và duyệt người |
| Vinhomes — route phản ánh | Cao, volume lớn và workflow lặp lại | Route sai hoặc bỏ sót ticket khẩn cấp | Có thể thử nghiệm với tập dữ liệu đã ẩn danh |
| Vinmec — tóm tắt xuất viện | Cao, tiết kiệm thời gian bác sĩ | Sai thông tin y tế ảnh hưởng bệnh nhân | Chỉ tạo draft, bắt buộc bác sĩ kiểm tra và ký |

