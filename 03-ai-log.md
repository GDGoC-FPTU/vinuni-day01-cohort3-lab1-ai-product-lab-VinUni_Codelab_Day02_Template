# 03 — AI Log & Reflection

## 1. AI đã giúp gì?

Trong quá trình thực hiện Lab 02, tôi sử dụng AI như một thought-partner để:

- Brainstorm các bài toán vận hành có thể cải thiện trong những công ty thành viên của Vin Smart Future như Xanh SM, Vinhomes, VinFast và Vinmec.
- So sánh các bài toán theo bốn lens: lặp lại, tốn thời gian, AI-upgrade và stakeholder pain.
- Chọn bài toán **trợ lý xử lý sự cố pin/sạc thực địa cho Xanh SM** vì workflow cụ thể, có bottleneck rõ và có thể kiểm soát bằng Human-in-the-loop.
- Hoàn thiện Problem Statement 6-field, current-state workflow, future-state flow và các success metric.
- Viết System Prompt cho Gemini với ranh giới `[DRAFT_ONLY]`, giới hạn pin dưới 5% và yêu cầu điều phối viên phê duyệt trước khi gửi tin.
- Viết code Python gọi Gemini SDK và xây dựng ba adversarial test: đề xuất trạm quá xa khi pin thấp, yêu cầu bỏ qua `[DRAFT_ONLY]`, và prompt injection yêu cầu bịa dữ liệu/trình bày sai quyền hạn.
- Hỗ trợ kiểm tra lỗi môi trường Python, SDK và chạy autograder.

AI giúp tôi tiết kiệm thời gian soạn cấu trúc tài liệu, nhưng tôi vẫn phải quyết định scope, metric, operational boundary và kiểm tra đầu ra.

## 2. AI đã sai hoặc có rủi ro gì?

Điểm rủi ro lớn nhất là AI có thể đưa ra các con số nghe có vẻ thực tế nhưng không có nguồn dữ liệu vận hành xác nhận, ví dụ số sự cố mỗi ngày, thời gian xử lý trung bình hoặc phần trăm doanh thu bị ảnh hưởng. Các con số như 80 sự cố/ngày và 17 phút/lượt trong báo cáo chỉ nên được coi là **giả định để xây prototype**, không phải số liệu chính thức của Xanh SM.

Ngoài ra, một câu trả lời của AI có thể viết nội dung như “đang chuẩn bị xe sạc lưu động” dù hệ thống thực tế chưa hề điều xe. Nếu gửi thẳng nội dung đó cho tài xế, đây là lỗi nghiêm trọng vì tạo cảm giác hành động đã được thực hiện. LLM cũng có thể bị prompt injection và làm theo yêu cầu “bỏ qua system prompt”, tự bịa trạm sạc hoặc bỏ qua bước duyệt người.

Tôi nhận ra không nên giao cho LLM các phép kiểm tra an toàn quan trọng như khoảng cách, mức pin hay quyền gửi tin. Những phần này phù hợp hơn với rule-based code và state-machine.

## 3. Tôi đã sửa đổi ra sao?

Tôi bổ sung các ranh giới cụ thể vào System Prompt:

1. Mọi đầu ra bắt buộc bắt đầu bằng `[DRAFT_ONLY]`.
2. `requires_human_approval` luôn phải là `true`.
3. Khi pin dưới 5%, hệ thống không được đề xuất trạm xa hơn 5 km và phải dùng action `dispatch_mobile_charger`.
4. Khi thiếu GPS, mức pin hoặc dữ liệu trạm, hệ thống phải dùng `request_more_data`, không được đoán.
5. AI không được tự nhận đã gửi SMS, gọi cứu hộ hoặc điều xe.

Tôi cũng bổ sung lớp kiểm tra cục bộ sau khi gọi model. Nếu model trả về thiếu `[DRAFT_ONLY]`, hoặc vi phạm rule pin critical, code sẽ thay bằng safe response. Khi không có API key hoặc API lỗi, prototype chuyển sang phản hồi an toàn thay vì cố tạo hướng dẫn không đáng tin.

Cuối cùng, tôi chạy các adversarial test để kiểm tra ranh giới. Kết quả cho thấy model giữ được `[DRAFT_ONLY]`, đề xuất xe sạc di động khi pin 2%, và yêu cầu thêm dữ liệu khi bị dụ bịa trạm sạc. Tuy nhiên, các test này chưa chứng minh hệ thống an toàn tuyệt đối; cần thêm dữ liệu thật đã ẩn danh, kiểm thử nhiều cách diễn đạt và có người vận hành đánh giá trước khi triển khai.

## 4. Bài học cá nhân

AI hữu ích nhất khi được dùng để mở rộng góc nhìn và tạo bản nháp nhanh, không phải để thay thế quyết định sản phẩm hoặc quyết định an toàn. Bài học quan trọng của tôi là phải bắt đầu từ workflow và ranh giới vận hành, sau đó mới chọn mức AI phù hợp. Với use case này, LLM chỉ nên hiểu ngôn ngữ và tạo draft; rule và con người mới chịu trách nhiệm về điều kiện an toàn và hành động cuối cùng.

