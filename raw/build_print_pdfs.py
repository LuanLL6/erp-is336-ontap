# -*- coding: utf-8 -*-
"""
Build 5 print-ready A4 PDFs for ERP (IS336.R12 - UIT) using pure Python + Chrome Headless.
- Clean Markdown -> HTML converter (GFM tables, nested lists, checklists, blockquotes, bold/italic/code, clean math)
- Replaces all 11 Mermaid diagrams with crisp vector inline SVGs (including true BPMN Swimlanes & XOR/OR/AND gateways)
- Outputs strictly 5 PDFs into d:\ERP\Ôn tập\04_TAI_LIEU_IN_AN_PDF\
"""

import html
import json
import os
import re
import subprocess
import tempfile

BASE_DIR = r"d:\ERP\Ôn tập"
OUT_DIR = os.path.join(BASE_DIR, "04_TAI_LIEU_IN_AN_PDF")
CHROME_CANDIDATES = [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
]
CHROME = next((p for p in CHROME_CANDIDATES if os.path.exists(p)), None)
if not CHROME:
    raise RuntimeError("Neither Chrome nor Edge executable found!")


# ---------------------------------------------------------------------------
# 1. CRISP VECTOR SVGs FOR ALL 11 DIAGRAMS
# ---------------------------------------------------------------------------
SVG_DEFS = """
<defs>
  <marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">
    <path d="M 0 1 L 10 5 L 0 9 z" fill="#0f3d6e"/>
  </marker>
  <marker id="arrDash" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto-start-reverse">
    <path d="M 0 1 L 10 5 L 0 9 z" fill="#475569"/>
  </marker>
  <marker id="arrOpen" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
    <path d="M 0 1 L 9 5 L 0 9" fill="none" stroke="#334155" stroke-width="1.5"/>
  </marker>
</defs>
"""

def svg_wrap(w, h, body, caption=""):
    cap = f'<div class="svg-caption">{html.escape(caption)}</div>' if caption else ""
    return (
        f'<div class="svg-box">'
        f'<svg viewBox="0 0 {w} {h}" width="100%" xmlns="http://www.w3.org/2000/svg" '
        f'style="font-family:Segoe UI,Arial,sans-serif;">{SVG_DEFS}{body}</svg>'
        f'{cap}</div>'
    )


def box(x, y, w, h, lines, fill="#f1f5f9", stroke="#0f3d6e", title_color="#0f3d6e", r=6, fs=9.5, lh=12.5, bold_first=True):
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" ry="{r}" fill="{fill}" stroke="{stroke}" stroke-width="1.3"/>']
    total_h = len(lines) * lh
    sy = y + (h - total_h) / 2 + fs - 1
    for i, ln in enumerate(lines):
        fw = "700" if (bold_first and i == 0) else "400"
        col = title_color if (bold_first and i == 0) else "#1e293b"
        out.append(
            f'<text x="{x + w/2:.1f}" y="{sy + i*lh:.1f}" text-anchor="middle" '
            f'font-size="{fs}" font-weight="{fw}" fill="{col}">{html.escape(ln)}</text>'
        )
    return "".join(out)


def arrow(x1, y1, x2, y2, dashed=False, label="", lx=None, ly=None, bidir=False, color="#0f3d6e"):
    dash = ' stroke-dasharray="4,3"' if dashed else ""
    ms = ' marker-start="url(#arr)"' if bidir else ""
    me = ' marker-end="url(#arrOpen)"' if dashed else ' marker-end="url(#arr)"'
    sc = "#475569" if dashed else color
    s = f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{sc}" stroke-width="1.3"{dash}{ms}{me}/>'
    if label:
        tx = lx if lx is not None else (x1 + x2) / 2
        ty = ly if ly is not None else (y1 + y2) / 2 - 4
        s += f'<text x="{tx:.1f}" y="{ty:.1f}" text-anchor="middle" font-size="8.3" font-weight="600" fill="#334155">{html.escape(label)}</text>'
    return s


def poly_arrow(pts, dashed=False, label="", lx=0, ly=0):
    d = " ".join(f"{'M' if i==0 else 'L'} {x} {y}" for i, (x, y) in enumerate(pts))
    dash = ' stroke-dasharray="4,3"' if dashed else ""
    me = ' marker-end="url(#arrOpen)"' if dashed else ' marker-end="url(#arr)"'
    sc = "#475569" if dashed else "#0f3d6e"
    s = f'<path d="{d}" fill="none" stroke="{sc}" stroke-width="1.3"{dash}{me}/>'
    if label:
        # Small white halo pill behind text
        tw = max(24, len(label) * 4.5 + 8)
        s += f'<rect x="{lx - tw/2:.1f}" y="{ly - 8.5:.1f}" width="{tw:.1f}" height="12" rx="3" fill="#ffffff" opacity="0.92"/>'
        s += f'<text x="{lx:.1f}" y="{ly:.1f}" text-anchor="middle" font-size="8.2" font-weight="700" fill="#0f3d6e">{html.escape(label)}</text>'
    return s


def bpmn_event(cx, cy, r=14, kind="start", lines=None):
    sw = "1.5" if kind == "start" else ("3.2" if kind == "end" else "1.4")
    fill = "#dcfce7" if kind == "start" else ("#fee2e2" if kind == "end" else "#fef9c3")
    stroke = "#166534" if kind == "start" else ("#991b1b" if kind == "end" else "#854d0e")
    out = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
    if kind == "inter":
        out += f'<circle cx="{cx}" cy="{cy}" r="{r-3}" fill="none" stroke="{stroke}" stroke-width="1.2"/>'
    if lines:
        for i, ln in enumerate(lines):
            out += f'<text x="{cx}" y="{cy + r + 10.5 + i*10:.1f}" text-anchor="middle" font-size="8" font-weight="600" fill="#1e293b">{html.escape(ln)}</text>'
    return out


def bpmn_gw(cx, cy, s=19, kind="xor", label=""):
    pts = f"{cx},{cy-s} {cx+s},{cy} {cx},{cy+s} {cx-s},{cy}"
    out = f'<polygon points="{pts}" fill="#fef3c7" stroke="#b45309" stroke-width="1.5"/>'
    if kind == "xor":
        out += f'<text x="{cx}" y="{cy+5}" text-anchor="middle" font-size="14" font-weight="800" fill="#92400e">×</text>'
    elif kind == "and":
        out += f'<text x="{cx}" y="{cy+5}" text-anchor="middle" font-size="15" font-weight="800" fill="#92400e">+</text>'
    elif kind == "or":
        out += f'<circle cx="{cx}" cy="{cy}" r="7.5" fill="none" stroke="#92400e" stroke-width="2.4"/>'
    if label:
        lines = label.split("\n")
        for i, ln in enumerate(lines):
            out += f'<text x="{cx}" y="{cy + s + 10.5 + i*9.5:.1f}" text-anchor="middle" font-size="7.7" font-weight="700" fill="#78350f">{html.escape(ln)}</text>'
    return out


def swimlane(x, y, w, h, title, bg="#f8fafc", header_bg="#e2e8f0"):
    return (
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{bg}" stroke="#64748b" stroke-width="1.1"/>'
        f'<rect x="{x}" y="{y}" width="30" height="{h}" fill="{header_bg}" stroke="#64748b" stroke-width="1.1"/>'
        f'<text transform="translate({x+19},{y+h/2}) rotate(-90)" text-anchor="middle" '
        f'font-size="8.6" font-weight="700" fill="#0f3d6e">{html.escape(title)}</text>'
    )


