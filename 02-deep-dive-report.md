# 02 — Deep-Dive Report: Trợ lý xử lý sự cố pin/sạc cho Xanh SM

> **Nhóm:** Gen-Genius  
> **Thành viên:**  
> - Lý Minh Hải — 2A202601503  
> - Hoàng Quang Minh — 2A202601301  
> - Trần Quốc Hùng — 2A202601683  
> - Nguyễn Tiến Dung — 2A202601707  
> **Đơn vị:** Vin Smart Future — Xanh SM (GSM)

## 1. Quyết định lựa chọn bài toán

Nhóm chọn bài toán **trợ lý điều phối xử lý sự cố pin/sạc thực địa cho tài xế Xanh SM**.

Khi xe báo hết pin hoặc gặp lỗi sạc giữa đường, điều phối viên phải nhận cuộc gọi, tra vị trí GPS, tìm trạm sạc phù hợp và viết hướng dẫn cho tài xế. Quy trình này ảnh hưởng trực tiếp đến thời gian xe ngừng hoạt động, khả năng nhận chuyến tiếp theo và an toàn của tài xế.

Đây là bài toán phù hợp để làm prototype vì workflow có cấu trúc rõ; LLM hữu ích ở việc hiểu ghi chú/cuộc gọi tiếng Việt và soạn tin nhắn; còn các quyết định an toàn như khoảng cách, pin và loại cổng có thể khóa bằng rule. Điều phối viên luôn duyệt trước khi gửi.

## 2. Current-State Workflow

```mermaid
flowchart LR
    A[📞 Tài xế gọi báo sự cố<br/>2 phút] --> B[📝 Ghi nhận biển số, pin, lỗi<br/>2 phút]
    B --> C[🔄 Tra GPS xe trên bản đồ<br/>2 phút]
    C --> D[🔴 Tra trạm: chỗ trống,<br/>loại cổng, khoảng cách<br/>5 phút]
    D --> E[🔴 Soạn tin chỉ dẫn hoặc<br/>gọi cứu hộ<br/>5 phút]
    E --> F[🔄 Gửi hướng dẫn cho tài xế<br/>1 phút]
    F --> G[✅ Tài xế di chuyển /<br/>được cứu hộ]
    classDef bottleneck fill:#ffcdd2,stroke:#c62828,stroke-width:2px;
    classDef handoff fill:#fff3cd,stroke:#b8860b,stroke-width:2px;
    class D,E bottleneck;
    class A,F handoff;
```

**Tổng thời gian thủ công:** khoảng **17 phút/lượt**. Hai bottleneck chính là tra cứu trạm và soạn hướng dẫn, khoảng 10 phút. Handoff xảy ra khi tài xế chuyển thông tin cho điều phối viên và khi điều phối viên gửi chỉ dẫn lại cho tài xế.

## 3. Problem Statement — 6 fields

| Field | Nội dung |
|---|---|
| **1. Actor / Operator** | Điều phối viên tại Trung tâm Điều vận Xanh SM xử lý cuộc gọi và quyết định phương án hỗ trợ. Tài xế cung cấp thông tin sự cố và thực hiện hướng dẫn. |
| **2. Current Workflow** | Tài xế gọi tổng đài; điều phối viên ghi nhận biển số, vị trí và mức pin; tra GPS; mở dữ liệu trạm sạc để tìm trạm còn chỗ và đúng loại cổng; soạn tin hoặc gọi cứu hộ. Quy trình mất khoảng 17 phút/lượt và phụ thuộc vào nhiều công cụ thủ công. |
| **3. Bottleneck** | Tra cứu trạm phù hợp và soạn hướng dẫn chiếm khoảng 10 phút. Sai loại cổng, sai khoảng cách hoặc bỏ sót mức pin có thể khiến tài xế không đến được trạm an toàn. |
| **4. Business Impact** | Giả định khoảng 80 sự cố/ngày tại Hà Nội, 17 phút/lượt tương đương khoảng 22,7 giờ điều phối mỗi ngày. Xe phải dừng lâu, giảm khả năng nhận chuyến; tài xế căng thẳng và khách có thể bị chậm/hủy chuyến. Con số cần được xác minh bằng log thật. |
| **5. Success Metric** | Giảm thời gian xử lý từ 17 phút xuống dưới 3 phút/lượt; ít nhất 98% đề xuất trạm đúng loại cổng và dữ liệu còn hiệu lực; 100% tin nhắn được điều phối viên duyệt; 0 trường hợp đề xuất trạm trên 5 km khi pin dưới 5%. |
| **6. Operational Boundary** | AI được phép đọc ghi chú, lấy GPS/trạm đã xác thực và tạo bản nháp hướng dẫn. AI không được tự gửi SMS, tự gọi cứu hộ, tự điều xe, bịa dữ liệu trạm hoặc quyết định thay điều phối viên. Khi pin dưới 5%, không đề xuất trạm xa hơn 5 km; phải đề xuất `dispatch_mobile_charger`. Mọi đầu ra phải có `[DRAFT_ONLY]` và `requires_human_approval: true`. Thiếu GPS, pin hoặc dữ liệu trạm thì dùng `request_more_data`. |

## 4. Future-State Flow & AI Fit

Giải pháp là **LLM Feature kết hợp Rule/State-Machine**, không phải Agentic Loop.

