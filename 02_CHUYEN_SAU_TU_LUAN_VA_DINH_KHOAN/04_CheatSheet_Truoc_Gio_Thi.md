# CHEATSHEET 1 TRANG — ÔN NHẨM 30 PHÚT TRƯỚC GIỜ THI (ĐỀ ĐÓNG 75 PHÚT)

> **Cấu trúc đề:** ~35 câu Trắc nghiệm (7đ – làm tối đa 40 phút) + Tự luận & Case Study (3đ – dành 30 phút viết + 5 phút rà lại).

---

## 1. NỀN TẢNG & CẤU TRÚC TỔ CHỨC SAP
- **Information Silos:** Mỗi phòng dùng phần mềm/Excel riêng → trùng lặp, sai lệch, trễ thông tin. ERP giải quyết bằng **1 CSDL tập trung duy nhất (Single Source of Truth)** + cập nhật **Real-time**.
- **Lịch sử ERP:** `1960s Inventory Control` → `1970s MRP` (NVL: MPS + BOM + Tồn kho) → `1980s MRP II` (+ Năng lực SX + Tài chính nhà máy) → `1990s ERP` (Toàn DN) → `2000s+ Cloud ERP / AI / BI / SCM / CRM`.
- **Kiến trúc 3 lớp:** `Presentation` (Giao diện: SAP GUI/Fiori/Web) ↔ `Application` (Logic nghiệp vụ, phân quyền) ↔ `Database` (Lưu trữ tập trung: HANA/PostgreSQL).
- **Phân cấp SAP:** `Client` (Tập đoàn) → `Company Code` (Pháp nhân lập BCTC) → `Plant` (Nhà máy/Chi nhánh định giá kho) → `Storage Location` (Vị trí kho vật lý).
  - **LUẬT CỨNG:** **1 Plant CHỈ thuộc 1 Company Code duy nhất** (để hạch toán tồn kho & lập BCTC đúng 1 pháp nhân).

## 2. 3 LOẠI DỮ LIỆU & CHỨNG TỪ
- **Org Data** *(Cấu trúc pháp lý/vận hành – rất ít đổi)*: Client, Company Code, Plant, Storage Location.
- **Master Data** *(Dùng chung nhiều quy trình – ít đổi)*: Material Master, Customer, Vendor, BOM, Routing, Work Center.
  - **Material Master phức tạp nhất** vì mọi phòng ban đều dùng → chia thành **Views**: *Basic Data (Kỹ thuật), Purchasing (MM), Sales (SD), MRP (PP), Accounting (FI), Storage (WM)*.
- **Transaction Data** *(Phát sinh hàng ngày – đổi liên tục)*: SO, PO, GR, GI, Invoice, Production Order.
  - Chia 2 phần: **Header** (chung cả đơn: số đơn, ngày, KH, tiền tệ) & **Line Items** (riêng từng dòng: mã hàng, SL, giá, Plant, ngày giao).
- **Data Cleaning:** Nguyên tắc **GIGO** (*Garbage In, Garbage Out*) → sai Master Data làm sai MRP, công nợ và BCTC.

## 3. 3 QUY TRÌNH TÍCH HỢP & BÚT TOÁN TỰ ĐỘNG (MỎ ĐIỂM!)
- **Mua hàng (P2P):** `PR` *(ko kho, ko FI)* → `PO` *(ko kho, ko FI)* → **`GR`** *(+Kho, Nợ 152/156 / Có GR-IR)* → **`Invoice Verification`** *(**3-way match: PO = GR = Invoice**; Nợ GR-IR, Nợ 133 / Có 331)* → **`Payment`** *(Nợ 331 / Có 111/112)*.
- **Bán hàng (O2C):** `Quotation` → `SO` *(kiểm tra ATP & tín dụng; ko FI)* → **`Goods Issue (GI)`** *(-Kho, **Nợ 632 COGS / Có 155/156**)* → **`Billing/Invoice`** *(**Nợ 131 AR / Có 511, Có 3331**)* → **`Payment`** *(Nợ 111/112 / Có 131)*.
  - **Sell-from-Stock (MTS):** SX theo dự báo, giao nhanh từ kho. **Configure-to-Order (CTO):** Nhận SO rồi mới SX theo cấu hình riêng, giảm tồn kho TP nhưng lead time dài.