def build_svgs():
    svgs = {}

    # 1. ERP Evolution (01_Nen_tang Block 1)
    body = []
    items = [
        ("1960s", ["IC / Reorder Point", "(Quản lý tồn kho)"], "#f1f5f9"),
        ("1970s", ["MRP", "(Material Requirements", "Planning)"], "#e0f2fe"),
        ("1980s", ["MRP II", "(Manufacturing", "Resource Planning)"], "#dbeafe"),
        ("1990s", ["ERP", "(Enterprise Resource", "Planning)"], "#c7d2fe"),
        ("2000s – Nay", ["ERP II / Cloud ERP", "(AI, BI, IoT, Mobile,", "SCM, CRM)"], "#e0e7ff"),
    ]
    bw, gap, y0, bh = 128, 22, 18, 72
    for i, (yr, lns, fl) in enumerate(items):
        x = 10 + i * (bw + gap)
        body.append(box(x, y0, bw, bh, [yr] + lns, fill=fl, fs=9.0, lh=12.5))
        if i < len(items) - 1:
            body.append(arrow(x + bw, y0 + bh / 2, x + bw + gap, y0 + bh / 2))
    svgs["01_evol"] = svg_wrap(748, 108, "".join(body), "Hình 1.1: Tiến trình phát triển từ IC/MRP đến ERP II / Cloud ERP hiện đại")

    # 2. 3-Tier Architecture (01_Nen_tang Block 2)
    b = [
        box(70, 12, 540, 56, [
            "Lớp 1: PRESENTATION LAYER (Lớp Giao diện / Client)",
            "SAP GUI • Fiori • Trình duyệt web Odoo",
            "Thu nhận thao tác người dùng và hiển thị kết quả nghiệp vụ"
        ], fill="#e0f2fe", fs=9.6, lh=14),
        arrow(340, 68, 340, 96, bidir=True),
        box(70, 96, 540, 58, [
            "Lớp 2: APPLICATION LAYER (Lớp Ứng dụng / Logic nghiệp vụ)",
            "Application Servers",
            "Xử lý quy tắc nghiệp vụ, tính toán, kiểm tra quyền hạn & điều phối giao dịch"
        ], fill="#dbeafe", fs=9.6, lh=14),
        arrow(340, 154, 340, 182, bidir=True),
        box(70, 182, 540, 56, [
            "Lớp 3: DATABASE LAYER (Lớp Cơ sở dữ liệu tập trung)",
            "SAP HANA • PostgreSQL • Oracle",
            "Lưu trữ duy nhất toàn bộ Org Data, Master Data và Transaction Data"
        ], fill="#e2e8f0", fs=9.6, lh=14),
    ]
    svgs["01_3tier"] = svg_wrap(680, 250, "".join(b), "Hình 1.2: Kiến trúc 3 lớp (3-Tier Client–Server) của hệ thống ERP")

    # 3. SAP Org Hierarchy (01_Nen_tang Block 3)
    b = [
        box(185, 10, 330, 50, [
            "1. CLIENT (Khách hàng / Tập đoàn)",
            "Cấp cao nhất SAP • Độc lập về Master Data (VD: GBI)"
        ], fill="#dbeafe", fs=9.4, lh=14),
        poly_arrow([(350, 60), (350, 72), (245, 72), (245, 84)]),
        poly_arrow([(350, 60), (350, 72), (555, 72), (555, 84)]),
        box(75, 84, 340, 52, [
            "2. COMPANY CODE (Công ty thành viên)",
            "Đơn vị pháp lý độc lập lập BCTC (VD: US00, DE00)"
        ], fill="#e0f2fe", fs=9.3, lh=14),
        box(460, 84, 190, 52, ["Company Code khác", "(VD: VN00 - Việt Nam)"], fill="#f8fafc", stroke="#64748b", title_color="#334155", fs=9.0, lh=13.5),
        poly_arrow([(245, 136), (245, 150), (205, 150), (205, 162)]),
        poly_arrow([(245, 136), (245, 150), (495, 150), (495, 162)]),
        box(35, 162, 340, 52, [
            "3. PLANT (Nhà máy / Chi nhánh)",
            "Nơi SX, phân phối & định giá kho (VD: DL00, MI00)"
        ], fill="#fef9c3", stroke="#b45309", title_color="#92400e", fs=9.3, lh=14),
        box(410, 162, 175, 52, ["Plant khác", "(chỉ thuộc 1 Company Code!)"], fill="#f8fafc", stroke="#64748b", title_color="#334155", fs=8.8, lh=13.5),
        poly_arrow([(205, 214), (205, 227), (195, 227), (195, 238)]),
        poly_arrow([(205, 214), (205, 227), (490, 227), (490, 238)]),
        box(25, 238, 340, 50, [
            "4. STORAGE LOCATION (Vị trí kho vật lý)",
            "Lưu trữ trong Plant (VD: RM00 Kho NVL, FG00 Kho TP)"
        ], fill="#dcfce7", stroke="#166534", title_color="#166534", fs=9.2, lh=13.5),
        box(400, 238, 180, 50, ["Storage Location khác", "(VD: MI00 / TG00)"], fill="#f8fafc", stroke="#64748b", title_color="#334155", fs=8.8, lh=13.5),
    ]
    svgs["01_saporg"] = svg_wrap(680, 298, "".join(b), "Hình 1.3: Cấu trúc tổ chức phân cấp trong SAP (Luật cứng: 1 Plant → duy nhất 1 Company Code)")

    # 4. Header vs Line Items (02_Du_lieu Block 1)
    b = [
        box(180, 10, 340, 36, ["CHỨNG TỪ GIAO DỊCH (VD: Sales Order #SO-2026-001)"], fill="#dbeafe", fs=9.6),
        poly_arrow([(350, 46), (350, 58), (170, 58), (170, 72)]),
        poly_arrow([(350, 46), (350, 58), (520, 58), (520, 72)]),
        box(18, 72, 304, 114, [
            "1. HEADER (Phần đầu — Thông tin chung)",
            "Áp dụng cho TOÀN BỘ chứng từ:",
            "• Số đơn hàng, Ngày lập chứng từ",
            "• Khách hàng (Sold-to / Ship-to)",
            "• Tổ chức bán hàng (Sales Org)",
            "• Điều khoản thanh toán, Tiền tệ, Tổng tiền"
        ], fill="#e0f2fe", fs=9.0, lh=14.5),
        box(340, 72, 342, 114, [
            "2. LINE ITEMS (Các dòng chi tiết)",
            "Áp dụng RIÊNG cho từng mặt hàng:",
            "• Dòng 10: Xe đạp DXTR1000 | SL: 5 | Giá: $3,000",
            "   Plant: DL00 | Ngày giao riêng",
            "• Dòng 20: Mũ bảo hiểm RHMT1000 | SL: 10 | Giá: $50",
            "   Plant: MI00 | Ngày giao riêng"
        ], fill="#fef9c3", stroke="#b45309", title_color="#92400e", fs=9.0, lh=14.5),
    ]
    svgs["02_doc"] = svg_wrap(700, 198, "".join(b), "Hình 2.1: Cấu trúc tách Header và Line Items trong chứng từ giao dịch ERP")

    # 5. P2P Process (03_Quy_trinh Block 1)
    p2p = [
        (["1. Yêu cầu mua", "(PR)", "Không kho / Không FI"], "#f1f5f9", "#475569", "#1e293b"),
        (["2. Chọn NCC &", "Đơn mua hàng (PO)", "Không kho / Không FI"], "#f1f5f9", "#475569", "#1e293b"),
        (["3. Nhập kho (GR)", "+Kho • Sinh FI", "Nợ 152/156 | Có GR/IR"], "#dcfce7", "#166534", "#166534"),
        (["4. Hóa đơn NCC", "3-WAY MATCH", "Nợ GR/IR,133 | Có 331"], "#fef3c7", "#b45309", "#92400e"),
        (["5. Thanh toán", "(Payment)", "Nợ 331 | Có 111/112"], "#dbeafe", "#0f3d6e", "#0f3d6e"),
    ]
    b = []
    bw, gap = 128, 22
    for i, (lns, fl, st, tc) in enumerate(p2p):
        x = 10 + i * (bw + gap)
        b.append(box(x, 14, bw, 68, lns, fill=fl, stroke=st, title_color=tc, fs=8.8, lh=13.5))
        if i < len(p2p) - 1:
            b.append(arrow(x + bw, 48, x + bw + gap, 48))
    svgs["03_p2p"] = svg_wrap(748, 96, "".join(b), "Hình 3.1: Quy trình Mua hàng (Procure-to-Pay) và điểm tác động Kho / Kế toán")

    # 6. O2C Process (03_Quy_trinh Block 2)
    o2c = [
        (["1. Inquiry /", "Quotation", "Không FI"], "#f1f5f9", "#475569", "#1e293b"),
        (["2. Sales Order", "(SO) • ATP &", "Tín dụng"], "#f1f5f9", "#475569", "#1e293b"),
        (["3. Picking &", "Packing", "(Soạn/đóng)"], "#f1f5f9", "#475569", "#1e293b"),
        (["4. Goods Issue", "−Kho • COGS", "Nợ 632/Có 155"], "#dcfce7", "#166534", "#166534"),
        (["5. Billing /", "Invoice (FI)", "Nợ 131/Có 511"], "#fef3c7", "#b45309", "#92400e"),
        (["6. Thu tiền", "(Payment)", "Nợ 112/Có 131"], "#dbeafe", "#0f3d6e", "#0f3d6e"),
    ]
    b = []
    bw, gap = 108, 16
    for i, (lns, fl, st, tc) in enumerate(o2c):
        x = 10 + i * (bw + gap)
        b.append(box(x, 14, bw, 68, lns, fill=fl, stroke=st, title_color=tc, fs=8.3, lh=13.5))
        if i < len(o2c) - 1:
            b.append(arrow(x + bw, 48, x + bw + gap, 48))
    svgs["03_o2c"] = svg_wrap(748, 96, "".join(b), "Hình 3.2: Quy trình Bán hàng (Order-to-Cash) và điểm tác động Kho / Kế toán")

    # 7. Production Process (03_Quy_trinh Block 3)
    pp = [
        (["1. Planned Order", "(từ MRP / SOP)"], "#f1f5f9", "#475569", "#1e293b"),
        (["2. Production", "Order (MO)", "Duyệt & Release"], "#e0f2fe", "#0f3d6e", "#0f3d6e"),
        (["3. Xuất NVL SX", "(GI NVL)", "Nợ 154 / Có 152"], "#dcfce7", "#166534", "#166534"),
        (["4. Confirmation", "Công đoạn", "(Work Center)"], "#fef3c7", "#b45309", "#92400e"),
        (["5. Nhập kho TP", "(GR TP)", "Nợ 155 / Có 154"], "#dcfce7", "#166534", "#166534"),
        (["6. Order", "Settlement", "Quyết toán CP"], "#dbeafe", "#0f3d6e", "#0f3d6e"),
    ]
    b = []
    for i, (lns, fl, st, tc) in enumerate(pp):
        x = 10 + i * (bw + gap)
        b.append(box(x, 14, bw, 68, lns, fill=fl, stroke=st, title_color=tc, fs=8.3, lh=13.5))
        if i < len(pp) - 1:
            b.append(arrow(x + bw, 48, x + bw + gap, 48))
    svgs["03_pp"] = svg_wrap(748, 96, "".join(b), "Hình 3.3: Quy trình Thực thi Sản xuất (Production Execution)")

    # 8. Case Study 1 BPMN O2C (03_Luyen_Case_Study Block 1)
    b = [
        swimlane(8, 8, 728, 66, "KHÁCH HÀNG", bg="#f8fafc", header_bg="#e2e8f0"),
        swimlane(8, 74, 728, 92, "BÁN HÀNG (SD)", bg="#ffffff", header_bg="#e0f2fe"),
        swimlane(8, 166, 728, 66, "KHO (WM)", bg="#f8fafc", header_bg="#dcfce7"),
        swimlane(8, 232, 728, 70, "KẾ TOÁN (FI)", bg="#ffffff", header_bg="#fef3c7"),
        # Events & Tasks
        bpmn_event(74, 41, 13, "start", ["Gửi yêu cầu"]),
        box(130, 96, 128, 46, ["Tạo Báo giá /", "Đơn bán hàng (SO)"], fill="#e0f2fe", fs=8.7, lh=12),
        bpmn_gw(316, 119, 19, "xor", "Đủ tồn & tín dụng?"),
        box(384, 83, 122, 38, ["Thông báo chờ /", "Tạo PR hoặc MO"], fill="#fee2e2", stroke="#991b1b", title_color="#991b1b", fs=8.2, lh=11),
        box(378, 178, 126, 42, ["Soạn hàng &", "Xuất kho (GI)"], fill="#dcfce7", stroke="#166534", title_color="#166534", fs=8.6, lh=12),
        box(470, 246, 112, 42, ["Xuất Hóa đơn", "(Billing / Invoice)"], fill="#fef3c7", stroke="#b45309", title_color="#92400e", fs=8.3, lh=12),
        box(506, 22, 98, 38, ["Thanh toán", "hóa đơn"], fill="#f1f5f9", stroke="#475569", title_color="#1e293b", fs=8.5, lh=11.5),
        box(602, 246, 92, 42, ["Ghi thu tiền", "& Xóa nợ AR"], fill="#dbeafe", fs=8.2, lh=12),
        bpmn_event(714, 267, 13, "end", ["Hoàn tất"]),
        # Flows
        poly_arrow([(87, 41), (194, 41), (194, 96)], dashed=True),
        arrow(258, 119, 297, 119),
        poly_arrow([(335, 102), (384, 102)], label="Không", lx=359, ly=97),
        poly_arrow([(316, 138), (316, 199), (378, 199)], label="Đủ hàng", lx=344, ly=194),
        poly_arrow([(441, 220), (441, 267), (470, 267)]),
        poly_arrow([(526, 246), (526, 60)], dashed=True),
        poly_arrow([(586, 60), (586, 200), (648, 200), (648, 246)], dashed=True),
        arrow(694, 267, 701, 267),
    ]
    svgs["cs_o2c"] = svg_wrap(744, 312, "".join(b), "Sơ đồ BPMN 1: Quy trình Bán hàng (Order-to-Cash) — Chuẩn Swimlanes (nét đứt = Message Flow)")

    # 9. Case Study 2 BPMN P2P 3-Way Match (03_Luyen_Case_Study Block 2)
    b = [
        swimlane(8, 8, 728, 74, "YÊU CẦU / KHO", bg="#f8fafc", header_bg="#dcfce7"),
        swimlane(8, 82, 728, 68, "MUA HÀNG (MM)", bg="#ffffff", header_bg="#e0f2fe"),
        swimlane(8, 150, 728, 96, "KẾ TOÁN (FI)", bg="#f8fafc", header_bg="#fef3c7"),
        bpmn_event(68, 45, 13, "start", ["Nhu cầu NVL"]),
        box(106, 24, 108, 42, ["Lập Đề xuất", "mua hàng (PR)"], fill="#dcfce7", stroke="#166534", title_color="#166534", fs=8.3, lh=12),
        box(178, 95, 108, 42, ["Duyệt PR &", "Chọn NCC"], fill="#e0f2fe", fs=8.3, lh=12),
        box(306, 95, 108, 42, ["Phát hành Đơn", "mua hàng (PO)"], fill="#e0f2fe", fs=8.3, lh=12),
        box(340, 24, 126, 42, ["Nhận hàng & Lập", "Phiếu nhập (GR)"], fill="#dcfce7", stroke="#166534", title_color="#166534", fs=8.3, lh=12),
        box(340, 174, 136, 48, ["Nhận Hóa đơn NCC &", "3-Way Match", "(PO = GR = Invoice)"], fill="#fef3c7", stroke="#b45309", title_color="#92400e", fs=8.0, lh=12),
        bpmn_gw(520, 198, 18, "xor", "Khớp?"),
        box(568, 158, 122, 34, ["Chặn thanh toán &", "Khiếu nại NCC"], fill="#fee2e2", stroke="#991b1b", title_color="#991b1b", fs=7.9, lh=11),
        box(568, 204, 118, 36, ["Ghi nhận AP &", "Thanh toán NCC"], fill="#dbeafe", fs=8.1, lh=11.5),
        bpmn_event(710, 222, 13, "end", ["Hoàn tất"]),
        arrow(81, 45, 106, 45),
        poly_arrow([(160, 66), (160, 116), (178, 116)]),
        arrow(286, 116, 306, 116),
        poly_arrow([(360, 95), (360, 66)]),
        poly_arrow([(403, 66), (403, 174)]),
        arrow(476, 198, 502, 198),
        poly_arrow([(538, 188), (552, 188), (552, 175), (568, 175)], label="Sai", lx=551, ly=171),
        poly_arrow([(538, 208), (552, 208), (552, 222), (568, 222)], label="Khớp", lx=551, ly=233),
        arrow(686, 222, 697, 222),
    ]
    svgs["cs_p2p"] = svg_wrap(744, 256, "".join(b), "Sơ đồ BPMN 2: Quy trình Mua hàng (Procure-to-Pay) tích hợp kiểm soát 3 bên (3-Way Match)")

    # 10. RetailMart BPMN (05_Du_Doan Block 1)
    b = [
        swimlane(8, 8, 732, 66, "KHÁCH HÀNG", bg="#f8fafc", header_bg="#e2e8f0"),
        swimlane(8, 74, 732, 106, "NV BÁN HÀNG", bg="#ffffff", header_bg="#e0f2fe"),
        swimlane(8, 180, 732, 112, "HỆ THỐNG ERP", bg="#f8fafc", header_bg="#dcfce7"),
        bpmn_event(70, 41, 13, "start", ["Đến cửa hàng"]),
        box(102, 92, 112, 42, ["Tra cứu SP &", "tồn kho trên ERP"], fill="#e0f2fe", fs=8.2, lh=12),
        bpmn_gw(258, 113, 18, "xor", "Còn tại CH?"),
        bpmn_gw(336, 113, 18, "xor", "CH khác còn?"),
        box(392, 82, 112, 34, ["Tư vấn điều chuyển", "/ Đặt giao online"], fill="#fef3c7", stroke="#b45309", title_color="#92400e", fs=7.8, lh=11),
        box(392, 132, 112, 34, ["Báo hết hàng &", "Ghi nhu cầu CRM"], fill="#fee2e2", stroke="#991b1b", title_color="#991b1b", fs=7.8, lh=11),
        box(528, 92, 100, 42, ["Chốt đơn bán &", "Thu tiền (POS)"], fill="#e0f2fe", fs=8.1, lh=12),
        box(528, 22, 100, 38, ["Thanh toán &", "Nhận hàng"], fill="#f1f5f9", stroke="#475569", title_color="#1e293b", fs=8.2, lh=11.5),
        box(280, 214, 128, 44, ["Trừ tồn kho real-time", "& đồng bộ website"], fill="#dcfce7", stroke="#166534", title_color="#166534", fs=8.1, lh=12),
        bpmn_gw(446, 236, 16, "and", "Song song"),
        box(492, 199, 122, 34, ["Ghi nhận Doanh thu", "& COGS (FI)"], fill="#dbeafe", fs=8.0, lh=11),
        box(492, 246, 122, 34, ["Cập nhật lịch sử", "hồ sơ KH (CRM)"], fill="#e0e7ff", stroke="#4338ca", title_color="#3730a3", fs=8.0, lh=11),
        bpmn_gw(652, 236, 16, "and", "Gộp"),
        bpmn_event(706, 236, 13, "end", ["Hoàn tất"]),
        # Flows
        poly_arrow([(83, 41), (158, 41), (158, 92)], dashed=True),
        arrow(214, 113, 240, 113),
        poly_arrow([(258, 131), (258, 174), (578, 174), (578, 134)], label="Còn", lx=416, ly=171),
        arrow(276, 113, 318, 113, label="Hết", ly=107),
        poly_arrow([(354, 102), (372, 102), (372, 99), (392, 99)], label="Có", lx=372, ly=93),
        poly_arrow([(354, 124), (372, 124), (372, 149), (392, 149)], label="Không", lx=372, ly=158),
        poly_arrow([(504, 99), (516, 99), (516, 113), (528, 113)]),
        poly_arrow([(504, 149), (690, 149), (690, 224)], label="", lx=0, ly=0),
        arrow(578, 92, 578, 60, dashed=True),
        poly_arrow([(628, 41), (666, 41), (666, 189), (344, 189), (344, 214)], dashed=True),
        arrow(408, 236, 430, 236),
        poly_arrow([(462, 228), (476, 228), (476, 216), (492, 216)]),
        poly_arrow([(462, 244), (476, 244), (476, 263), (492, 263)]),
        poly_arrow([(614, 216), (636, 216), (636, 228), (652, 228)]),
        poly_arrow([(614, 263), (636, 263), (636, 244), (652, 244)]),
        arrow(668, 236, 693, 236),
    ]
    svgs["pred_retailmart"] = svg_wrap(748, 304, "".join(b), "Sơ đồ BPMN 3: Case Study RetailMart — Tích hợp 20 cửa hàng, Online & ERP (XOR + AND + Message Flow)")

    # 11. BPMN 3 Gateways XOR / OR / AND (05_Du_Doan Block 2)
    b = [
        bpmn_event(34, 98, 13, "start", ["Nhận đơn", "online"]),
        box(72, 78, 98, 40, ["Kiểm tra đơn &", "Tồn kho"], fill="#e0f2fe", fs=8.2, lh=11.5),
        bpmn_gw(212, 98, 19, "xor", "Còn hàng?\n(XOR)"),
        box(274, 16, 134, 34, ["Thông báo hết hàng &", "Hủy đơn"], fill="#fee2e2", stroke="#991b1b", title_color="#991b1b", fs=8.0, lh=11),
        bpmn_event(444, 33, 13, "end", ["Hủy"]),
        bpmn_gw(278, 128, 17, "and", "Tách song\nsong (AND)"),
        box(340, 72, 130, 34, ["Đóng gói & Xuất kho"], fill="#dcfce7", stroke="#166534", title_color="#166534", fs=8.3, lh=11.5),
        bpmn_gw(354, 146, 17, "or", "Tùy chọn\n(OR)"),
        box(410, 114, 98, 28, ["Gửi SMS xác nhận"], fill="#fef3c7", stroke="#b45309", title_color="#92400e", fs=7.9),
        box(410, 152, 98, 28, ["Gửi Email hóa đơn"], fill="#fef3c7", stroke="#b45309", title_color="#92400e", fs=7.9),
        bpmn_gw(542, 146, 17, "or", "Gộp (OR)"),
        bpmn_gw(598, 114, 17, "and", "Gộp (AND)"),
        box(634, 94, 72, 40, ["Hoàn tất", "giao hàng"], fill="#dbeafe", fs=8.0, lh=11.5),
        bpmn_event(728, 114, 13, "end", ["Thành", "công"]),
        # Flows
        arrow(47, 98, 72, 98),
        arrow(170, 98, 193, 98),
        poly_arrow([(212, 79), (212, 33), (274, 33)], label="Không", lx=240, ly=27),
        arrow(408, 33, 431, 33),
        poly_arrow([(231, 98), (278, 98), (278, 111)], label="Đủ", lx=254, ly=92),
        poly_arrow([(295, 120), (314, 120), (314, 89), (340, 89)]),
        poly_arrow([(295, 136), (314, 136), (314, 146), (337, 146)]),
        poly_arrow([(371, 138), (388, 138), (388, 128), (410, 128)]),
        poly_arrow([(371, 154), (388, 154), (388, 166), (410, 166)]),
        poly_arrow([(508, 128), (522, 128), (522, 138), (542, 138)]),
        poly_arrow([(508, 166), (522, 166), (522, 154), (542, 154)]),
        poly_arrow([(470, 89), (582, 89), (582, 106), (598, 106)]),
        poly_arrow([(559, 146), (582, 146), (582, 122), (598, 122)]),
        arrow(615, 114, 634, 114),
        arrow(706, 114, 715, 114),
    ]
    svgs["pred_3gate"] = svg_wrap(756, 198, "".join(b), "Sơ đồ BPMN 4: Mẫu quy trình sử dụng đủ cả 3 cổng Exclusive (XOR ×), Inclusive (OR O) và Parallel (AND +)")

    return svgs