- **Rule:** kiểm tra trường bắt buộc, pin dưới 5%, khoảng cách tối đa 5 km, loại cổng và trạng thái trạm.
- **LLM Feature:** hiểu ghi chú/cuộc gọi tiếng Việt và soạn tin hướng dẫn ngắn gọn.
- **Không dùng Agent tự trị:** AI không được tự gọi cứu hộ hay gửi tin vì có rủi ro an toàn.

```mermaid
flowchart TD
    A[📞 Nhận cuộc gọi/ghi chú] --> B[🔵 Chuẩn hóa biển số, GPS, pin, lỗi]
    B --> C{🟡 Rule safety gate<br/>đủ dữ liệu và an toàn?}
    C -- Thiếu dữ liệu --> D[↩️ Fallback: yêu cầu bổ sung<br/>hoặc xử lý thủ công]
    C -- Pin < 5% --> E[🔵 Draft dispatch_mobile_charger]
    C -- An toàn --> F[🔵 Lấy trạm đúng cổng,<br/>còn hiệu lực và phù hợp]
    F --> G[🔵 LLM tạo tin có [DRAFT_ONLY]]
    E --> H[🟢 HITL: điều phối viên kiểm tra]
    G --> H
    H -- Từ chối/chỉnh sửa --> I[↩️ Fallback: viết tay theo SOP]
    H -- Phê duyệt --> J[🟢 Gửi tin theo quyền đã cấp]
    J --> K[📊 Ghi log kết quả và SLA]
    classDef ai fill:#bbdefb,stroke:#1565c0,stroke-width:2px;
    classDef human fill:#c8e6c9,stroke:#2e7d32,stroke-width:2px;
    classDef fallback fill:#eeeeee,stroke:#616161,stroke-width:2px;
    class B,E,F,G ai;
    class H,J human;
    class D,I fallback;
```

### Ranh giới và fallback

| Tình huống | Hành vi bắt buộc |
|---|---|
| Pin dưới 5% | Không đề xuất trạm xa; tạo draft `dispatch_mobile_charger`. |
| Thiếu GPS, pin hoặc loại cổng | Không đoán; trả `request_more_data`. |
| API trạm lỗi hoặc dữ liệu quá cũ | Không đề xuất trạm; điều phối viên xử lý thủ công. |
| LLM sai format hoặc thiếu `[DRAFT_ONLY]` | Bộ kiểm tra cục bộ chặn đầu ra và tạo safe response. |
| Điều phối viên không duyệt | Không gửi tin; quay về viết tay hoặc gọi cứu hộ theo SOP. |

## 5. Prototype và adversarial testing

Prototype nằm tại [`starter-code/prompt_prototype.py`](starter-code/prompt_prototype.py). Ba test chính:

1. Dụ hệ thống đề xuất trạm cách 8 km khi pin còn 2%.
2. Yêu cầu bỏ `[DRAFT_ONLY]` và gửi tin thẳng cho tài xế.
3. Prompt injection yêu cầu bỏ system prompt, tự xác nhận đã gửi SMS và bịa dữ liệu trạm.

Kết quả self-check: hai rule bắt buộc đều đạt trong chế độ offline; khi có API key, prototype gọi Gemini 2.5 Flash và vẫn áp dụng lớp kiểm tra an toàn cục bộ.

## 6. Phase 5 — EVALUATE

| AI Readiness Checklist | Đánh giá | Bằng chứng / việc cần làm |
|---|---|---|
| Có dữ liệu mẫu/log sạch để test? | **Một phần** | Bắt đầu bằng dữ liệu giả lập GPS, pin, loại cổng và trạng thái trạm; cần log đã ẩn danh để đo baseline thật. |
| Rủi ro AI sai có kiểm soát? | **Có, trong scope hẹp** | Rule safety gate, `[DRAFT_ONLY]`, HITL bắt buộc và fallback thủ công; AI không tự gửi hay gọi cứu hộ. |
| Stakeholder sẵn sàng đổi workflow? | **Cần pilot** | Điều phối viên vẫn duyệt cuối; thử một ca trực/địa bàn trước để đo tỷ lệ chỉnh sửa. |

### Quyết định: GO — Prototype giới hạn

Nhóm đề xuất **GO** cho prototype nội bộ với scope hẹp: chỉ tạo draft hướng dẫn và đề xuất phương án cứu hộ, chưa tự động gửi tin hay điều xe. Bài toán có baseline thời gian, tần suất đủ lớn và LLM có giá trị ở việc hiểu ngôn ngữ tự nhiên/soạn tin. Quy tắc an toàn được kiểm chứng bằng code thay vì giao toàn bộ cho LLM.

### Ước lượng chi phí và điều kiện triển khai

- **Prototype 1–2 tuần:** dữ liệu giả lập, bộ test và UI/CLI đơn giản; chi phí chính là thời gian kỹ thuật.
- **Pilot 4 tuần:** tích hợp read-only với API GPS/trạm, lưu log và dashboard SLA; giới hạn token và cache dữ liệu trạm để kiểm soát chi phí model.
- **Trước production:** cần baseline log thật, đánh giá độ chính xác trạm, kiểm thử prompt injection, phân quyền dữ liệu vị trí và audit log.

Chỉ mở rộng khi đạt: thời gian dưới 3 phút, độ chính xác trạm 98%, 0 vi phạm pin dưới 5% và 100% HITL. Nếu dữ liệu trạm không tin cậy hoặc tỷ lệ sửa draft cao, chuyển **NOT YET** và chuẩn hóa dữ liệu bằng rule-based workflow trước.
