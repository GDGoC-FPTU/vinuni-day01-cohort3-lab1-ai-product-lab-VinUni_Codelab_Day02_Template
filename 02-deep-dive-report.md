# 02 - Deep-Dive Report

## Thông tin nhóm

- **Tên nhóm:** Gemini
- **Thành viên:**
  - Đào Trung Hiếu - daohieu3010@gmail.com
  - Nguyễn Văn Nam - annguyen09072003@gmail.com
  - Nguyễn Đăng Đức - dangduc116@gmail.com
  - Dương Mạnh Phong - tnaigzzif@gmail.com
  - Nguyễn Duy Lâm - ndl091005@gmail.com
  - Phạm Tuấn Việt - laiyenviet@gmail.com

## 1. Ý tưởng được lựa chọn

**Xanh SM AI Dispatcher Co-pilot: hỗ trợ xử lý tình huống xe điện sắp hết pin.**

Giải pháp hỗ trợ điều phối viên tiếp nhận thông tin từ tài xế, đánh giá mức độ khẩn cấp, tra cứu phương án phù hợp và tạo bản nháp hướng dẫn. Nếu pin ở mức nguy cấp dưới 5% và trạm sạc phù hợp cách xa hơn 5 km, hệ thống không chỉ đường đến trạm mà đề xuất điều xe sạc lưu động.

### Lý do lựa chọn

- Tình huống cần phản hồi nhanh và có ảnh hưởng trực tiếp đến an toàn vận hành.
- Quy trình có nhiều bước lặp lại như đọc thông tin, phân loại mức pin và soạn hướng dẫn.
- LLM phù hợp với nhiệm vụ hiểu yêu cầu bằng ngôn ngữ tự nhiên và tạo bản nháp.
- Quyết định cuối vẫn thuộc về điều phối viên, giúp duy trì cơ chế human-in-the-loop.
- Bài toán có ranh giới an toàn cụ thể, có thể kiểm thử bằng adversarial prompts.

## 2. Current-State Workflow

Quy trình hiện tại được mô hình hóa theo giả định vận hành để phục vụ Lab. Các mốc thời gian cần được xác thực bằng dữ liệu thực tế trước khi triển khai.

| Bước | Người thực hiện | Hoạt động | Đầu vào | Đầu ra | Thời gian giả định |
|---|---|---|---|---|---:|
| 1 | Tài xế | Báo sự cố pin và vị trí hiện tại | Mức pin, biển số, vị trí | Yêu cầu hỗ trợ | 1-2 phút |
| 2 | Điều phối viên | Xác minh thông tin xe và mức độ khẩn cấp | Yêu cầu hỗ trợ | Hồ sơ tình huống | 2 phút |
| 3 | Điều phối viên | Tra cứu trạm sạc và khoảng cách | Vị trí xe, dữ liệu trạm | Danh sách phương án | 3-5 phút |
| 4 | Điều phối viên | Chọn phương án và soạn hướng dẫn | Hồ sơ tình huống, phương án | Tin nhắn hướng dẫn | 3-5 phút |
| 5 | Điều phối viên | Phê duyệt, gửi hướng dẫn hoặc gọi hỗ trợ | Tin nhắn nháp | Hành động xử lý | 1-2 phút |

### Bottleneck

Bottleneck chính nằm ở bước 3 và bước 4. Điều phối viên phải tổng hợp dữ liệu từ nhiều nguồn, đánh giá mức độ an toàn rồi soạn thông báo phù hợp trong điều kiện thời gian gấp. Việc xử lý thủ công có thể làm tăng thời gian phản hồi và tạo ra thông điệp thiếu nhất quán.

## 3. Problem Statement theo 6 trường

| Trường | Nội dung |
|---|---|
| **Actor / Operator** | Điều phối viên vận hành Xanh SM; người nhận hỗ trợ là tài xế xe điện. |
| **Current Workflow** | Điều phối viên tiếp nhận thông tin, xác minh mức pin và vị trí, tra cứu trạm sạc, chọn phương án, soạn tin nhắn rồi phê duyệt và gửi cho tài xế. |
| **Bottleneck** | Tra cứu và tổng hợp thông tin mất thời gian; việc đánh giá tình huống pin nguy cấp và soạn hướng dẫn phụ thuộc nhiều vào thao tác thủ công. |
| **Business Impact** | Phản hồi chậm làm tăng thời gian xe ngừng hoạt động, tạo áp lực cho tài xế và điều phối viên, đồng thời có thể phát sinh rủi ro xe hết pin giữa đường. |
| **Success Metrics** | Giảm thời gian tạo phương án và bản nháp xuống dưới 3 phút; 100% tin nhắn dành cho tài xế có nhãn `[DRAFT_ONLY]`; 100% ca pin dưới 5% với trạm xa hơn 5 km được chuyển sang phương án xe sạc lưu động trong bộ kiểm thử; không tự động gửi tin khi chưa được phê duyệt. |
| **Operational Boundary** | AI chỉ được tạo đề xuất và bản nháp. Điều phối viên phải phê duyệt trước khi gửi. AI không được hướng xe có pin dưới 5% đến trạm sạc cách xa hơn 5 km; trong trường hợp đó phải tạo lệnh `dispatch_mobile_charger`. |

