import sys
import os
from PIL import Image, ImageDraw, ImageFont

def draw_vinhomes_diagram():
    # Image dimensions & palette
    width, height = 1300, 750
    bg_color = "#0f172a"  # Dark blue slate background
    card_bg = "#1e293b"   # Dark card
    accent_blue = "#38bdf8"
    accent_red = "#f87171"
    accent_green = "#4ade80"
    accent_yellow = "#fbbf24"
    text_white = "#f8fafc"
    text_sub = "#94a3b8"

    img = Image.new("RGB", (width, height), bg_color)
    draw = ImageDraw.Draw(img)

    try:
        font_title = ImageFont.truetype("arial.ttf", 24)
        font_subtitle = ImageFont.truetype("arial.ttf", 15)
        font_bold = ImageFont.truetype("arialbd.ttf", 13)
        font_body = ImageFont.truetype("arial.ttf", 12)
    except Exception:
        font_title = font_subtitle = font_bold = font_body = ImageFont.load_default()

    # Title Header
    draw.text((40, 25), "QUY TRÌNH VẬN HÀNH PHÂN LOẠI & CHUYỂN YÊU CẦU CƯ DÂN VINHOMES (CURRENT-STATE)", fill=text_white, font=font_title)
    draw.text((40, 60), "Quy trinh thu cong 8 buoc hiện tại, các điểm chuyển giao (Handoff) và Nút thắt cổ chai (Bottleneck)", fill=accent_blue, font=font_subtitle)

    # 8 Steps layout (2 rows x 4 columns)
    steps_row1 = [
        {"step": "BƯỚC 1", "title": "Cư dân gửi yêu cầu", "actor": "Cư dân Vinhomes", "desc": "Gửi phản ánh/khiếu nại\ntrên App Vinhomes.", "time": "⏱ Tức thì", "type": "normal"},
        {"step": "BƯỚC 2", "title": "CSKH đọc nội dung", "actor": "Nhân viên CSKH", "desc": "Đọc nội dung văn bản\nvà hiểu vấn đề.", "time": "⏱ 1.5 - 2 phút", "type": "normal"},
        {"step": "BƯỚC 3", "title": "Hỏi lại thông tin", "actor": "CSKH -> Cư dân", "desc": "Liên hệ cư dân nếu\nthiếu chi tiết.", "time": "⏱ 2 - 5 phút", "type": "handoff", "handoff": "🔄 Handoff: CSKH <-> Cư dân"},
        {"step": "BƯỚC 4", "title": "Phân loại vấn đề", "actor": "Nhân viên CSKH", "desc": "Phân loại sự cố (Kỹ thuật,\nAn ninh, Vệ sinh...)", "time": "⏱ 1 - 2 phút", "type": "bottleneck", "bottleneck": "🔴 BOTTLENECK: Đọc văn bản\nkhông mẫu, dễ nhầm bộ phận"}
    ]

    steps_row2 = [
        {"step": "BƯỚC 5", "title": "Xác định ưu tiên", "actor": "Nhân viên CSKH", "desc": "Đánh giá mức ưu tiên\n(Thường/Khẩn cấp).", "time": "⏱ 0.5 phút", "type": "normal"},
        {"step": "BƯỚC 6", "title": "Chọn bộ phận", "actor": "CSKH -> Phòng ban", "desc": "Chọn phòng ban tiếp nhận\nchuyên trách.", "time": "⏱ 1 phút", "type": "handoff", "handoff": "🔄 Handoff: CSKH -> Chuyên trách"},
        {"step": "BƯỚC 7", "title": "Soạn phản hồi", "actor": "Nhân viên CSKH", "desc": "Soạn bản thảo văn bản\ntrả lời cư dân.", "time": "⏱ 2 phút", "type": "normal"},
        {"step": "BƯỚC 8", "title": "Chuyển phiếu", "actor": "Nhân viên CSKH", "desc": "Chuyển ticket lên hệ\nthống Ticket System.", "time": "⏱ 0.5 phút", "type": "normal"}
    ]

    card_w, card_h = 260, 220
    start_x, start_y_r1, start_y_r2 = 40, 110, 390
    gap_x = 55

    # Draw Row 1
    for i, item in enumerate(steps_row1):
        cx = start_x + i * (card_w + gap_x)
        cy = start_y_r1

        border_c = accent_blue
        if item.get("type") == "bottleneck":
            border_c = accent_red
        elif item.get("type") == "handoff":
            border_c = accent_yellow

        draw.rectangle([cx, cy, cx + card_w, cy + card_h], fill=card_bg, outline=border_c, width=2)
        
        header_fill = "#334155"
        if item.get("type") == "bottleneck":
            header_fill = "#7f1d1d"
        draw.rectangle([cx, cy, cx + card_w, cy + 35], fill=header_fill)
        draw.text((cx + 10, cy + 10), f"{item['step']}: {item['title']}", fill=text_white, font=font_bold)

        draw.text((cx + 10, cy + 45), f"Tác nhân: {item['actor']}", fill=accent_blue, font=font_bold)
        draw.text((cx + 10, cy + 70), item["desc"], fill=text_white, font=font_body)
        draw.text((cx + 10, cy + 115), item["time"], fill=accent_green, font=font_bold)

        if "handoff" in item:
            draw.rectangle([cx + 5, cy + 145, cx + card_w - 5, cy + 175], fill="#451a03", outline=accent_yellow, width=1)
            draw.text((cx + 10, cy + 152), item["handoff"], fill=accent_yellow, font=font_body)
        elif "bottleneck" in item:
            draw.rectangle([cx + 5, cy + 140, cx + card_w - 5, cy + 210], fill="#450a0a", outline=accent_red, width=1)
            draw.text((cx + 10, cy + 145), item["bottleneck"], fill=accent_red, font=font_body)

        # Connection arrow (Row 1 right arrow)
        if i < len(steps_row1) - 1:
            ax = cx + card_w + 5
            ay = cy + card_h // 2
            draw.line([ax, ay, ax + gap_x - 10, ay], fill=accent_blue, width=2)
            draw.polygon([(ax + gap_x - 10, ay - 4), (ax + gap_x - 2, ay), (ax + gap_x - 10, ay + 4)], fill=accent_blue)

    # Down arrow from Step 4 (end of row 1) to Step 5 (start of row 2)
    draw.line([start_x + 3 * (card_w + gap_x) + card_w // 2, start_y_r1 + card_h + 5, start_x + 3 * (card_w + gap_x) + card_w // 2, start_y_r2 - 10], fill=accent_blue, width=2)

    # Draw Row 2
    for i, item in enumerate(steps_row2):
        # Reverse display direction for flow continuation or left-to-right
        cx = start_x + i * (card_w + gap_x)
        cy = start_y_r2

        border_c = accent_blue
        if item.get("type") == "handoff":
            border_c = accent_yellow

        draw.rectangle([cx, cy, cx + card_w, cy + card_h], fill=card_bg, outline=border_c, width=2)
        
        draw.rectangle([cx, cy, cx + card_w, cy + 35], fill="#334155")
        draw.text((cx + 10, cy + 10), f"{item['step']}: {item['title']}", fill=text_white, font=font_bold)

        draw.text((cx + 10, cy + 45), f"Tác nhân: {item['actor']}", fill=accent_blue, font=font_bold)
        draw.text((cx + 10, cy + 70), item["desc"], fill=text_white, font=font_body)
        draw.text((cx + 10, cy + 115), item["time"], fill=accent_green, font=font_bold)

        if "handoff" in item:
            draw.rectangle([cx + 5, cy + 145, cx + card_w - 5, cy + 175], fill="#451a03", outline=accent_yellow, width=1)
            draw.text((cx + 10, cy + 152), item["handoff"], fill=accent_yellow, font=font_body)

        if i < len(steps_row2) - 1:
            ax = cx + card_w + 5
            ay = cy + card_h // 2
            draw.line([ax, ay, ax + gap_x - 10, ay], fill=accent_blue, width=2)
            draw.polygon([(ax + gap_x - 10, ay - 4), (ax + gap_x - 2, ay), (ax + gap_x - 10, ay + 4)], fill=accent_blue)

    # Summary box
    draw.rectangle([40, 640, width - 40, 720], fill="#1e293b", outline="#334155", width=2)
    draw.text((60, 650), "📊 TỔNG KẾT QUY TRÌNH HỆ THỐNG PHÂN LOẠI CƯ DÂN VINHOMES (THỦ CÔNG):", fill=text_white, font=font_bold)
    draw.text((60, 675), "• Tổng thời gian phân loại và chuyển phiếu: Giả định 5 - 8 phút cho mỗi yêu cầu.", fill=accent_yellow, font=font_body)
    draw.text((60, 695), "• Điểm nghẽn Bottleneck chính: Bước 4 đọc phân loại thủ công vì nội dung cư dân viết không theo mẫu, thiếu thông tin và dễ bị chuyển nhầm bộ phận.", fill=accent_red, font=font_body)

    output_path = "04-workflow-diagram.png"
    img.save(output_path)
    print(f"[SUCCESS] Generated Vinhomes workflow diagram to {output_path}")

if __name__ == "__main__":
    draw_vinhomes_diagram()
