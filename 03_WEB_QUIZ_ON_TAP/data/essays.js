window.ERP_ESSAY_DATA = {
  "updatedAt": "2026-12-30",
  "groups": [
    { "id": "PRED", "name": "Dự đoán cuối kỳ & AI (6 đề tủ)" },
    { "id": "N1", "name": "Nhóm 1: Tổng quan & Kiến trúc (C1–C4)" },
    { "id": "N2", "name": "Nhóm 2: Dữ liệu trong ERP (C5–C8)" },
    { "id": "N3", "name": "Nhóm 3: Quy trình Tích hợp (C9–C13)" },
    { "id": "N4", "name": "Nhóm 4: Tài chính, Kế toán & Kho (C14–C16)" },
    { "id": "N5", "name": "Nhóm 5: BPMN, Cloud & AI (C17–C20)" }
  ],
  "items": [
    {
      "id": "PRED-01",
      "group": "PRED",
      "badge": "⭐⭐⭐⭐⭐ Xác suất cao nhất",
      "title": "Đề Dự Đoán 1 — Case Study RetailMart (Bài tập BPMN 2 Moodle + AI cuối kỳ)",
      "question": "RetailMart có 20 cửa hàng thời trang + 1 kênh online. Tồn kho quản lý Excel riêng, mua hàng gọi điện/email, thông tin KH rời rạc, báo cáo mất 5–7 ngày, xảy ra nơi thừa nơi thiếu và tồn kho ảo online. (a) Đề xuất các module ERP; (b) Vẽ quy trình BPMN bán tại cửa hàng; (c) Đề xuất 03 ứng dụng AI trên dữ liệu ERP.",
      "answerBullets": [
        "Vấn đề gốc rễ: Hiệu ứng Ốc đảo thông tin (Information Silos) → mất cân bằng tồn kho, tồn kho ảo online, chậm ra quyết định.",
        "5 Module ERP đề xuất: Sales (SD/POS – kiểm tra ATP), Inventory (WM – tồn real-time & điều chuyển nội bộ), Purchasing (MM – gom nhu cầu, Reordering Rule, 3-way match), Accounting (FI – doanh thu/COGS tức thời), CRM (hồ sơ KH 360°).",
        "BPMN bán hàng (3 Swimlanes: Khách hàng, NV Bán hàng, Hệ thống ERP): Start (tròn mảnh) → Tra cứu SP → Gateway XOR 'Còn tại cửa hàng?' → Gateway XOR 'Cửa hàng khác còn?' → Chốt đơn → Cập nhật trừ tồn & đồng bộ web → Tách AND song song (Ghi doanh thu/COGS + Cập nhật CRM) → End (tròn đậm).",
        "3 Ý tưởng AI: (1) AI Demand Forecasting & Điều chuyển kho liên chi nhánh (dữ liệu SD + WM + mùa vụ, Supervised/Time-series); (2) AI Chatbot NLP & Gợi ý bán chéo (CRM 360°); (3) AI Anomaly Detection phát hiện tồn kho ảo & hủy đơn bất thường (log Inventory/POS/AP).",
        "Điều kiện tiên quyết: Data Cleaning (1 mã SKU chuẩn toàn chuỗi, xóa trùng KH, kiểm kê tồn đầu kỳ) để tránh GIGO."
      ]
    },
    {
      "id": "PRED-02",
      "group": "PRED",
      "badge": "⭐⭐⭐⭐⭐ Câu cuối AI tủ",
      "title": "Đề Dự Đoán 2 — Câu Tự Luận Cuối Chuyên Sâu: AI Tích Hợp Trong ERP",
      "question": "Phân tích vai trò của AI trong ERP hiện đại. Trình bày quy trình Predictive Analytics 5 bước trên dữ liệu ERP, nêu các phân hệ hưởng lợi lớn nhất (kèm kỹ thuật ML tương ứng) và 4 thách thức khi triển khai AI vào ERP.",
      "answerBullets": [
        "Vì sao cần AI: ERP giỏi tích hợp/ghi nhận real-time nhưng yếu về tự dự đoán sâu. AI hiện đại trong ERP thuộc nhóm Limited Memory AI (học từ dữ liệu lịch sử).",
        "Predictive Analytics Pipeline 5 bước (Artificial_Intelligence_in_ERP.pdf): (1) Xác định bài toán & dữ liệu ERP/CRM → (2) Thu thập & làm sạch → (3) Tổng hợp lưu CSDL → (4) Huấn luyện ML & báo cáo nâng cao → (5) Ra quyết định & cập nhật liên tục. Ví dụ: SAP Analytics Cloud Smart Predict dự báo doanh số nhựa đạt MAPE = 1.94%.",
        "4 phân hệ hưởng lợi lớn nhất: Customer Service (Chatbot NLP giảm learning curve), Sales/CRM (Supervised ML Lead Scoring, gợi ý up-sell/cross-sell — HBR: tăng lead >50%, giảm chi phí 40–60%), Inventory (tồn kho chiếm 50–80% TS ngắn hạn → dự báo & robot kho), Finance (tự động hóa hóa đơn, khóa sổ, Anomaly Detection chống gian lận).",
        "4 thách thức: Data Cleaning / GIGO • Chi phí & ROI (SME nên chọn Cloud ERP có sẵn AI) • Bảo mật phân quyền & che API key • Quản trị thay đổi & đào tạo nhân sự."
      ]
    },
    {
      "id": "PRED-03",
      "group": "PRED",
      "badge": "⭐⭐⭐⭐ Rất cao",
      "title": "Đề Dự Đoán 3 — Case Study Sản Xuất SME (Odoo 20, 3-Way Match, MTO & FIFO)",
      "question": "Xưởng sản xuất 60 người (ít IT) bị mua trùng NVL, thanh toán nhầm khi giao thiếu, giá NVL biến động mạnh và trễ tiến độ. Đề xuất mô hình triển khai, cơ chế kiểm soát 3 bên, luồng MTO, định giá tồn kho và 1 ứng dụng AI.",
      "answerBullets": [
        "Mô hình triển khai: Cloud ERP (VD: Odoo Online) vì chi phí đầu tư ban đầu thấp (OPEX thay vì CAPEX), triển khai nhanh, không cần đội IT tự quản server.",
        "Chống thanh toán nhầm: Bật Bill Control = Received quantities (3-Way Match: PO = GR = Vendor Invoice), hàng giao thiếu tạo Backorder.",
        "Nối Bán – Sản xuất – Mua: Thiết lập BoM + Routing/Work Center + bật route Manufacture & MTO (SO tự sinh MO) + Reordering Rule Min/Max (tự sinh RFQ mua NVL).",
        "Định giá tồn kho: Bật Perpetual (at invoicing) và chọn FIFO vì khi giá biến động mạnh, tồn kho cuối kỳ mang giá các lô mới nhập gần nhất → sát thực tế nhất.",
        "Bút toán chính: Nhập/Hóa đơn NCC (Nợ 152, 133 / Có 331); Xác nhận hóa đơn bán (Nợ 131 / Có 511, 3331 & tự sinh COGS Nợ 632 / Có 155).",
        "Ứng dụng AI: Dự báo nhu cầu NVL & biến động giá, hoặc Predictive Maintenance theo dõi máy móc tại Work Center."
      ]
    },
    {
      "id": "PRED-04",
      "group": "PRED",
      "badge": "⭐⭐⭐⭐ Đề thật 2021",
      "title": "Đề Dự Đoán 4 — Tính Toán MPS (Kem) & Kế Hoạch Tổng Hợp (Điện Thoại) + Đối Lập P2P/O2C",
      "question": "Giải Bảng 1 MPS bán kem (T1: Dự báo 15, Đơn 5, Tồn 10; T2: 10/0; T3: 13/1) và Bảng 2 Điện thoại (Tồn đầu 5.000; Dự báo 20k/18k/25k/20k; Tồn an toàn = 20% dự báo). Nêu các chứng từ đối lập P2P vs O2C.",
      "answerBullets": [
        "Bảng 1 (MPS Kem): Nhu cầu thực = max(Dự báo, Đơn đã có). T1: max(15,5)=15 → MPS = 15 − 10 = 5, tồn cuối = 0. T2: max(10,0)=10 → MPS = 10, tồn cuối = 0. T3: max(13,1)=13 → MPS = 13, tồn cuối = 0.",
        "Bảng 2 (Điện thoại, SS = 20% dự báo): Công thức Lượng SX = Dự báo + SS − Tồn đầu.",
        "• T1: SS = 4.000 | SX = 20.000 + 4.000 − 5.000 = 19.000 | Tồn cuối = 4.000.",
        "• T2: SS = 3.600 | SX = 18.000 + 3.600 − 4.000 = 17.600 | Tồn cuối = 3.600.",
        "• T3: SS = 5.000 | SX = 25.000 + 5.000 − 3.600 = 26.400 | Tồn cuối = 5.000.",
        "• T4: SS = 4.000 | SX = 20.000 + 4.000 − 5.000 = 19.000 | Tồn cuối = 4.000.",
        "Cặp chứng từ đối lập: PR ↔ Inquiry | RFQ/Vendor Quotation ↔ Sales Quotation | PO ↔ SO | GR (+Kho) ↔ GI (−Kho) | Vendor Invoice (331) ↔ Customer Invoice (131) | Chi tiền ↔ Thu tiền."
      ]
    },
    {
      "id": "PRED-05",
      "group": "PRED",
      "badge": "⭐⭐⭐ Bài tập BPMN 1",
      "title": "Đề Dự Đoán 5 — Phân Biệt & Vẽ BPMN Đủ 3 Cổng XOR / OR / AND",
      "question": "Phân biệt 3 loại cổng Gateway trong BPMN: Exclusive (XOR), Inclusive (OR), Parallel (AND) và cho ví dụ kịch bản xử lý đơn hàng dùng đủ cả 3 cổng.",
      "answerBullets": [
        "Exclusive Gateway (XOR – hình thoi dấu X): Chỉ chọn đúng 1 nhánh loại trừ (VD: Còn đủ hàng? Có / Không).",
        "Inclusive Gateway (OR – hình thoi vòng tròn O): Đi 1, nhiều hoặc tất cả nhánh thỏa điều kiện (VD: Khách chọn gửi SMS, Email, hoặc cả hai).",
        "Parallel Gateway (AND – hình thoi dấu +): Tách thực hiện song song TẤT CẢ nhánh; tại cổng gộp phải đợi đủ mọi nhánh hoàn tất mới đi tiếp (VD: Vừa đóng gói xuất kho vừa gửi thông báo cho khách).",
        "Mẹo vẽ tay: Nhớ đủ Start (tròn mảnh), End (tròn đậm), Task (hình chữ nhật bo góc, Động từ + Danh từ), nhãn nhánh rõ ràng."
      ]
    },
    {
      "id": "PRED-06",
      "group": "PRED",
      "badge": "⭐⭐⭐ Odoo 20 & ERP_08",
      "title": "Đề Dự Đoán 6 — Barcode vs. RFID & Kiến Trúc Tích Hợp Odoo 20 API/Webhook + AI",
      "question": "So sánh Barcode và RFID trong quản trị kho ERP. Giải thích cách tích hợp ERP hiện đại (Odoo 20) với hệ thống ngoài và dịch vụ AI qua Webhook & JSON-2 API.",
      "answerBullets": [
        "Barcode: Rẻ, dễ in, quét quang học từng mã và cần đường nhìn thẳng (line-of-sight), dữ liệu tĩnh → phù hợp POS bán lẻ và kho SME.",
        "RFID: Đọc nhiều thẻ cùng lúc từ xa qua sóng vô tuyến, không cần nhìn thẳng, đọc/ghi cập nhật được, bền hơn nhưng chi phí đầu tư cao → phù hợp kho tự động hóa lớn.",
        "Kiến trúc tích hợp Odoo 20: Automation Rules + Send Webhook Notification → n8n → Telegram / Google Sheets / Dịch vụ AI dự báo.",
        "Gọi ngược vào ERP qua Odoo 20 JSON-2 API: POST https://<db>.odoo.com/json/2/<model>/<method> kèm header Authorization: bearer <API key> (thay XML-RPC/JSON-RPC cũ)."
      ]
    },
    {
      "id": "TL-01",
      "group": "N1",
      "badge": "Câu 1/20",
      "title": "Câu 1: Ốc đảo thông tin (Information Silos) & cách ERP giải quyết",
      "question": "Phân tích hiện tượng 'ốc đảo thông tin' (Information Silos) trong các doanh nghiệp chưa ứng dụng ERP. Hệ thống ERP giải quyết vấn đề này như thế nào?",
      "answerBullets": [
        "Bản chất Silos: Mỗi phòng ban dùng phần mềm/Excel riêng → dữ liệu phân mảnh, trùng lặp, mâu thuẫn, không chia sẻ real-time.",
        "Hệ lụy: Nhập liệu nhiều lần dễ sai; tồn kho ảo / nơi thừa nơi thiếu; báo cáo ban giám đốc chậm hàng tuần.",
        "ERP giải quyết: 1 Cơ sở dữ liệu tập trung duy nhất (Single Source of Truth) + cập nhật thời gian thực (Real-time) + chuẩn hóa quy trình xuyên phòng ban (Cross-functional Business Process)."
      ]
    },
    {
      "id": "TL-02",
      "group": "N1",
      "badge": "Câu 2/20",
      "title": "Câu 2: Lịch sử tiến hóa MRP → MRP II → ERP",
      "question": "Trình bày lịch sử tiến hóa của phần mềm ERP. Tại sao MRP được coi là tiền thân quan trọng nhất của ERP trong sản xuất?",
      "answerBullets": [
        "Chuỗi tiến hóa: 1960s Inventory Control → 1970s MRP (Hoạch định nhu cầu NVL: MPS + BOM + Tồn kho) → 1980s MRP II (+ Năng lực SX, Work Center & tài chính nhà máy) → 1990s ERP (tích hợp toàn DN) → 2000s+ Extended/Cloud ERP + BI/AI.",
        "Vì sao MRP quan trọng nhất: Chuyển tư duy quản lý kho từ 'bị động bổ sung' sang 'chủ động tính trước theo kế hoạch SX và định mức BOM', đặt nền móng toán học & dữ liệu tích hợp cho ERP sản xuất."
      ]
    },
    {
      "id": "TL-03",
      "group": "N1",
      "badge": "Câu 3/20",
      "title": "Câu 3: Kiến trúc 3 lớp (3-Tier Client-Server)",
      "question": "Giải thích kiến trúc 3 lớp của hệ thống ERP điển hình (Giao diện, Ứng dụng, Dữ liệu) và vai trò từng lớp.",
      "answerBullets": [
        "Presentation Tier (Lớp giao diện): SAP GUI, Fiori, trình duyệt web Odoo — hiển thị màn hình và nhận thao tác người dùng.",
        "Application Tier (Lớp ứng dụng): Xử lý logic nghiệp vụ (kiểm tra tồn kho, tín dụng, 3-way match, phân quyền, sinh bút toán).",
        "Database Tier (Lớp dữ liệu): Lưu trữ tập trung toàn bộ dữ liệu tổ chức, Master Data và Transaction Data (SAP HANA, PostgreSQL).",
        "Lợi ích: Dễ mở rộng từng lớp độc lập, bảo mật cao (người dùng không truy cập trực tiếp DB), tối ưu hiệu năng."
      ]
    },
    {
      "id": "TL-04",
      "group": "N1",
      "badge": "Câu 4/20",
      "title": "Câu 4: Sự ủng hộ của Ban Lãnh đạo cấp cao (CSF số 1)",
      "question": "Tại sao sự ủng hộ của ban lãnh đạo cấp cao lại được coi là yếu tố thành công cốt lõi (CSF) hàng đầu khi triển khai ERP?",
      "answerBullets": [
        "Phê duyệt nguồn lực: Ngân sách lớn, thời gian, nhân sự giỏi tham gia toàn thời gian.",
        "Giải quyết xung đột lợi ích liên phòng ban: ERP tái cấu trúc quy trình (BPR), chắc chắn vấp phải phản kháng — chỉ lãnh đạo cấp cao mới đủ thẩm quyền phân xử và bắt buộc tuân thủ.",
        "Dẫn dắt Quản trị thay đổi (Change Management): Làm gương dùng hệ thống, truyền thông tầm nhìn rõ ràng xuyên suốt."
      ]
    },
    {
      "id": "TL-05",
      "group": "N2",
      "badge": "Câu 5/20",
      "title": "Câu 5: Phân biệt 3 loại dữ liệu (Org / Master / Transaction)",
      "question": "Phân biệt 3 loại dữ liệu chính trong ERP: Organizational Data, Master Data và Transaction Data. Cho ví dụ minh họa.",
      "answerBullets": [
        "Organizational Data (gần như cố định): Cấu trúc pháp lý & vận hành — VD: Client, Company Code, Plant, Storage Location.",
        "Master Data (ít thay đổi, dùng chung): Thực thể lõi xuất hiện ở nhiều quy trình — VD: Material Master, Customer, Vendor, BOM, Work Center, Routing.",
        "Transaction Data (phát sinh liên tục hàng ngày): Kết quả giao dịch nghiệp vụ cụ thể — VD: Sales Order, Purchase Order, Goods Receipt, Production Order, Invoice."
      ]
    },
    {
      "id": "TL-06",
      "group": "N2",
      "badge": "Câu 6/20",
      "title": "Câu 6: Phân cấp SAP (Client → Company Code → Plant)",
      "question": "Giải thích mối quan hệ phân cấp Client – Company Code – Plant trong SAP. Tại sao 1 Plant chỉ thuộc 1 Company Code duy nhất?",
      "answerBullets": [
        "Client (cao nhất – tập đoàn) → 1-N Company Code (pháp nhân độc lập lập BCTC) → 1-N Plant (nhà máy/chi nhánh định giá kho & SX) → 1-N Storage Location (vị trí kho vật lý).",
        "Tại sao 1 Plant chỉ thuộc 1 Company Code: Vì Plant là nơi định giá tồn kho và thực thi sản xuất; gắn chặt vào 1 Company Code duy nhất đảm bảo mọi biến động tài sản kho chỉ hạch toán về ĐÚNG 1 pháp nhân, không bị ghi trùng hoặc sai lệch Báo cáo tài chính."
      ]
    },
    {
      "id": "TL-07",
      "group": "N2",
      "badge": "Câu 7/20",
      "title": "Câu 7: Material Master & các Góc nhìn (Views)",
      "question": "Tại sao Material Master phức tạp nhất? Liệt kê ít nhất 4 góc nhìn (views) và bộ phận chịu trách nhiệm.",
      "answerBullets": [
        "Lý do phức tạp nhất: Một mã vật tư được dùng bởi hầu hết các phòng ban trong suốt vòng đời (mua, lưu kho, SX, bán, kế toán) với nhu cầu thông tin khác nhau.",
        "Các Views chính: Basic Data (Kỹ thuật/Dữ liệu chung) • Purchasing View (Mua hàng – MM) • Sales View (Bán hàng – SD) • MRP / Forecasting View (Sản xuất – PP) • Accounting View (Kế toán – FI: Valuation Class, kiểm soát giá) • Warehouse/Storage View (Kho – WM)."
      ]
    },
    {
      "id": "TL-08",
      "group": "N2",
      "badge": "Câu 8/20",
      "title": "Câu 8: Cấu trúc Header & Line Items của chứng từ",
      "question": "Giải thích ý nghĩa cách phân chia Header và Line Items trong Transaction Document. Cho ví dụ với Sales Order.",
      "answerBullets": [
        "Header (phần đầu): Chứa thông tin áp dụng chung cho TOÀN BỘ chứng từ (tránh lặp lại dư thừa dữ liệu). VD ở SO: Số đơn, ngày lập, mã KH, tiền tệ, điều khoản thanh toán, địa chỉ giao.",
        "Line Items (dòng chi tiết): Thông tin riêng của TỪNG mặt hàng. VD ở SO: Mã sản phẩm, số lượng, đơn vị tính, đơn giá, Plant xuất, ngày giao dự kiến, chiết khấu từng dòng.",
        "Lợi ích: Chuẩn hóa CSDL (1-N), giảm dư thừa, dễ truy vấn và theo dõi giao/thanh toán từng phần (backorder)."
      ]
    },
    {
      "id": "TL-09",
      "group": "N3",
      "badge": "Câu 9/20",
      "title": "Câu 9: Quy trình Mua hàng (P2P) & bước sinh bút toán FI",
      "question": "Mô tả chi tiết quy trình Procure-to-Pay từ phát sinh nhu cầu đến thanh toán. Những bước nào tạo bút toán kế toán tự động?",
      "answerBullets": [
        "Chuỗi bước: PR (Yêu cầu mua) → RFQ/Chọn NCC → PO (Đơn mua hàng) → GR (Nhập kho) → Invoice Verification (Kiểm tra & nhận hóa đơn NCC) → Payment (Thanh toán).",
        "PR & PO: KHÔNG tác động kho, KHÔNG sinh bút toán FI.",
        "3 bước sinh bút toán FI tự động: (1) GR (tăng kho: Nợ 152/156, Có GR/IR); (2) Invoice Verification (Nợ GR/IR, Nợ 133 / Có 331); (3) Payment (Nợ 331 / Có 111/112). *(Lưu ý Odoo Perpetual at invoicing: cập nhật giá trị kho khi xác nhận hóa đơn).* "
      ]
    },
    {
      "id": "TL-10",
      "group": "N3",
      "badge": "Câu 10/20",
      "title": "Câu 10: Cơ chế Kiểm tra 3 bước (3-Way Match)",
      "question": "Giải thích cơ chế 3-way match trong mua hàng. Tại sao phải so khớp PO, GR và Vendor Invoice trước khi thanh toán?",
      "answerBullets": [
        "3 chứng từ bắt buộc khớp nhau về số lượng và đơn giá: Purchase Order (đã đặt mua) ↔ Goods Receipt (thực nhận tại kho) ↔ Vendor Invoice (NCC đòi tiền).",
        "Lý do sống còn: Ngăn chặn thanh toán thừa cho hàng chưa giao/giao thiếu, chặn gian lận hóa đơn giả hoặc sai đơn giá so với thỏa thuận, đảm bảo độ chính xác cho công nợ AP (TK 331) và giá vốn tồn kho.",
        "Trên Odoo 20: Thực thi bằng thiết lập Bill Control = Received quantities."
      ]
    },
    {
      "id": "TL-11",
      "group": "N3",
      "badge": "Câu 11/20",
      "title": "Câu 11: Order-to-Cash & phân biệt Sell-from-stock vs Configure-to-order",
      "question": "Trình bày quy trình Order-to-Cash cơ bản. Phân biệt nghiệp vụ và dòng dữ liệu giữa Sell-from-stock (MTS) và Configure-to-order (CTO/MTO).",
      "answerBullets": [
        "Chuỗi O2C: Inquiry/Quotation → Sales Order (kiểm tra ATP & tín dụng) → Picking/Packing → Goods Issue (GI – trừ kho, ghi giá vốn 632) → Billing/Invoice (ghi 131/511) → Incoming Payment (thu tiền).",
        "Sell-from-stock (MTS): Bán hàng có sẵn trong kho sản xuất theo dự báo → Lead time ngắn, nhưng chi phí lưu kho/rủi ro tồn dư cao.",
        "Configure-to-order (CTO/MTO): Chỉ khi nhận SO mới chọn cấu hình và tự động phát sinh lệnh SX (MO) → Không tốn kho TP, đáp ứng tùy biến, nhưng Lead time giao hàng dài hơn."
      ]
    },
    {
      "id": "TL-12",
      "group": "N3",
      "badge": "Câu 12/20",
      "title": "Câu 12: BOM vs Routing & cách ERP tính chi phí sản xuất",
      "question": "Phân biệt vai trò của BOM và Routing trong thực thi sản xuất. ERP kết hợp hai dữ liệu này thế nào để tính chi phí sản xuất?",
      "answerBullets": [
        "BOM (Bill of Materials – Định mức NVL): Trả lời 'CẦN NHỮNG GÌ & BAO NHIÊU?' → danh sách NVL/bán thành phẩm tạo nên 1 đơn vị thành phẩm.",
        "Routing (Quy trình công nghệ): Trả lời 'LÀM THẾ NÀO, Ở ĐÂU & MẤT BAO LÂU?' → chuỗi công đoạn, Work Center và thời gian định mức (Duration).",
        "Cách ERP tính giá thành: Chi phí NVL trực tiếp (từ BOM × giá xuất kho NVL) + Chi phí nhân công & SX chung (từ Routing × đơn giá giờ máy/nhân công tại Work Center) = Tổng chi phí lệnh SX."
      ]
    },
    {
      "id": "TL-13",
      "group": "N3",
      "badge": "Câu 13/20",
      "title": "Câu 13: Tác động của Goods Issue (GI) trong bán hàng",
      "question": "Phân tích tác động của bước Xuất kho giao hàng (Goods Issue) trong O2C đối với Quản lý kho và Tài chính kế toán.",
      "answerBullets": [
        "Tác động Kho (WM/Inventory): Trừ giảm số lượng tồn kho thực tế (On-hand), chuyển quyền sở hữu/rủi ro hàng hóa khỏi kho, cập nhật Document Flow của SO và Outbound Delivery.",
        "Tác động Tài chính (FI – SAP / ghi nhận tức thời): Tự động sinh bút toán ghi giảm tài sản hàng tồn kho và ghi tăng Giá vốn hàng bán: Nợ TK 632 (COGS) / Có TK 155/156. *(Ghi chú Odoo 20 Perpetual at invoicing: bút toán giá vốn được chốt lúc xác nhận hóa đơn bán).* "
      ]
    },
    {
      "id": "TL-14",
      "group": "N4",
      "badge": "Câu 14/20",
      "title": "Câu 14: Tích hợp Logistics – Finance & cập nhật tự động AR/AP",
      "question": "ERP tích hợp Logistics và Tài chính như thế nào? Giải thích cơ chế tự động cập nhật AR và AP.",
      "answerBullets": [
        "Cơ chế tích hợp: Mỗi giao dịch vật tư/bán/mua được ánh xạ tự động sang tài khoản kế toán qua cấu hình định khoản (Valuation Class, Account Determination) mà kế toán không phải nhập tay lại.",
        "Liên kết Sub-ledger ↔ Reconciliation Account: Mỗi khách hàng/NCC có 1 sổ phụ riêng (Sub-ledger). Khi xuất hóa đơn bán, hệ thống tự ghi Nợ sổ phụ KH và đồng bộ lên TK tổng hợp Reconciliation Account 131 (AR) trên Sổ cái GL. Tương tự hóa đơn mua cập nhật AP (TK 331)."
      ]
    },
    {
      "id": "TL-15",
      "group": "N4",
      "badge": "Câu 15/20",
      "title": "Câu 15: 3 phương pháp định giá tồn kho trên Odoo",
      "question": "Trình bày Standard Price, Average Price (AVCO), FIFO trên Odoo. Khi giá thị trường biến động mạnh, phương pháp nào phản ánh tồn kho sát thực tế nhất?",
      "answerBullets": [
        "Standard Price: Giá cố định cài tay → dễ lập kế hoạch nhưng xa rời giá thị trường.",
        "Average Price (AVCO): Bình quân gia quyền tự tính lại sau mỗi lần nhập → làm mượt biến động nhưng bị trễ giá.",
        "FIFO (First-In, First-Out): Nhập trước xuất trước — lô cũ tính vào COGS trước, lô mới nhất nằm lại trong kho.",
        "Kết luận khi giá biến động mạnh: FIFO phản ánh giá trị tồn kho cuối kỳ SÁT THỰC TẾ THỊ TRƯỜNG NHẤT vì hàng tồn còn lại chính là các lô mua gần đây nhất."
      ]
    },
    {
      "id": "TL-16",
      "group": "N4",
      "badge": "Câu 16/20",
      "title": "Câu 16: Hiệu ứng Silo với tồn kho bán lẻ đa chi nhánh",
      "question": "'Hiệu ứng Silo' ảnh hưởng thế nào đến kiểm soát tồn kho chuỗi bán lẻ? ERP giải quyết tình trạng 'nơi thừa, nơi thiếu' ra sao?",
      "answerBullets": [
        "Ảnh hưởng Silo: Các chi nhánh lưu tồn kho Excel riêng, không thấy nhau → CH A cháy hàng mất khách, CH B ứ đọng hết mốt, trụ sở vẫn tiếp tục mua mới thừa thãi.",
        "ERP giải quyết bằng 3 cơ chế: (1) Real-time Inventory Visibility toàn chuỗi theo Plant/Storage Location; (2) Điều chuyển nội bộ (Inter-branch Transfer) từ nơi thừa sang nơi thiếu; (3) Hoạch định tái đặt hàng tập trung (Reordering/MRP) gom đơn tối ưu."
      ]
    },
    {
      "id": "TL-17",
      "group": "N5",
      "badge": "Câu 17/20",
      "title": "Câu 17: Tầm quan trọng BPMN & 3 ký hiệu cốt lõi (kèm 3 cổng)",
      "question": "Tại sao kỹ năng BPMN quan trọng với chuyên viên triển khai ERP? Nêu ý nghĩa Hình tròn, Hình chữ nhật, Hình thoi.",
      "answerBullets": [
        "Tầm quan trọng: Ngôn ngữ giao tiếp chung giữa Business và IT; phân tích hiện trạng As-Is & thiết kế To-Be (BPR) trước khi cấu hình; làm tài liệu SOP đào tạo.",
        "Hình tròn (Event): Viền mảnh = Start, viền đôi = Intermediate, viền đậm = End.",
        "Hình chữ nhật bo góc (Activity/Task): Một bước công việc (Động từ + Danh từ).",
        "Hình thoi (Gateway): XOR (X – chỉ 1 nhánh), OR (O – 1 hoặc nhiều nhánh), AND (+ – song song tất cả)."
      ]
    },
    {
      "id": "TL-18",
      "group": "N5",
      "badge": "Câu 18/20",
      "title": "Câu 18: Cloud ERP vs On-Premise cho doanh nghiệp SME",
      "question": "Phân tích ưu và nhược điểm Cloud ERP so với On-Premise đối với doanh nghiệp vừa và nhỏ (SME).",
      "answerBullets": [
        "Ưu điểm Cloud ERP cho SME: Chi phí ban đầu thấp (OPEX thay vì CAPEX), triển khai nhanh, không cần đội IT quản server, tự nâng cấp/bảo mật, truy cập mọi nơi qua Internet, dễ mở rộng user.",
        "Nhược điểm Cloud ERP: Khó tùy biến mã nguồn sâu bằng On-Premise, phụ thuộc Internet & nhà cung cấp (Vendor Lock-in), dữ liệu nằm trên hạ tầng bên thứ 3.",
        "Kết luận: Với vốn và đội IT hạn chế, Cloud ERP (VD: Odoo Online) tối ưu hơn On-Premise cho đại đa số SME."
      ]
    },
    {
      "id": "TL-19",
      "group": "N5",
      "badge": "Câu 19/20 • Trọng tâm AI",
      "title": "Câu 19: 02 ý tưởng AI tối ưu chuỗi cung ứng trên dữ liệu ERP",
      "question": "Giả sử doanh nghiệp đã vận hành ERP thành công và có dữ liệu tập trung. Đề xuất 02 ý tưởng ứng dụng AI tối ưu chuỗi cung ứng.",
      "answerBullets": [
        "Ý tưởng 1 — AI Demand Forecasting & Dynamic Safety Stock: Lấy dữ liệu lịch sử SD + Inventory + mùa vụ → Predictive Analytics (Supervised/Time-series, như SAP Analytics Cloud MAPE 1.94%) → tự đề xuất Safety Stock & lịch MRP tối ưu, giảm đồng thời đứt hàng và tồn kho đọng vốn.",
        "Ý tưởng 2 — AI Supplier Risk & Performance Analytics: Lấy lịch sử PO + thời gian giao thực từ GR + tỷ lệ lỗi QM + giá Invoice → ML chấm điểm tín nhiệm NCC real-time, cảnh báo trễ hẹn/tăng giá bất thường để gợi ý NCC dự phòng.",
        "Ý tưởng dự phòng: Chatbot NLP giảm learning curve cho người dùng ERP hoặc Predictive Maintenance tại Work Center."
      ]
    },
    {
      "id": "TL-20",
      "group": "N5",
      "badge": "Câu 20/20",
      "title": "Câu 20: Làm sạch dữ liệu (Data Cleaning) & hậu quả sai Master Data",
      "question": "Phân tích tầm quan trọng của Data Cleaning trước khi đưa dữ liệu vào ERP mới. Điều gì xảy ra nếu Master Data sai lệch ngay từ đầu?",
      "answerBullets": [
        "Nguyên tắc sống còn: GIGO (Garbage In, Garbage Out) — dữ liệu đầu vào sai thì mọi tự động hóa và báo cáo đều sai.",
        "3 hậu quả nghiêm trọng nếu Master Data sai: (1) Sai lệch dây chuyền toàn hệ thống (sai đơn vị tính / BOM → sai MRP, SX và giá thành); (2) Rủi ro tài chính & công nợ (trùng KH/NCC → thanh toán trùng, sai Valuation Class → hạch toán sai BCTC); (3) Dự án ERP thất bại vì người dùng mất niềm tin và quay lại Excel."
      ]
    }
  ]
};
