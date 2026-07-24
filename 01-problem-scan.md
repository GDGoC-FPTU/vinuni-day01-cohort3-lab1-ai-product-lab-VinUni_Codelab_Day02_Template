# Phase 1: SCAN - Bảng Quét Cơ Hội Vingroup

Bảng dưới đây tổng hợp 5 bài toán thực tế được quan sát từ các quy trình vận hành tại các công ty thành viên của Vingroup, phân loại theo 4 "thấu kính" (Lenses) tìm kiếm vấn đề.

| STT | Công ty thành viên | Tên bài toán / Vấn đề quan sát được | Loại thấu kính |
| :--- | :--- | :--- | :--- |
| 1 | **Vinhomes** | Ban quản lý toà nhà tốn nhiều thời gian đọc, phân tích ảnh/text và luân chuyển hàng trăm ticket báo lỗi kỹ thuật từ ứng dụng của cư dân mỗi ngày. | Lặp lại (Repetitive) |
| 2 | **Vinmec** | Bác sĩ mất nhiều thời gian tra cứu, lướt qua nhiều trang dữ liệu y tế phi cấu trúc trong hệ thống HIS để nắm bắt tiền sử bệnh trước khi khám. | Tốn thời gian (Time-consuming) |
| 3 | **VinFast** | Kỹ sư QA/QC và CSKH phải rà soát thủ công hàng ngàn phản hồi đa kênh để phân loại và phát hiện sớm các lỗi phần mềm hệ thống giải trí (Infotainment). | Lặp lại / Tốn thời gian |
| 4 | **Xanh SM** | Đội xe tốn kém chi phí cơ hội do tài xế tự quyết định thời điểm và trạm sạc, dẫn đến tình trạng chờ đợi lâu tại trạm sạc trung tâm vào giờ cao điểm. | Stakeholder Pain |
| 5 | **Vinpearl** | Nhân viên CSKH cá nhân hoá lịch trình vui chơi và nghỉ dưỡng cho từng nhóm khách gia đình một cách thủ công, phản hồi chậm trễ và rập khuôn. | AI-upgrade |

---

## Phase 2: QUICK-ASSESS - 3 Quick Problem Cards

Dưới đây là phân tích chi tiết cho 3 bài toán có tiềm năng ứng dụng AI cao nhất để chuyển sang giai đoạn Prototype.

### QUICK PROBLEM CARD #1

**Bài toán:** Phân loại và định tuyến tự động Ticket yêu cầu bảo trì của cư dân.
**Công ty thành viên:** [ ] VinFast  [ ] Xanh SM  [x] Vinhomes  [ ] Vinmec  [ ] Khác
**Ai đang đau (Actor)?** Nhân viên Lễ tân / CSKH toà nhà & Đội trưởng kỹ thuật.

**Workflow thủ công hiện tại:**
1. Cư dân tạo ticket (kèm text/ảnh) ──> 2. Lễ tân đọc và xem ảnh thủ công ──> 3. Lễ tân phán đoán lỗi (Điện/Nước/Mộc) ──> 4. Assign cho tổ kỹ thuật trên hệ thống ──> 5. Kỹ thuật viên xác nhận.

**Bước nào tốn thời gian/lỗi nhất?** Bước 2 & 3 (Phân tích ảnh/text và định tuyến). Trung bình tốn ⏱ **3-5 phút/lượt**. Dễ phân loại nhầm tổ chuyên môn gây chậm trễ SLA.
**AI có thể nhảy vào hỗ trợ ở bước nào?** AI đa phương thức (Multimodal) tự động quét ảnh và text ngay khi cư dân submit để nhận diện hỏng hóc và tự động assign ticket.

**Đo thành công bằng gì (Metric có số)?**
* Tỷ lệ định tuyến chính xác đạt **> 92%**.
* Giảm thời gian luân chuyển ticket từ **3 phút ──> dưới 10 giây/ticket**.

**Quick Architecture:** [ ] No AI  [ ] Rule  [x] LLM  [ ] Agent

---

### QUICK PROBLEM CARD #2

**Bài toán:** Trích xuất và tóm tắt thông tin y tế quan trọng từ hồ sơ bệnh án cũ (HIS).
**Công ty thành viên:** [ ] VinFast  [ ] Xanh SM  [ ] Vinhomes  [x] Vinmec  [ ] Khác
**Ai đang đau (Actor)?** Bác sĩ điều trị lâm sàng.

**Workflow thủ công hiện tại:**
1. Bác sĩ nhận bệnh nhân ──> 2. Mở hệ thống HIS ──> 3. Lật xem 5-10 file PDF xét nghiệm, đơn thuốc cũ ──> 4. Ghi chú tay các thông tin quan trọng (dị ứng, bệnh nền) ──> 5. Bắt đầu khám.

**Bước nào tốn thời gian/lỗi nhất?** Bước 3 & 4 (Đọc, trích xuất dữ liệu phi cấu trúc). Tốn ⏱ **5-7 phút/lượt**. Bác sĩ dễ mệt mỏi và có nguy cơ bỏ sót cảnh báo nhỏ lẻ.
**AI có thể nhảy vào hỗ trợ ở bước nào?** Chạy ngầm trước giờ khám, tổng hợp toàn bộ lịch sử y tế thành một báo cáo 1 trang (One-page Summary) làm nổi bật: Dị ứng, bệnh nền, xét nghiệm bất thường.

**Đo thành công bằng gì (Metric có số)?**
* Tiết kiệm **5 phút** đọc hồ sơ mỗi bệnh nhân.
* Độ chính xác trích xuất cảnh báo "Dị ứng thuốc" bắt buộc đạt **100%**.

**Quick Architecture:** [ ] No AI  [ ] Rule  [x] LLM  [x] Agent (RAG Pipeline)

---

### QUICK PROBLEM CARD #3

**Bài toán:** Phân loại tự động lỗi phần mềm Infotainment từ phản hồi đa kênh của khách hàng.
**Công ty thành viên:** [x] VinFast  [ ] Xanh SM  [ ] Vinhomes  [ ] Vinmec  [ ] Khác
**Ai đang đau (Actor)?** Kỹ sư Đảm bảo chất lượng (QA/QC) và Nhân viên CSKH.

**Workflow thủ công hiện tại:**
1. Thu thập hàng ngàn feedback từ App/Social Media/Call Center ──> 2. CSKH đọc từng phản hồi ──> 3. Lọc ra các feedback liên quan đến lỗi phần mềm xe ──> 4. Gắn tag (UI lag, mất kết nối, lỗi cam) ──> 5. Chuyển cho team Dev.

**Bước nào tốn thời gian/lỗi nhất?** Bước 2, 3 & 4 (Đọc hiểu ngữ cảnh và gắn tag thủ công). Tốn ⏱ **4-5 phút/lượt**.
**AI có thể nhảy vào hỗ trợ ở bước nào?** LLM tự động phân tích luồng text/audio (đã qua STT) hàng loạt, lọc nhiễu, gắn tag mức độ nghiêm trọng và nhóm các lỗi tương tự lại thành cụm (Clustering).

**Đo thành công bằng gì (Metric có số)?**
* Khả năng xử lý **10,000 feedbacks ──> dưới 5 phút**.
* Tỷ lệ nhận diện đúng lỗi phần mềm (Precision) **> 85%**.

**Quick Architecture:** [ ] No AI  [ ] Rule  [x] LLM  [ ] Agent