SVGS = build_svgs()
MERMAID_MAP = {
    "01_Nen_tang_va_Kien_truc_ERP.md": [SVGS["01_evol"], SVGS["01_3tier"], SVGS["01_saporg"]],
    "02_Du_lieu_trong_ERP.md": [SVGS["02_doc"]],
    "03_Quy_trinh_Nghiep_vu_Tich_hop.md": [SVGS["03_p2p"], SVGS["03_o2c"], SVGS["03_pp"]],
    "03_Luyen_Case_Study_va_Ve_BPMN.md": [SVGS["cs_o2c"], SVGS["cs_p2p"]],
    "05_Du_Doan_De_Tu_Luan_Cuoi_Ky_Va_Giai_Chi_Tiet_AI.md": [SVGS["pred_retailmart"], SVGS["pred_3gate"]],
}


# ---------------------------------------------------------------------------
# 2. CLEAN LATEX -> READABLE HTML MATH + MARKDOWN -> HTML CONVERTER
# ---------------------------------------------------------------------------
def clean_math_expr(expr: str) -> str:
    s = expr.strip()
    # Unwrap \text{...} and \mathbf{...} FIRST so \underbrace has flat braces!
    for _ in range(5):
        s = re.sub(r"\\text\{([^{}]*)\}", r"\1", s)
        s = re.sub(r"\\mathbf\{([^{}]*)\}", r"<strong>\1</strong>", s)
    # Now replace \underbrace{A}_{B} -> A (B)
    for _ in range(3):
        s = re.sub(r"\\underbrace\{([^{}]+)\}_\{([^{}]+)\}", r"\1 <span class='math-note'>(\2)</span>", s)
    # Replace \frac{A}{B} -> clean inline fraction
    def repl_frac(m):
        return f'<span class="frac"><span class="num">{clean_math_expr(m.group(1))}</span><span class="den">{clean_math_expr(m.group(2))}</span></span>'
    for _ in range(3):
        s = re.sub(r"\\frac\{([^{}]+)\}\{([^{}]+)\}", repl_frac, s)
    s = s.replace(r"\times", "×").replace(r"\ge", "≥").replace(r"\le", "≤")
    s = s.replace(r"\sum", "∑").replace(r"\max", "max").replace(r"\ ", " ")
    s = s.replace(r"\%", "%").replace(" - ", " − ").replace("→", "→")
    s = re.sub(r"\\([a-zA-Z]+)", r"\1", s)
    return f'<span class="math">{s}</span>'