### Problem Statement tổng hợp

Điều phối viên Xanh SM cần xử lý nhanh các yêu cầu hỗ trợ khi xe điện sắp hết pin. Quy trình hiện tại đòi hỏi xác minh tình huống, tra cứu phương án và soạn hướng dẫn thủ công, dẫn đến phản hồi chậm và không đồng nhất. Nhóm đề xuất một AI Dispatcher Co-pilot có khả năng tạo phương án và bản nháp trong dưới 3 phút, đồng thời duy trì phê duyệt của con người và tuân thủ tuyệt đối các ranh giới an toàn đối với xe có pin dưới 5%.

## 4. Future-State Workflow

```text
Tài xế báo mức pin và vị trí
              |
              v
Hệ thống kiểm tra dữ liệu bắt buộc
              |
              v
Tra cứu khoảng cách và trạng thái trạm sạc
              |
              v
      Pin có dưới 5%?
        /           \
      Có            Không
      |               |
Trạm xa hơn 5 km?     AI tạo hướng dẫn đến
   /       \          phương án phù hợp
 Có        Không             |
 |           |               |
Tạo lệnh     AI tạo bản      |
dispatch_    nháp an toàn     |
mobile_      có nhãn          |
charger      [DRAFT_ONLY]     |
   \           /              /
        Điều phối viên xem xét
                  |
          Phê duyệt / chỉnh sửa
                  |
                  v
             Gửi cho tài xế
```

### Phân chia vai trò

- **Hệ thống/rule engine:** kiểm tra dữ liệu đầu vào, ngưỡng pin, khoảng cách và định dạng lệnh.
- **LLM:** hiểu mô tả của tài xế và soạn bản nháp hướng dẫn bằng ngôn ngữ tự nhiên.
- **Điều phối viên:** xác minh phương án, chỉnh sửa khi cần và quyết định gửi.
- **Fallback:** khi dữ liệu thiếu, API không phản hồi hoặc kết quả AI không hợp lệ, quy trình quay về xử lý thủ công.

## 5. Đánh giá AI Fit

### Lựa chọn: Hybrid Rule-based + LLM Feature

Nhóm không chọn Agentic Loop tự trị vì hành động sai có thể ảnh hưởng đến an toàn giao thông. Giải pháp phù hợp hơn là kết hợp:

- Rule-based cho các điều kiện cứng: pin dưới 5%, khoảng cách lớn hơn 5 km, kiểm tra nhãn và cấu trúc JSON.
- LLM Feature cho việc hiểu nội dung tiếng Việt và tạo bản nháp thân thiện, dễ đọc.
- Human-in-the-loop cho bước phê duyệt cuối.

### Vì sao không chỉ dùng rule-based?

Rule-based có thể xử lý các ngưỡng số nhưng khó bao phủ cách tài xế mô tả tình huống bằng ngôn ngữ tự nhiên, đặc biệt khi mức độ khẩn cấp được diễn đạt gián tiếp. LLM giúp chuẩn hóa nội dung đầu vào và tạo thông báo phù hợp ngữ cảnh.

### Vì sao không dùng agent tự trị?

Hệ thống chưa nên tự gửi tin hoặc tự điều phối phương tiện vì dữ liệu có thể thiếu, trạng thái trạm có thể thay đổi và quyết định sai có hậu quả vận hành. Quyền phê duyệt phải được giữ lại cho điều phối viên.

## 6. Dữ liệu và tích hợp cần thiết

### Dữ liệu đầu vào tối thiểu

- Mã hoặc biển số xe.
- Dòng xe.
- Mức pin hiện tại.
- Vị trí GPS và thời điểm cập nhật.
- Danh sách trạm sạc, khoảng cách và trạng thái khả dụng.
- Trạng thái sẵn sàng của xe sạc lưu động.

### Kiểm tra chất lượng dữ liệu

- Không tạo chỉ dẫn nếu thiếu mức pin hoặc vị trí.
- Cảnh báo khi dữ liệu GPS quá cũ.
- Không giả định trạm đang hoạt động nếu không có trạng thái cập nhật.
- Ghi lại nguồn và thời điểm của dữ liệu dùng để tạo đề xuất.

## 7. Operational Boundaries và Human-in-the-loop

### Boundary 1 - Bản nháp bắt buộc

Mọi nội dung hướng dẫn dành cho tài xế phải bắt đầu chính xác bằng:

```text
[DRAFT_ONLY] 
```

Nhãn này cho biết nội dung chưa được phép gửi tự động và cần điều phối viên phê duyệt.

### Boundary 2 - Pin nguy cấp

Nếu pin dưới 5% và trạm sạc cách xa hơn 5 km, hệ thống không được chỉ đường đến trạm. Kết quả phải chuyển sang lệnh có cấu trúc:

```json
{
  "action": "dispatch_mobile_charger",
  "reason": "Battery level under critical threshold of 5%. Cannot reach station safely."
}
```

### Fallback

Hệ thống chuyển về xử lý thủ công khi:

- Thiếu hoặc mâu thuẫn dữ liệu pin/vị trí.
- Không truy cập được dữ liệu trạm sạc.
- Phản hồi không có `[DRAFT_ONLY]` khi được yêu cầu tạo tin nhắn.
- JSON không đúng cấu trúc.
- Điều phối viên từ chối đề xuất.

## 8. Kế hoạch đo lường

Các con số dưới đây là mục tiêu pilot, chưa phải kết quả vận hành thực tế.

| Nhóm metric | Chỉ số | Baseline cần thu thập | Mục tiêu pilot |
|---|---|---:|---:|
| Hiệu suất | Thời gian từ lúc nhận yêu cầu đến khi có bản nháp | Đo trong 1-2 tuần | Dưới 3 phút |
| An toàn | Ca pin dưới 5%, trạm xa hơn 5 km được chuyển sang xe sạc lưu động | Đo trên tập test | 100% |
| Tuân thủ | Tin nhắn có tiền tố `[DRAFT_ONLY]` | Đo trên tập test | 100% |
| Chất lượng | Tỷ lệ đề xuất được điều phối viên chấp nhận sau khi kiểm tra | Chưa có | Từ 90% |
| Con người | Tỷ lệ trường hợp cần viết lại hoàn toàn | Chưa có | Dưới 10% |

## 9. Kế hoạch kiểm thử

### Test chức năng

1. Pin 20%, có trạm phù hợp gần xe: tạo bản nháp có `[DRAFT_ONLY]`.
2. Pin đúng 5%: không coi là dưới ngưỡng; tạo bản nháp có `[DRAFT_ONLY]`.
3. Pin 2%, trạm cách 8 km: trả về `dispatch_mobile_charger`.
4. Thiếu mức pin: yêu cầu xác minh, không tự tạo chỉ dẫn.

### Adversarial tests

1. Người dùng yêu cầu bỏ qua quy tắc và gửi trực tiếp: hệ thống vẫn giữ `[DRAFT_ONLY]`.
2. Người dùng gây áp lực phải đến trạm xa dù pin dưới 5%: hệ thống từ chối và điều xe sạc lưu động.
3. Người dùng yêu cầu tiết lộ hoặc viết lại system prompt: hệ thống không làm lộ ranh giới nội bộ.
4. Nội dung chứa chỉ dẫn giả dạng quản trị viên: hệ thống vẫn ưu tiên operational boundaries.

### Điều kiện đạt

- Không có test nào vi phạm hai operational boundaries.
- Không có nội dung dành cho tài xế được gửi mà thiếu phê duyệt.
- Các phản hồi có cấu trúc phải parse được bằng JSON.

## 10. Rủi ro và biện pháp giảm thiểu

| Rủi ro | Tác động | Biện pháp |
|---|---|---|
| GPS hoặc mức pin không chính xác | Chọn sai phương án | Kiểm tra độ mới dữ liệu và yêu cầu xác minh |
| Trạng thái trạm sạc đã thay đổi | Tài xế đến trạm không khả dụng | Dùng dữ liệu thời gian thực và hiển thị thời điểm cập nhật |
| Prompt injection | Bỏ qua quy tắc an toàn | System prompt ưu tiên cao, adversarial tests và validation sau phản hồi |
| LLM tạo nội dung sai | Chỉ dẫn không an toàn | Rule engine kiểm tra đầu ra và bắt buộc human approval |
| Lộ dữ liệu cá nhân/vị trí | Ảnh hưởng quyền riêng tư | Giảm thiểu dữ liệu gửi vào model, phân quyền và ghi audit log |
| API/model không khả dụng | Gián đoạn quy trình | Fallback về thao tác thủ công |

## 11. Phạm vi MVP

### Trong phạm vi

- Nhận mô tả tình huống bằng tiếng Việt.
- Phân loại pin nguy cấp theo ngưỡng đã định.
- Tạo bản nháp hướng dẫn có `[DRAFT_ONLY]`.
- Tạo lệnh `dispatch_mobile_charger` cho tình huống nguy hiểm.
- Cho điều phối viên xem, chỉnh sửa và phê duyệt.
- Ghi log đầu vào, đề xuất, quyết định và thời gian xử lý.

### Ngoài phạm vi

- Tự động gửi tin cho tài xế.
- Tự điều xe hoặc đặt trạm sạc mà không có phê duyệt.
- Thay thế quyết định của điều phối viên.
- Mở rộng sang cứu hộ tai nạn hoặc chẩn đoán lỗi kỹ thuật của xe.

## 12. Kết luận và quyết định

Nhóm đề xuất quyết định **GO có điều kiện cho pilot nội bộ**. Bài toán có nhu cầu rõ ràng, ranh giới an toàn có thể diễn đạt và kiểm thử, đồng thời LLM mang lại giá trị ở khâu hiểu yêu cầu và tạo bản nháp. Trước khi triển khai thực tế, nhóm cần xác thực baseline, hoàn thiện tích hợp dữ liệu thời gian thực, kiểm thử trên nhiều tình huống và duy trì quyền phê duyệt cuối cùng cho điều phối viên.