- **Sản xuất (PP):** **BOM** (*Cần NVL gì & bao nhiêu* → CP NVL trực tiếp) + **Routing** (*Công đoạn nào, tại Work Center nào, mất bao lâu* → CP Nhân công & SX chung) = **Tổng Chi phí Sản xuất**.

## 4. KẾ TOÁN & ĐỊNH GIÁ KHO ODOO
- **Quy tắc Nợ/Có:** **Tài sản (1,2) & Chi phí (6,8): Tăng Nợ – Giảm Có** | **Nguồn vốn (3,4) & Doanh thu (5,7): Tăng Có – Giảm Nợ**. *(Riêng 214 Hao mòn TSCĐ ghi ngược: Tăng Có)*.
- **Tích hợp Logistics ↔ FI:** Dùng **Sub-ledger** (Sổ phụ KH/NCC) liên kết tự động lên **Reconciliation Account** (TK 131 AR / TK 331 AP) trên Sổ cái GL.
- **BCTC:** **Bảng CĐKT** (*Tại 1 thời điểm:* Tài sản = Nợ phải trả + VCSH) | **Báo cáo KQHĐKD** (*Trong 1 kỳ:* Doanh thu − Chi phí = Lợi nhuận).
- **Odoo Costing Methods:**
  - `Standard Price`: Giá cố định cài tay → xa rời thị trường.
  - `Average Price (AVCO)`: Bình quân gia quyền sau mỗi lần nhập → làm mượt nhưng trễ khi giá biến động mạnh.
  - **`FIFO`** *(Nhập trước – Xuất trước)*: **Phản ánh giá trị tồn kho cuối kỳ sát thực tế thị trường nhất khi giá biến động mạnh!**

## 5. TRIỂN KHAI ERP, BPMN & AI
- **CSFs hàng đầu:** **1. Sự ủng hộ Lãnh đạo cấp cao** (nguồn lực, giải quyết xung đột liên phòng ban, dẫn dắt Change Management), 2. Quản trị thay đổi, 3. Đào tạo người dùng, 4. Data Cleaning, 5. BPR & hạn chế tùy biến.
- **Cloud ERP vs On-premise (SME):** Cloud thắng về chi phí ban đầu thấp (OPEX), triển khai nhanh, tự nâng cấp, truy cập mọi nơi → **tối ưu cho SME**; hạn chế tùy biến sâu & phụ thuộc Internet/NCC.
- **Ký hiệu BPMN:** **Hình tròn** = Sự kiện (*mảnh: Start, đôi: Intermediate, đậm: End*); **Hình chữ nhật bo góc** = Hoạt động (*Động từ + Danh từ*); **Hình thoi** = Điểm quyết định (**XOR `X`**: chỉ 1 nhánh; **OR `O`**: 1 hoặc nhiều nhánh; **AND `+`**: song song tất cả nhánh). Luôn vẽ thêm **Swimlanes** phân chia phòng ban & mũi tên nét đứt cho giao tiếp đối tác ngoài!
- **Odoo 20 & Barcode/RFID:** `Perpetual (at invoicing)` (xác nhận hóa đơn bán tự sinh COGS) • `Bill Control = Received quantities` (3-way match) • `MTO` nối SO → MO • `Reordering Rule (Min/Max)` • `Backorder` • `Scrap` • `Return/Credit Note` • **`JSON-2 API`** (`POST /json/2/<model>/<method>` + Bearer key) • **Barcode** (quét từng mã, rẻ) vs **RFID** (đọc nhiều từ xa bằng sóng vô tuyến).
- **Khung 5 bước ăn trọn câu tự luận AI:** `(1) Pain point` → `(2) Dữ liệu đầu vào ERP` → `(3) Kỹ thuật AI/ML` (*Supervised/Time-series*, *Unsupervised/Anomaly*, *NLP Chatbot*, *Reinforcement*) → `(4) Đầu ra & KPI` *(VD: SAC MAPE 1.94%, tồn kho chiếm 50–80% TS ngắn hạn)* → `(5) Data Cleaning/GIGO, bảo mật, ROI & Change Management`.
- **2 Ý tưởng AI ruột:** (1) *AI Demand Forecasting & Dynamic Safety Stock* (từ SD + Inventory), (2) *AI Supplier Risk Scoring / Anomaly Detection* (từ PO + GR + QM + Invoice).