def replace_math(text: str) -> str:
    # Block math $$...$$
    text = re.sub(r"\$\$(.*?)\$\$", lambda m: f'<div class="math-block">{clean_math_expr(m.group(1))}</div>', text, flags=re.S)
    # Inline math ONLY if it contains math markers (so literal currency like $3,000 ... $50 is NEVER mangled!)
    def repl_inline(m):
        inner = m.group(1)
        if re.search(r"\\|[\^_{}=<>+−×]|max\(", inner) or re.fullmatch(r"\s*[\d\.\,\s]+\s*", inner):
            return clean_math_expr(inner)
        return m.group(0)
    text = re.sub(r"(?<!\\)\$([^$\n]{1,180}?)(?<!\\)\$", repl_inline, text)
    return text


def format_inline(text: str) -> str:
    # Protect code spans first
    codes = []
    def stash_code(m):
        codes.append(f"<code>{html.escape(m.group(1))}</code>")
        return f"\x00CODE{len(codes)-1}\x00"
    text = re.sub(r"`([^`]+)`", stash_code, text)

    # Protect math spans
    maths = []
    def stash_math(m):
        inner = m.group(1)
        if re.search(r"\\|[=<>+−×]|max\(|\d", inner) and not re.search(r"^\d[\d,]*\s*\|", inner):
            # Ignore currency fragments like "$3,000 | Ngày giao | ..."
            if "|" in inner:
                return m.group(0)
            maths.append(clean_math_expr(inner))
            return f"\x00MATH{len(maths)-1}\x00"
        return m.group(0)
    text = re.sub(r"\$([^$\n]{1,220}?)\$", stash_math, text)

    # Protect links [label](url) -> clean print label (stash so html.escape won't escape <span>!)
    links = []
    def stash_link(m):
        links.append(f'<span class="doc-ref">{html.escape(m.group(1))}</span>')
        return f"\x00LINK{len(links)-1}\x00"
    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", stash_link, text)

    # Preserve <br> tags temporarily
    text = text.replace("<br>", "\x00BR\x00").replace("<br/>", "\x00BR\x00").replace("<br />", "\x00BR\x00")
    text = html.escape(text)
    text = text.replace("\x00BR\x00", "<br/>")

    # Bold & Italic
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<!\*)\*([^*]+?)\*(?!\*)", r"<em>\1</em>", text)

    # Restore links, math and code
    for i, lhtml in enumerate(links):
        text = text.replace(f"\x00LINK{i}\x00", lhtml)
    for i, mhtml in enumerate(maths):
        text = text.replace(f"\x00MATH{i}\x00", mhtml)
    for i, chtml in enumerate(codes):
        text = text.replace(f"\x00CODE{i}\x00", chtml)
    return text


