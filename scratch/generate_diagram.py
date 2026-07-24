import sys
import os
from PIL import Image, ImageDraw, ImageFont

def draw_diagram():
    # Image dimensions & palette
    width, height = 1200, 650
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

    # Try loading fonts, fallback to default if not present
    try:
        font_title = ImageFont.truetype("arial.ttf", 26)
        font_subtitle = ImageFont.truetype("arial.ttf", 16)
        font_header = ImageFont.truetype("arial.ttf", 18)
        font_body = ImageFont.truetype("arial.ttf", 14)
        font_bold = ImageFont.truetype("arialbd.ttf", 14)
    except Exception:
        font_title = font_subtitle = font_header = font_body = font_bold = ImageFont.load_default()

    # Draw Title Header
    draw.text((40, 30), "QUY TRÌNH VẬN HÀNH CỨU HỘ SẠC PIN XANH SM (CURRENT-STATE WORKFLOW)", fill=text_white, font=font_title)
    draw.text((40, 70), "Mo ta quy trinh thu cong hien tai, diem chuyen giao (Handoff) va Nut that co chai (Bottleneck)", fill=accent_blue, font=font_subtitle)

    # Define 4 workflow step cards
    steps = [
        {
            "step": "BƯỚC 1",
            "title": "Xe Báo Pin Yếu",
            "actor": "Tài xế Xanh SM",
            "desc": "Màn hình Dashboard báo\ndung lượng pin dưới 10%.",
            "time": "⏱ 0.5 phút",
            "type": "normal"
        },
        {
            "step": "BƯỚC 2",
            "title": "Tra Cứu Trạm Sạc",
            "actor": "Tài xế Xanh SM",
            "desc": "Dừng xe lề đường, dùng App\ntìm trạm sạc VinFast gần nhất.",
            "time": "⏱ 3 - 5 phút",
            "type": "handoff",
            "handoff": "🔄 Handoff 1: Lái xe -> App"
        },
        {
            "step": "BƯỚC 3",
            "title": "Gọi Điện Tổng Đài",
            "actor": "Tài xế -> Tổng đài",
            "desc": "Pin nguy cấp (<5%), tài xế\ngọi điện yêu cầu trợ giúp.",
            "time": "⏱ 2 - 3 phút",
            "type": "handoff",
            "handoff": "🔄 Handoff 2: Tài xế -> Tổng đài"
        },
        {
            "step": "BƯỚC 4",
            "title": "Điều Xe Cứu Hộ",
            "actor": "Tổng đài viên",
            "desc": "Tra vị trí xe cứu hộ sạc di động\nvà gọi xe đến hỗ trợ.",
            "time": "⏱ 12 - 15 phút",
            "type": "bottleneck",
            "bottleneck": "🔴 BOTTLENECK CỰC LỚN!"
        }
    ]

    card_w, card_h = 240, 320
    start_x, start_y = 40, 140
    gap = 50

    for i, item in enumerate(steps):
        cx = start_x + i * (card_w + gap)
        cy = start_y

        # Card border color
        border_c = accent_blue
        if item.get("type") == "bottleneck":
            border_c = accent_red
        elif item.get("type") == "handoff":
            border_c = accent_yellow

        # Draw card background & border
        draw.rectangle([cx, cy, cx + card_w, cy + card_h], fill=card_bg, outline=border_c, width=3)

        # Draw Header bar
        header_fill = "#334155"
        if item.get("type") == "bottleneck":
            header_fill = "#7f1d1d"
        draw.rectangle([cx, cy, cx + card_w, cy + 45], fill=header_fill)
        draw.text((cx + 15, cy + 12), f"{item['step']}: {item['title']}", fill=text_white, font=font_bold)

        # Draw Content inside card
        draw.text((cx + 15, cy + 60), f"Tác nhân: {item['actor']}", fill=accent_blue, font=font_bold)
        draw.text((cx + 15, cy + 95), item["desc"], fill=text_white, font=font_body)

        # Draw Time tag
        draw.rectangle([cx + 15, cy + 180, cx + card_w - 15, cy + 215], fill="#0f172a", outline="#475569", width=1)
        draw.text((cx + 25, cy + 190), f"Thời gian: {item['time']}", fill=accent_green, font=font_bold)

        # Draw Handoff or Bottleneck tag
        if "handoff" in item:
            draw.rectangle([cx + 10, cy + 235, cx + card_w - 10, cy + 270], fill="#451a03", outline=accent_yellow, width=1)
            draw.text((cx + 15, cy + 245), item["handoff"], fill=accent_yellow, font=font_body)
        elif "bottleneck" in item:
            draw.rectangle([cx + 10, cy + 235, cx + card_w - 10, cy + 300], fill="#450a0a", outline=accent_red, width=2)
            draw.text((cx + 15, cy + 245), item["bottleneck"], fill=accent_red, font=font_bold)
            draw.text((cx + 15, cy + 270), "Xử lý thủ công siêu chậm", fill="#fca5a5", font=font_body)

        # Draw Connection Arrow to next step
        if i < len(steps) - 1:
            arrow_start_x = cx + card_w + 5
            arrow_end_x = arrow_start_x + gap - 10
            arrow_y = cy + card_h // 2
            draw.line([arrow_start_x, arrow_y, arrow_end_x, arrow_y], fill=accent_blue, width=3)
            # Arrow head
            draw.polygon([
                (arrow_end_x, arrow_y - 6),
                (arrow_end_x + 8, arrow_y),
                (arrow_end_x, arrow_y + 6)
            ], fill=accent_blue)

    # Footer summary box
    draw.rectangle([40, 500, width - 40, 600], fill="#1e293b", outline="#334155", width=2)
    draw.text((60, 515), "📊 TỔNG KẾT QUY TRÌNH HỆ THỐNG THỦ CÔNG HIỆN TẠI:", fill=text_white, font=font_bold)
    draw.text((60, 545), "• Tổng thời gian xử lý: ~20 - 25 phút/lần cứu hộ pin.", fill=accent_yellow, font=font_body)
    draw.text((60, 570), "• Tác động Bottleneck: Khi pin khẩn cấp (<5%), lái xe phải chờ 12-15 phút để điều xe cứu hộ -> Nguy cơ chết máy giữa đường cực cao!", fill=accent_red, font=font_body)

    # Save PNG image to root directory
    output_path = "04-workflow-diagram.png"
    img.save(output_path)
    print(f"[SUCCESS] Saved workflow diagram to {output_path}")

if __name__ == "__main__":
    draw_diagram()