def md_to_html(md_text: str, source_basename: str = "") -> str:
    # Step A: Replace mermaid blocks with single-line stashed SVG tokens
    svg_list = list(MERMAID_MAP.get(source_basename, []))
    stashed_blocks = []
    def repl_mermaid(_m):
        if svg_list:
            idx = len(stashed_blocks)
            stashed_blocks.append(svg_list.pop(0))
            return f"\n\x00BLK{idx}\x00\n"
        return "\n"
    md_text = re.sub(r"```mermaid\s*\n.*?```", repl_mermaid, md_text, flags=re.S)

    # Stash other fenced code blocks
    def repl_code(m):
        idx = len(stashed_blocks)
        stashed_blocks.append(f'<pre class="code-box">{html.escape(m.group(1).strip())}</pre>')
        return f"\n\x00BLK{idx}\x00\n"
    md_text = re.sub(r"```[a-zA-Z]*\s*\n(.*?)```", repl_code, md_text, flags=re.S)

    # Block math $$...$$ on its own line
    def repl_block_math(m):
        idx = len(stashed_blocks)
        stashed_blocks.append(f'<div class="math-block">{clean_math_expr(m.group(1))}</div>')
        return f"\n\x00BLK{idx}\x00\n"
    md_text = re.sub(r"\$\$(.*?)\$\$", repl_block_math, md_text, flags=re.S)

    lines = md_text.splitlines()
    out = []
    i = 0
    while i < len(lines):
        raw = lines[i]
        s = raw.strip()

        if not s:
            i += 1
            continue

        # Single-line stashed SVG / math / code block
        bm = re.fullmatch(r"\x00BLK(\d+)\x00", s)
        if bm:
            out.append(stashed_blocks[int(bm.group(1))])
            i += 1
            continue

        # Horizontal rule
        if re.fullmatch(r"[-*_]{3,}", s):
            out.append("<hr/>")
            i += 1
            continue

        # Headings
        hm = re.match(r"^(#{1,4})\s+(.*)$", s)
        if hm:
            lvl = len(hm.group(1))
            out.append(f"<h{lvl}>{format_inline(hm.group(2))}</h{lvl}>")
            i += 1
            continue

        # Blockquote
        if s.startswith(">"):
            bq_lines = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                bq_lines.append(re.sub(r"^>\s?", "", lines[i].strip()))
                i += 1
            inner = "<br/>".join(format_inline(x) for x in bq_lines if x)
            out.append(f'<div class="callout">{inner}</div>')
            continue

        # GFM Table
        if s.startswith("|") and i + 1 < len(lines) and re.match(r"^\s*\|[\s:\-|]+\|\s*$", lines[i + 1]):
            def split_row(r):
                r = r.strip()
                if r.startswith("|"): r = r[1:]
                if r.endswith("|"): r = r[:-1]
                return [c.strip() for c in r.split("|")]
            headers = split_row(lines[i])
            aligns_raw = split_row(lines[i + 1])
            aligns = []
            for a in aligns_raw:
                if a.startswith(":") and a.endswith(":"): aligns.append("center")
                elif a.endswith(":"): aligns.append("right")
                else: aligns.append("left")
            i += 2
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append(split_row(lines[i]))
                i += 1
            thead = "".join(f'<th style="text-align:{aligns[k] if k<len(aligns) else "left"}">{format_inline(h)}</th>' for k, h in enumerate(headers))
            tbody = []
            for row in rows:
                tds = "".join(f'<td style="text-align:{aligns[k] if k<len(aligns) else "left"}">{format_inline(c)}</td>' for k, c in enumerate(row))
                tbody.append(f"<tr>{tds}</tr>")
            out.append(f'<table><thead><tr>{thead}</tr></thead><tbody>{"".join(tbody)}</tbody></table>')
            continue

        # Unordered / Ordered list (preserve explicit ordered numbers & nested indent cleanly!)
        lm = re.match(r"^(\s*)([-*•]|\d+\.)\s+(.*)$", raw)
        if lm:
            items = []
            is_ordered = lm.group(2)[0].isdigit()
            start_num = int(lm.group(2)[:-1]) if is_ordered else 1
            while i < len(lines):
                m2 = re.match(r"^(\s*)([-*•]|\d+\.)\s+(.*)$", lines[i])
                if not m2:
                    break
                indent = len(m2.group(1))
                marker = m2.group(2)
                content = m2.group(3)
                if content.startswith("[ ] "):
                    content = f"☐ {content[4:]}"
                elif content.startswith("[x] ") or content.startswith("[X] "):
                    content = f"☑ {content[4:]}"
                if is_ordered and indent < 2 and marker[0].isdigit():
                    num_val = int(marker[:-1])
                    items.append(f'<li value="{num_val}">{format_inline(content)}</li>')
                else:
                    cls = ' class="sub-li"' if indent >= 2 else ""
                    items.append(f"<li{cls}>{format_inline(content)}</li>")
                i += 1
            tag = "ol" if is_ordered else "ul"
            start_attr = f' start="{start_num}"' if (is_ordered and start_num != 1) else ""
            out.append(f"<{tag}{start_attr}>{''.join(items)}</{tag}>")
            continue

        # Paragraph
        para_lines = [s]
        i += 1
        while i < len(lines):
            nxt = lines[i].strip()
            if (not nxt or nxt.startswith("#") or nxt.startswith(">") or nxt.startswith("|")
                or re.fullmatch(r"\x00BLK\d+\x00", nxt)
                or re.fullmatch(r"[-*_]{3,}", nxt)
                or re.match(r"^(\s*)([-*•]|\d+\.)\s+", lines[i])):
                break
            para_lines.append(nxt)
            i += 1
        out.append(f"<p>{format_inline(' '.join(para_lines))}</p>")

    return "\n".join(out)


# ---------------------------------------------------------------------------
# 3. PRINT CSS STYLESHEET (A4, HIGH CONTRAST, B&W + COLOR FRIENDLY)
# ---------------------------------------------------------------------------
BASE_CSS = """
@page {
  size: A4 portrait;
  margin: 13mm 12mm 14mm 12mm;
  @bottom-center {
    content: "ERP (IS336.R12 – UIT) • GV: Văn Đức Sơn Hà";
    font-family: "Segoe UI", Arial, sans-serif;
    font-size: 7.5pt;
    color: #64748b;
  }
  @bottom-right {
    content: "Trang " counter(page) " / " counter(pages);
    font-family: "Segoe UI", Arial, sans-serif;
    font-size: 7.5pt;
    font-weight: 700;
    color: #334155;
  }
}
* { box-sizing: border-box; }
body {
  font-family: "Segoe UI", Arial, sans-serif;
  font-size: 9.4pt;
  line-height: 1.46;
  color: #111827;
  margin: 0;
  padding: 0;
  background: #ffffff;
}
.cover {
  border: 2px solid #0f3d6e;
  border-top: 8px solid #0f3d6e;
  border-radius: 6px;
  padding: 18px 22px;
  margin-bottom: 14px;
  background: #f8fafc;
  break-inside: avoid;
}
.cover .badge {
  display: inline-block;
  font-size: 7.8pt;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.6px;
  color: #0f3d6e;
  background: #e0f2fe;
  padding: 3px 9px;
  border-radius: 99px;
  margin-bottom: 6px;
}
.cover h1 {
  font-size: 16.5pt;
  color: #0f3d6e;
  margin: 4px 0 6px;
  border: none;
  padding: 0;
}
.cover .meta {
  font-size: 8.8pt;
  color: #334155;
  margin: 0;
}
h1 {
  font-size: 13.5pt;
  color: #0f3d6e;
  border-bottom: 2px solid #0f3d6e;
  padding-bottom: 3px;
  margin: 14px 0 8px;
  break-after: avoid;
}
h2 {
  font-size: 11.2pt;
  color: #0f3d6e;
  background: #f1f5f9;
  border-left: 4px solid #0f3d6e;
  padding: 4px 9px;
  margin: 12px 0 6px;
  break-after: avoid;
}
h3 {
  font-size: 10pt;
  color: #1e3a5f;
  margin: 9px 0 4px;
  break-after: avoid;
}
h4 {
  font-size: 9.4pt;
  color: #0f172a;
  margin: 7px 0 3px;
  break-after: avoid;
}
p { margin: 4px 0 5px; }
ul, ol { margin: 3px 0 6px 18px; padding: 0; }
li { margin-bottom: 2.5px; }
li.sub-li { margin-left: 16px; list-style-type: circle; font-size: 9.1pt; }
hr { border: none; border-top: 1px dashed #cbd5e1; margin: 10px 0; }
code {
  font-family: Consolas, "Courier New", monospace;
  font-size: 8.4pt;
  background: #f1f5f9;
  border: 1px solid #e2e8f0;
  padding: 0.5px 3.5px;
  border-radius: 3px;
  color: #0f3d6e;
}
.code-box {
  font-family: Consolas, monospace;
  font-size: 8pt;
  background: #f8fafc;
  border: 1px solid #cbd5e1;
  padding: 6px 9px;
  border-radius: 4px;
  white-space: pre-wrap;
  break-inside: avoid;
}
.doc-ref { font-weight: 600; color: #0f3d6e; }
.callout {
  background: #f0f9ff;
  border-left: 3.5px solid #0284c7;
  padding: 6px 10px;
  margin: 6px 0 8px;
  font-size: 9pt;
  color: #0f172a;
  border-radius: 0 4px 4px 0;
  break-inside: avoid;
}
table {
  width: 100%;
  border-collapse: collapse;
  margin: 6px 0 10px;
  font-size: 8.5pt;
  break-inside: auto;
}
thead { display: table-header-group; }
tr { break-inside: avoid; }
th, td {
  border: 1px solid #94a3b8;
  padding: 4.5px 6.5px;
  vertical-align: top;
}
th {
  background: #e2e8f0;
  color: #0f3d6e;
  font-weight: 700;
}
tbody tr:nth-child(even) td { background: #f8fafc; }
.svg-box {
  margin: 8px 0 10px;
  padding: 6px;
  border: 1px solid #cbd5e1;
  border-radius: 6px;
  background: #ffffff;
  break-inside: avoid;
}
.svg-caption {
  font-size: 8pt;
  font-style: italic;
  color: #475569;
  text-align: center;
  margin-top: 3px;
}
.math { font-family: "Cambria Math", "Segoe UI", Arial, sans-serif; font-weight: 600; color: #0f172a; }
.math-note { font-size: 7.8pt; font-weight: 400; color: #475569; }
.math-block {
  text-align: center;
  background: #f8fafc;
  border: 1px solid #cbd5e1;
  border-radius: 4px;
  padding: 6px 10px;
  margin: 6px 0 8px;
  font-size: 9.2pt;
  break-inside: avoid;
}
.frac { display: inline-flex; flex-direction: column; vertical-align: middle; text-align: center; font-size: 8.4pt; margin: 0 2px; }
.frac .num { border-bottom: 1px solid #0f172a; padding: 0 3px 1px; }
.frac .den { padding: 1px 3px 0; }
.page-break { page-break-before: always; break-before: page; }

/* Quiz print styling */
.quiz-item {
  border-bottom: 1px dotted #cbd5e1;
  padding: 3.2px 0 3.8px;
  break-inside: avoid;
  font-size: 8.55pt;
  line-height: 1.36;
}
.quiz-q { font-weight: 700; color: #0f172a; margin-bottom: 2px; }
.quiz-ref {
  font-size: 7.1pt;
  font-weight: 700;
  color: #0f3d6e;
  background: #e0f2fe;
  padding: 0.5px 4.5px;
  border-radius: 3px;
  margin-right: 4px;
}
.quiz-opts {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 1.5px 10px;
  margin-left: 8px;
}
.quiz-opts.long { grid-template-columns: 1fr; }
.opt { font-size: 8.3pt; color: #1e293b; }
.ans-grid {
  display: grid;
  grid-template-columns: repeat(7, 1fr);
  gap: 2.5px 5px;
  margin: 4px 0 9px;
  font-size: 7.7pt;
}
.ans-cell {
  border: 1px solid #94a3b8;
  padding: 2px 4px;
  border-radius: 3px;
  background: #f8fafc;
  text-align: center;
}
.exp-item {
  font-size: 7.95pt;
  line-height: 1.34;
  border-left: 2.5px solid #0f3d6e;
  padding: 1.8px 6px;
  margin-bottom: 2.8px;
  background: #f8fafc;
  break-inside: avoid;
}
"""

CHEATSHEET_EXTRA_CSS = """
@page {
  size: A4 portrait;
  margin: 7.5mm 8mm 8.5mm 8mm;
  @bottom-center {
    content: "CHEATSHEET 1 TỜ 2 MẶT • ERP IS336.R12 – UIT (GV: Văn Đức Sơn Hà)";
    font-size: 6.8pt;
    color: #64748b;
  }
  @bottom-right {
    content: "Mặt " counter(page) " / " counter(pages);
    font-size: 7pt;
    font-weight: 700;
    color: #0f3d6e;
  }
}
body { font-size: 8.05pt; line-height: 1.32; }
.cover { padding: 7px 12px; margin-bottom: 6px; border-top-width: 5px; }
.cover h1 { font-size: 12.2pt; margin: 2px 0; }
.cover .badge { font-size: 6.8pt; padding: 1.5px 7px; margin-bottom: 2px; }
.cover .meta { font-size: 7.6pt; }
h1 { font-size: 10.6pt; margin: 6px 0 3px; padding-bottom: 2px; }
h2 { font-size: 9.0pt; margin: 6px 0 2.5px; padding: 2px 6px; }
h3 { font-size: 8.4pt; margin: 5px 0 2px; }
p { margin: 2px 0 3px; }
ul, ol { margin: 2px 0 3.5px 14px; }
li { margin-bottom: 1.6px; }
hr { margin: 5px 0; }
.callout { padding: 3px 7px; margin: 3px 0 5px; font-size: 7.8pt; }
code { font-size: 7.4pt; padding: 0 2px; }
.cs-two-col { column-count: 2; column-gap: 11px; }
.cs-box {
  break-inside: avoid;
  border: 1px solid #94a3b8;
  border-radius: 5px;
  padding: 5.5px 7.5px;
  margin-bottom: 6px;
  background: #ffffff;
}
.cs-box h2 { margin-top: 0; border-left-width: 3px; }
table { font-size: 7.3pt; margin: 3px 0 4px; }
th, td { padding: 2.5px 4px; }
"""


def build_doc(title, subtitle, badge, body_html, extra_css=""):
    return f"""<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="UTF-8"/>
<title>{html.escape(title)}</title>
<style>{BASE_CSS}{extra_css}</style>
</head>
<body>
<div class="cover">
  <span class="badge">{html.escape(badge)}</span>
  <h1>{html.escape(title)}</h1>
  <p class="meta">{html.escape(subtitle)}</p>
</div>
{body_html}
</body>
</html>"""


def export_pdf(html_content: str, out_pdf_path: str):
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as tf:
        tf.write(html_content)
        tmp_html = tf.name
    try:
        cmd = [
            CHROME,
            "--headless=new",
            "--disable-gpu",
            "--no-sandbox",
            "--no-pdf-header-footer",
            f"--print-to-pdf={out_pdf_path}",
            f"file:///{tmp_html.replace(os.sep, '/')}",
        ]
        res = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
        if res.returncode != 0 or not os.path.exists(out_pdf_path):
            raise RuntimeError(f"Chrome PDF failed ({res.returncode}): {res.stderr}")
    finally:
        if os.path.exists(tmp_html):
            os.remove(tmp_html)


def read_md(rel_path: str) -> str:
    full = os.path.join(BASE_DIR, rel_path)
    with open(full, encoding="utf-8") as f:
        return f.read()


def build_pdf_01():
    files = [
        ("00_LO_TRINH_6_NGAY.md", False),
        (r"01_TONG_HOP_5_MANG_DE_CUONG\01_Nen_tang_va_Kien_truc_ERP.md", True),
        (r"01_TONG_HOP_5_MANG_DE_CUONG\02_Du_lieu_trong_ERP.md", True),
        (r"01_TONG_HOP_5_MANG_DE_CUONG\03_Quy_trinh_Nghiep_vu_Tich_hop.md", True),
        (r"01_TONG_HOP_5_MANG_DE_CUONG\04_Tai_chinh_Ke_toan_va_Kho_Odoo.md", True),
        (r"01_TONG_HOP_5_MANG_DE_CUONG\05_Trien_khai_BPMN_va_CaseStudy_AI.md", True),
        (r"02_CHUYEN_SAU_TU_LUAN_VA_DINH_KHOAN\02_Cam_nang_Dinh_khoan_va_COGS.md", True),
    ]
    parts = []
    for rel, pb in files:
        if pb:
            parts.append('<div class="page-break"></div>')
        parts.append(md_to_html(read_md(rel), os.path.basename(rel)))
    html_doc = build_doc(
        "Lý Thuyết Trọng Tâm 5 Mảng, Định Khoản & Lộ Trình 6 Ngày",
        "Môn Hoạch định nguồn lực doanh nghiệp (ERP – IS336.R12, UIT) • GV: Văn Đức Sơn Hà • Chuẩn đề đóng 75 phút (bản in 2 mặt A4)",
        "Tài liệu in ấn #1 / 5",
        "\n".join(parts),
    )
    out = os.path.join(OUT_DIR, "01_ERP_IS336_Ly_Thuyet_5_Mang_Dinh_Khoan_Va_Lo_Trinh.pdf")
    export_pdf(html_doc, out)
    return out


def build_pdf_02():
    rel = r"02_CHUYEN_SAU_TU_LUAN_VA_DINH_KHOAN\01_Giai_Chi_Tiet_20_Cau_Tu_Luan_Thay.md"
    body = md_to_html(read_md(rel), os.path.basename(rel))
    html_doc = build_doc(
        "Giải Chi Tiết Bộ 20 Câu Tự Luận Trọng Tâm Của Thầy",
        "ERP (IS336.R12 – UIT) • Đã cập nhật cổng BPMN Inclusive (OR) và khung AI/ML theo Artificial_Intelligence_in_ERP.pdf",
        "Tài liệu in ấn #2 / 5",
        body,
    )
    out = os.path.join(OUT_DIR, "02_ERP_IS336_Giai_Chi_Tiet_20_Cau_Tu_Luan_Thay_Giao.pdf")
    export_pdf(html_doc, out)
    return out


def build_pdf_03():
    f1 = r"02_CHUYEN_SAU_TU_LUAN_VA_DINH_KHOAN\05_Du_Doan_De_Tu_Luan_Cuoi_Ky_Va_Giai_Chi_Tiet_AI.md"
    f2 = r"02_CHUYEN_SAU_TU_LUAN_VA_DINH_KHOAN\03_Luyen_Case_Study_va_Ve_BPMN.md"
    body = (
        md_to_html(read_md(f1), os.path.basename(f1))
        + '<div class="page-break"></div>'
        + md_to_html(read_md(f2), os.path.basename(f2))
    )
    html_doc = build_doc(
        "Dự Đoán Đề Tự Luận Cuối Kỳ (AI, RetailMart) & Case Study BPMN",
        "4 bằng chứng câu cuối AI • 6 Đề dự đoán kèm lời giải 10/10 • 4 sơ đồ BPMN chuẩn Swimlanes & đủ 3 cổng XOR/OR/AND • Khung 5 bước viết câu AI",
        "Tài liệu in ấn #3 / 5 • Trọng tâm cao nhất",
        body,
    )
    out = os.path.join(OUT_DIR, "03_ERP_IS336_Du_Doan_De_Cuoi_Ky_AI_CaseStudy_Va_BPMN.pdf")
    export_pdf(html_doc, out)
    return out


def build_pdf_04_cheatsheet():
    # Hand-tuned 2-page A4 layout: Front (Mặt 1) = Mảng 1-3 + Bút toán; Back (Mặt 2) = Mảng 4-5 + Odoo 20 + AI + BPMN SVG mini!
    body = """
<div class="cs-two-col">
  <div class="cs-box">
    <h2>1. Nền Tảng & Cấu Trúc Tổ Chức SAP</h2>
    <ul>
      <li><strong>Information Silos:</strong> Phòng ban dùng Excel/PM riêng → trùng, sai, trễ. ERP khắc phục bằng <strong>1 CSDL tập trung (Single Source of Truth)</strong> + cập nhật <strong>Real-time</strong>.</li>
      <li><strong>Tiến hóa:</strong> <code>1960s IC</code> → <code>1970s MRP</code> (MPS+BOM+Tồn) → <code>1980s MRP II</code> (+Work Center, tài chính SX) → <code>1990s ERP</code> → <code>2000s+ Cloud ERP / AI / BI</code>.</li>
      <li><strong>Kiến trúc 3 lớp:</strong> <code>Presentation</code> (GUI/Fiori/Web) ↔ <code>Application</code> (Logic, phân quyền) ↔ <code>Database</code> (HANA/PostgreSQL).</li>
      <li><strong>Phân cấp SAP:</strong> <code>Client</code> (Tập đoàn) → <code>Company Code</code> (Pháp nhân lập BCTC) → <code>Plant</code> (Nhà máy/chi nhánh định giá kho) → <code>Storage Location</code> (Kho vật lý).</li>
      <li><strong>LUẬT CỨNG:</strong> <strong>1 Plant CHỈ thuộc 1 Company Code duy nhất</strong> (không trùng hạch toán BCTC).</li>
    </ul>
  </div>

  <div class="cs-box">
    <h2>2. 3 Loại Dữ Liệu & Chứng Từ Giao Dịch</h2>
    <ul>
      <li><strong>Org Data</strong> <em>(rất ít đổi)</em>: Client, Company Code, Plant, Storage Location.</li>
      <li><strong>Master Data</strong> <em>(dùng chung nhiều quy trình)</em>: Material, Customer, Vendor, BOM, Routing, Work Center.</li>
      <li><strong>Transaction Data</strong> <em>(phát sinh hàng ngày)</em>: SO, PO, GR, GI, Production Order, Invoice.</li>
      <li><strong>Material Master phức tạp nhất</strong> → chia thành các <strong>Views</strong>: Basic Data (Kỹ thuật), Purchasing (MM), Sales (SD), MRP (PP), Accounting (FI – <em>Valuation Class</em>), Storage (WM).</li>
      <li><strong>Cấu trúc chứng từ:</strong> <strong>Header</strong> (chung cả đơn: số đơn, ngày, KH/NCC, tiền tệ) + <strong>Line Items</strong> (riêng từng dòng: mã SP, SL, giá, Plant, ngày giao).</li>
      <li><strong>Data Cleaning:</strong> Chống <strong>GIGO</strong> (<em>Garbage In, Garbage Out</em>) trước Go-live.</li>
    </ul>
  </div>

  <div class="cs-box">
    <h2>3. Mua Hàng (P2P) & Kiểm Soát 3 Bên</h2>
    <ul>
      <li><strong>Luồng:</strong> <code>PR</code> → <code>RFQ/PO</code> → <strong><code>GR</code> (+Kho)</strong> → <strong><code>Invoice Verification</code></strong> → <strong><code>Payment</code></strong>.</li>
      <li><strong>PR & PO:</strong> KHÔNG tác động kho, KHÔNG sinh bút toán FI.</li>
      <li><strong>3-Way Match:</strong> So khớp <strong>PO = GR = Vendor Invoice</strong> về số lượng & đơn giá (Odoo: <code>Bill Control = Received quantities</code>).</li>
      <li><strong>Bút toán P2P chuẩn VN:</strong>
        <ul>
          <li>GR / Hóa đơn NCC: <code>Nợ 152/156, Nợ 133 / Có 331</code></li>
          <li>Thanh toán NCC: <code>Nợ 331 / Có 111/112</code></li>
        </ul>
      </li>
      <li><strong>Backorder:</strong> Giao/nhận thiếu → tạo phiếu chờ phần còn lại.</li>
    </ul>
  </div>

  <div class="cs-box">
    <h2>4. Bán Hàng (O2C) & Sản Xuất (PP)</h2>
    <ul>
      <li><strong>Luồng O2C:</strong> <code>Inquiry/Quotation</code> → <code>SO</code> (ATP & tín dụng) → <code>Picking/Packing</code> → <strong><code>GI</code> (−Kho)</strong> → <strong><code>Billing/Invoice</code></strong> → <strong><code>Payment</code></strong>.</li>
      <li><strong>Bút toán O2C chuẩn VN:</strong>
        <ul>
          <li>Xuất kho (GI) — Giá vốn COGS: <code>Nợ 632 / Có 155/156</code></li>
          <li>Hóa đơn bán: <code>Nợ 131 / Có 511, Có 3331</code></li>
          <li>Thu tiền khách: <code>Nợ 111/112 / Có 131</code></li>
          <li>Trả hàng lỗi (Odoo): <code>Return</code> (+Kho) + <code>Credit Note</code> (giảm 131/511).</li>
        </ul>
      </li>
      <li><strong>MTS vs MTO/CTO:</strong> <code>MTS</code> (bán từ kho, giao nhanh, tồn cao) vs <code>MTO/CTO</code> (có SO mới SX, ít tồn, lead time dài).</li>
      <li><strong>Sản xuất:</strong> <strong>BOM</strong> (cần NVL gì & bao nhiêu) + <strong>Routing/Work Center</strong> (công đoạn nào, bao lâu, đơn giá giờ) = <strong>Tổng giá thành SX</strong>.</li>
      <li><strong>Công thức MPS nhanh:</strong> <code>Nhu cầu thực = max(Dự báo, Đơn đã có)</code> • <code>Lượng cần SX = max(0, Dự báo + SS − Tồn đầu)</code>.</li>
    </ul>
  </div>
</div>

<div class="cs-box" style="margin-top:4px;">
  <h2>Bảng Đối Lập Nhanh Chứng Từ Mua Hàng (P2P) ↔ Bán Hàng (O2C)</h2>
  <table>
    <thead><tr><th>Bước</th><th>Mua hàng (P2P)</th><th>Bán hàng (O2C)</th><th>Tác động Kho / Kế toán</th></tr></thead>
    <tbody>
      <tr><td>1. Nhu cầu</td><td>Purchase Requisition (PR)</td><td>Customer Inquiry</td><td>Không kho, Không FI</td></tr>
      <tr><td>2. Báo giá</td><td>RFQ / Vendor Quotation</td><td>Sales Quotation</td><td>Không kho, Không FI</td></tr>
      <tr><td>3. Đơn hàng</td><td><strong>Purchase Order (PO)</strong></td><td><strong>Sales Order (SO)</strong></td><td>Không kho, Không FI</td></tr>
      <tr><td>4. Giao nhận</td><td><strong>Goods Receipt (GR)</strong></td><td><strong>Goods Issue (GI) / Delivery</strong></td><td>+Kho (GR) / −Kho &amp; COGS 632 (GI)</td></tr>
      <tr><td>5. Hóa đơn</td><td>Vendor Invoice (AP – TK 331)</td><td>Customer Invoice (AR – TK 131)</td><td>Sinh công nợ, VAT, Doanh thu 511</td></tr>
      <tr><td>6. Thanh toán</td><td>Outgoing Payment (Chi tiền)</td><td>Incoming Payment (Thu tiền)</td><td>Giảm 331 / Giảm 131, đổi 111/112</td></tr>
    </tbody>
  </table>
</div>

<div class="page-break"></div>

<div class="cs-two-col">
  <div class="cs-box">
    <h2>5. Kế Toán Tích Hợp & Định Giá Kho Odoo</h2>
    <ul>
      <li><strong>Quy tắc Nợ / Có:</strong> <strong>Tài sản (1,2) &amp; Chi phí (6,8):</strong> Tăng Nợ / Giảm Có. <strong>Nguồn vốn (3,4) &amp; Doanh thu (5,7):</strong> Tăng Có / Giảm Nợ. <em>(Riêng 214 Hao mòn TSCĐ ghi ngược.)</em></li>
      <li><strong>Sub-ledger ↔ GL:</strong> Sổ phụ từng KH/NCC tự động đồng bộ lên <strong>Reconciliation Account</strong> (<code>131 AR</code> / <code>331 AP</code>) trên Sổ cái GL.</li>
      <li><strong>BCTC:</strong> <strong>Bảng CĐKT</strong> (<em>tại 1 thời điểm:</em> Tài sản = Nợ + VCSH) • <strong>Báo cáo KQHĐKD</strong> (<em>trong 1 kỳ:</em> Doanh thu − Chi phí = Lợi nhuận).</li>
      <li><strong>3 Phương pháp định giá kho Odoo:</strong>
        <ul>
          <li><code>Standard Price</code>: Giá cố định cài tay (lệch thị trường).</li>
          <li><code>Average Price (AVCO)</code>: Bình quân gia quyền (bị trễ giá).</li>
          <li><strong><code>FIFO</code> (Nhập trước–Xuất trước): Sát thực tế thị trường nhất khi giá biến động mạnh!</strong></li>
        </ul>
      </li>
      <li><strong>Odoo 20 <code>Perpetual (at invoicing)</code>:</strong> Giá trị tồn &amp; COGS tự ghi khi <strong>xác nhận hóa đơn bán</strong>.</li>
    </ul>
  </div>

  <div class="cs-box">
    <h2>6. Triển Khai ERP, Cloud vs On-Premise &amp; CSFs</h2>
    <ul>
      <li><strong>CSF #1 (Quan trọng nhất):</strong> <strong>Sự ủng hộ của Lãnh đạo cấp cao</strong> (cấp ngân sách/nhân sự, phân xử xung đột liên phòng ban, dẫn dắt Change Management).</li>
      <li><strong>CSFs khác:</strong> Quản trị thay đổi, Đào tạo người dùng cuối, Làm sạch dữ liệu (Data Cleaning), BPR &amp; hạn chế tùy biến quá mức (<em>Minimal Customization</em>).</li>
      <li><strong>Cloud ERP vs On-Premise (cho SME):</strong>
        <ul>
          <li><strong>Cloud ERP (Odoo Online):</strong> Chi phí đầu tư ban đầu thấp (<strong>OPEX</strong>), triển khai nhanh, không cần đội IT tự quản server, tự nâng cấp → <strong>tối ưu cho SME</strong>.</li>
          <li><em>Nhược điểm Cloud:</em> Hạn chế tùy biến sâu, phụ thuộc Internet/NCC (Vendor lock-in).</li>
        </ul>
      </li>
      <li><strong>SAP S/4HANA:</strong> <code>Business Partner (BP)</code> hợp nhất KH &amp; NCC.</li>
    </ul>
  </div>

  <div class="cs-box">
    <h2>7. Odoo 20 Thực Chiến &amp; Barcode vs RFID</h2>
    <ul>
      <li><strong>MTO:</strong> Gắn <code>Manufacture + Replenish on Order (MTO)</code> → xác nhận SO tự sinh MO.</li>
      <li><strong>Reordering Rule (Min/Max):</strong> Dự báo &lt; Min → tự tạo RFQ mua bù tới Max.</li>
      <li><strong>Scrap:</strong> Ghi nhận NVL hỏng trong lệnh SX để kho khớp thực tế.</li>
      <li><strong>Tích hợp hiện đại:</strong> <code>Automation Rules</code> + <code>Send Webhook Notification</code> → <code>n8n</code> → Telegram / Google Sheets / AI.</li>
      <li><strong>Odoo 20 <code>JSON-2 API</code>:</strong> <code>POST /json/2/&lt;model&gt;/&lt;method&gt;</code>, header <code>Authorization: bearer &lt;API key&gt;</code> (thay XML-RPC cũ).</li>
      <li><strong>Barcode vs RFID:</strong> <em>Barcode</em> (rẻ, quét từng mã cần nhìn thẳng) vs <strong><em>RFID</em></strong> (đọc nhiều thẻ từ xa bằng sóng vô tuyến, đọc/ghi cập nhật được, giá cao hơn).</li>
    </ul>
  </div>

  <div class="cs-box">
    <h2>8. Ký Hiệu Vẽ Tay BPMN Chuẩn Ăn Điểm</h2>
    <ul>
      <li><strong>Hình tròn (Event):</strong> Viền mảnh = <code>Start</code> • Viền đôi = <code>Intermediate</code> • Viền đậm = <code>End</code>.</li>
      <li><strong>Hình chữ nhật bo góc (Task):</strong> Đặt tên <strong>[Động từ + Danh từ]</strong>.</li>
      <li><strong>Hình thoi (3 Cổng Gateway BẮT BUỘC):</strong>
        <ul>
          <li><strong><code>XOR (×)</code></strong>: Loại trừ — chỉ đi <strong>1 nhánh duy nhất</strong>.</li>
          <li><strong><code>OR (O)</code></strong>: Bao gồm — đi <strong>1, nhiều hoặc tất cả</strong> nhánh thỏa ĐK.</li>
          <li><strong><code>AND (+)</code></strong>: Song song — thực hiện <strong>tất cả cùng lúc</strong>, gộp chờ đủ.</li>
        </ul>
      </li>
      <li><strong>Pool &amp; Swimlanes:</strong> Chia làn phòng ban (VD: KH, Bán hàng, Kho, Kế toán).</li>
      <li><strong>Mũi tên:</strong> <strong>Nét liền</strong> (Sequence Flow – nội bộ) • <strong>Nét đứt</strong> (Message Flow – giữa 2 Pool).</li>
    </ul>
  </div>
</div>

<div class="cs-box" style="border:1.5px solid #0f3d6e; background:#f0f9ff;">
  <h2>9. Vũ Khí Tối Thượng Cho Câu Tự Luận Cuối Về AI / Big Data (Artificial_Intelligence_in_ERP.pdf)</h2>
  <table>
    <thead><tr><th style="width:24%">Phân loại &amp; Pipeline</th><th style="width:42%">Khung 5 Bước Viết Mọi Câu Tự Luận AI Trong 10 Phút</th><th style="width:34%">Số liệu &amp; Ý tưởng tủ nhớ ngay</th></tr></thead>
    <tbody>
      <tr>
        <td>
          <strong>4 loại AI:</strong> Reactive, <strong>Limited Memory (ERP dùng loại này)</strong>, Theory of Mind, Self-Aware.<br/>
          <strong>3 nhánh ML:</strong><br/>
          • <em>Supervised:</em> dữ liệu gán nhãn (dự báo, Lead Scoring).<br/>
          • <em>Unsupervised:</em> không nhãn (gom cụm, Anomaly Detection).<br/>
          • <em>Reinforcement:</em> thử–sai–thưởng (Dynamic Pricing, robot kho).
        </td>
        <td>
          <strong>(1) Nỗi đau (Pain point):</strong> Silo, tồn kho ảo, nơi thừa nơi thiếu, dự báo cảm tính.<br/>
          <strong>(2) Dữ liệu đầu vào ERP:</strong> Chỉ đích danh <code>SO</code>, <code>PO/GR</code>, <code>Inventory</code>, <code>QM</code>, <code>Invoice</code>, <code>CRM 360°</code>, <code>Work Center</code>.<br/>
          <strong>(3) Kỹ thuật AI/ML:</strong> Gọi đúng tên (Time-series / Anomaly Detection / NLP Chatbot / Lead Scoring).<br/>
          <strong>(4) Đầu ra &amp; KPI:</strong> Giảm tồn kho dư, giảm đứt hàng, giảm thời gian báo cáo, tăng chuyển đổi.<br/>
          <strong>(5) Điều kiện &amp; rủi ro:</strong> <strong>Data Cleaning (chống GIGO)</strong>, bảo mật API/phân quyền, chi phí ROI &amp; Change Management.
        </td>
        <td>
          • <strong>Tồn kho = 50–80% TS ngắn hạn</strong>.<br/>
          • <strong>HBR (AI Sales):</strong> +&gt;50% lead, −40–60% chi phí, −60–70% giờ gọi.<br/>
          • <strong>SAP Analytics Cloud:</strong> Time-series (<em>Date + Sales</em>) đạt <strong>MAPE = 1.94%</strong>.<br/>
          • <strong>Chatbot NLP:</strong> Giảm <em>learning curve</em> khi dùng ERP.<br/>
          • <strong>RetailMart:</strong> Dự báo điều chuyển kho + Chatbot CRM + Anomaly Detection tồn ảo.<br/>
          • <strong>SCM:</strong> Demand Forecasting + Supplier Risk Scoring + Predictive Maintenance.
        </td>
      </tr>
    </tbody>
  </table>
</div>

<div class="cs-box" style="margin-top:5px;">
  <h2>10. Checklist Phòng Thi 75 Phút (Đề Đóng) — Chiến Lược Phân Bổ Thời Gian</h2>
  <p>☐ <strong>00–35 phút:</strong> Giải nhanh ~35 câu Trắc nghiệm (<strong>7.0 điểm</strong>). Gặp câu tính/bẫy khoanh dấu sao bỏ qua làm sau. Đọc kỹ chữ <strong>KHÔNG / SAI</strong>! &nbsp;•&nbsp; ☐ <strong>35–68 phút:</strong> Làm Tự luận &amp; Case Study (<strong>3.0 điểm</strong>): Kẻ bảng/vẽ BPMN gọn gàng (Pool + Lane + Start/End/Task/XOR/OR/AND) + Áp dụng Khung 5 bước cho câu AI. &nbsp;•&nbsp; ☐ <strong>68–75 phút:</strong> Tô lại câu đánh dấu sao, rà soát TK <code>131 vs 331</code>, <code>632 vs 511</code>, <code>FIFO vs AVCO</code>, và tên đủ các bước BPMN trước khi nộp bài.</p>
</div>
"""
    html_doc = build_doc(
        "CHEATSHEET 1 TỜ 2 MẶT — ÔN NHẨM 30 PHÚT TRƯỚC GIỜ THI",
        "ERP (IS336.R12 – UIT) • Hình thức: 75 phút, ĐÓNG TÀI LIỆU • ~35 câu Trắc nghiệm (7đ) + Tự luận & Case Study AI (3đ)",
        "Tài liệu in ấn #4 / 5 • In 1 tờ 2 mặt A4",
        body,
        extra_css=CHEATSHEET_EXTRA_CSS,
    )
    out = os.path.join(OUT_DIR, "04_ERP_IS336_CheatSheet_Truoc_Gio_Thi_1_To_2_Mat.pdf")
    export_pdf(html_doc, out)
    return out


def build_pdf_05_quiz101():
    data = json.load(open(os.path.join(BASE_DIR, r"03_WEB_QUIZ_ON_TAP\data\questions.json"), encoding="utf-8"))
    qs = data["questions"]
    past = [q for q in qs if q.get("isPastExam")]
    curated = [q for q in qs if q["id"].startswith("DC-")]
    # Sort curated naturally by number
    curated.sort(key=lambda q: int(q["id"].split("-")[1]))
    combined = past + curated
    letters = ["A", "B", "C", "D"]

    def render_section(title, items, start_num):
        out = [f"<h2>{html.escape(title)}</h2>"]
        for i, q in enumerate(items, start=start_num):
            is_long = any(len(o) > 48 for o in q["options"])
            cls = "quiz-opts long" if is_long else "quiz-opts"
            opts_html = "".join(
                f'<div class="opt">○ <strong>{letters[k]}.</strong> {html.escape(o)}</div>'
                for k, o in enumerate(q["options"])
            )
            tag = q.get("examRef") or q["id"]
            out.append(
                f'<div class="quiz-item">'
                f'<div class="quiz-q"><span class="quiz-ref">{html.escape(tag)}</span>Câu {i}: {html.escape(q["question"])}</div>'
                f'<div class="{cls}">{opts_html}</div>'
                f'</div>'
            )
        return "\n".join(out)

    part_a = render_section(f"PHẦN 1: ĐỀ THI THẬT UIT 2020–2022 ({len(past)} câu)", past, 1)
    part_b = render_section(f"PHẦN 2: TRỌNG TÂM ĐỀ CƯƠNG MỚI, AI, BPMN 3 CỔNG & ODOO 20 ({len(curated)} câu)", curated, len(past) + 1)

    # Answer key grid + explanations
    ans_cells = "".join(
        f'<div class="ans-cell"><strong>C{i}:</strong> {letters[q["answer"]]}</div>'
        for i, q in enumerate(combined, start=1)
    )
    exp_rows = []
    for i, q in enumerate(combined, start=1):
        exp = q.get("explanation", "")
        if exp:
            exp_rows.append(
                f'<div class="exp-item"><strong>Câu {i} ({html.escape(q.get("examRef") or q["id"])}) → {letters[q["answer"]]}:</strong> {html.escape(exp)}</div>'
            )

    part_c = (
        '<div class="page-break"></div>'
        f'<h1>PHẦN 3: BẢNG ĐÁP ÁN NHANH ({len(combined)} CÂU)</h1>'
        f'<div class="ans-grid">{ans_cells}</div>'
        '<h2>Giải Thích Chi Tiết (Các câu Đề thật &amp; Trọng tâm AI / BPMN / Odoo 20)</h2>'
        + "\n".join(exp_rows)
    )

    body = part_a + '<div class="page-break"></div>' + part_b + part_c
    html_doc = build_doc(
        f"{len(combined)} Câu Trắc Nghiệm Tinh Hoa & Đáp Án Tách Riêng",
        f"Gồm {len(past)} câu Đề thi thật UIT (2020–2022) + {len(curated)} câu Trọng tâm Đề cương mới, AI, BPMN 3 cổng & Odoo 20 • Tự khoanh bút bi rồi dò đáp án cuối tập",
        "Tài liệu in ấn #5 / 5",
        body,
    )
    out = os.path.join(OUT_DIR, "05_ERP_IS336_101_Cau_Trac_Nghiem_Tinh_Hoa_Va_Dap_An.pdf")
    export_pdf(html_doc, out)
    return out


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    builders = [
        build_pdf_01,
        build_pdf_02,
        build_pdf_03,
        build_pdf_04_cheatsheet,
        build_pdf_05_quiz101,
    ]
    for fn in builders:
        path = fn()
        size_kb = os.path.getsize(path) / 1024
        print(f"GENERATED: {os.path.basename(path)} ({size_kb:.1f} KB)")


if __name__ == "__main__":
    main()
