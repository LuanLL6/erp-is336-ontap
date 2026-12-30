# Lộ Trình Ôn Tập 6 Ngày Chinh Phục 10/10 Môn ERP (IS336 – UIT)

> **Cấu trúc đề thi chính thức:** 75 phút • Đóng tài liệu • **Phần 1:** ~35 câu Trắc nghiệm (7đ) • **Phần 2:** Tự luận & Case Study (3đ).
> **Nguyên tắc vàng cho đề đóng:** Học theo **sơ đồ luồng + từ khóa tiếng Anh + bảng đối chiếu Nợ/Có**, học xong mảng nào cày sạch 100% trắc nghiệm mảng đó trên Web Quiz ngay lập tức.

---

## Phiên Bản Chuẩn (6 Ngày)

### Ngày 1 — Mảng 1 & 2: Nền Tảng, Cấu Trúc SAP & Dữ Liệu ERP
- **Đọc & ghi nhớ:**
  - [01_Nen_tang_va_Kien_truc_ERP.md](01_TONG_HOP_5_MANG_DE_CUONG/01_Nen_tang_va_Kien_truc_ERP.md)
  - [02_Du_lieu_trong_ERP.md](01_TONG_HOP_5_MANG_DE_CUONG/02_Du_lieu_trong_ERP.md)
- **Trọng tâm bắt buộc thuộc:**
  - [ ] Information Silos (Ốc đảo thông tin) & cách ERP xóa bỏ.
  - [ ] Lịch sử: MRP → MRP II → ERP → ERP II / Cloud ERP.
  - [ ] Kiến trúc 3 lớp (Presentation – Application – Database).
  - [ ] Cấu trúc tổ chức SAP: `Client → Company Code → Plant → Storage Location` (tại sao 1 Plant chỉ thuộc 1 Company Code).
  - [ ] Phân biệt 3 loại dữ liệu: Organizational Data, Master Data, Transaction Data (Header vs Line Items).
  - [ ] Ít nhất 4 views của Material Master & bộ phận phụ trách.
- **Tự luận:** Học thuộc khung ý **Câu 1 → Câu 8** trong [01_Giai_Chi_Tiet_20_Cau_Tu_Luan_Thay.md](02_CHUYEN_SAU_TU_LUAN_VA_DINH_KHOAN/01_Giai_Chi_Tiet_20_Cau_Tu_Luan_Thay.md).
- **Trắc nghiệm:** Mở `03_WEB_QUIZ_ON_TAP/index.html` → Luyện **Mảng 1 & Mảng 2** đến khi đạt **≥ 90%**.

---

### Ngày 2 — Mảng 3: 3 Quy Trình Nghiệp Vụ Tích Hợp (P2P, O2C, Production)
- **Đọc & ghi nhớ:**
  - [03_Quy_trinh_Nghiep_vu_Tich_hop.md](01_TONG_HOP_5_MANG_DE_CUONG/03_Quy_trinh_Nghiep_vu_Tich_hop.md)
- **Trọng tâm bắt buộc thuộc:**
  - [ ] **Procure-to-Pay (Mua hàng):** PR → PO → GR → Invoice Verification (**3-way match**: PO + GR + Invoice) → Payment.
  - [ ] **Order-to-Cash (Bán hàng):** Inquiry/Quotation → Sales Order (SO) → Picking/Packing → Goods Issue (GI) → Billing/Invoice → Payment.
  - [ ] Phân biệt **Sell-from-stock (MTS)** vs **Configure-to-order / Make-to-order (CTO/MTO)**.
  - [ ] **Production (Sản xuất):** BOM, Routing, Work Center, SOP → MPS → MRP → Production Order.
  - [ ] Bảng nhận diện **chứng từ nào tác động Kho, chứng từ nào sinh bút toán Kế toán** (câu hỏi gài bẫy số 1!).
- **Tự luận:** Học thuộc khung ý **Câu 9 → Câu 13**.
- **Trắc nghiệm:** Web Quiz → Luyện **Mảng 3** đạt **≥ 90%**.

---

### Ngày 3 — Mảng 4: Tài Chính, Kế Toán Tích Hợp & Định Giá Kho Odoo
- **Đọc & luyện tay (bắt buộc tự viết giấy, không chỉ đọc bằng mắt):**
  - [04_Tai_chinh_Ke_toan_va_Kho_Odoo.md](01_TONG_HOP_5_MANG_DE_CUONG/04_Tai_chinh_Ke_toan_va_Kho_Odoo.md)
  - [02_Cam_nang_Dinh_khoan_va_COGS.md](02_CHUYEN_SAU_TU_LUAN_VA_DINH_KHOAN/02_Cam_nang_Dinh_khoan_va_COGS.md)
- **Trọng tâm bắt buộc thuộc:**
  - [ ] Quy tắc Nợ/Có của 4 nhóm TK (Tài sản, Nguồn vốn, Doanh thu, Chi phí).
  - [ ] Bút toán tự động khi: Nhập kho NVL (GR), Xuất kho SX, Nhập kho thành phẩm, Xuất kho bán hàng (GI – ghi nhận giá vốn 632), Xuất hóa đơn bán hàng (ghi nhận doanh thu 511 & phải thu 131), Nhận hóa đơn NCC (phải trả 331).
  - [ ] Tích hợp Logistics ↔ Finance (AR/AP & Reconciliation Account).
  - [ ] Ý nghĩa Bảng Cân đối Kế toán (Balance Sheet) & Báo cáo KQHĐKD (Income Statement).
  - [ ] 3 phương pháp định giá tồn kho trên **Odoo**: **Standard Price**, **Average Price (AVCO)**, **FIFO** — giải thích vì sao FIFO sát giá thị trường nhất khi giá biến động mạnh.
- **Tự luận:** Học thuộc khung ý **Câu 14 → Câu 16** + tự làm lại không nhìn đáp án toàn bộ bài tập định khoản.
- **Trắc nghiệm:** Web Quiz → Luyện **Mảng 4** đạt **≥ 90%**.

---

### Ngày 4 — Mảng 5: Triển Khai ERP, Vẽ BPMN (3 cổng) & Ứng Dụng AI/Big Data
- **Đọc & luyện tay:**
  - [05_Trien_khai_BPMN_va_CaseStudy_AI.md](01_TONG_HOP_5_MANG_DE_CUONG/05_Trien_khai_BPMN_va_CaseStudy_AI.md)
  - [03_Luyen_Case_Study_va_Ve_BPMN.md](02_CHUYEN_SAU_TU_LUAN_VA_DINH_KHOAN/03_Luyen_Case_Study_va_Ve_BPMN.md)
  - [05_Du_Doan_De_Tu_Luan_Cuoi_Ky_Va_Giai_Chi_Tiet_AI.md](02_CHUYEN_SAU_TU_LUAN_VA_DINH_KHOAN/05_Du_Doan_De_Tu_Luan_Cuoi_Ky_Va_Giai_Chi_Tiet_AI.md) — **BẮT BUỘC ĐỌC KỸ!** (6 đề dự đoán: RetailMart, AI/ML + SAP Analytics Cloud, Sản xuất Odoo 20, Tính toán MPS, BPMN 3 cổng, Barcode/RFID & API).
- **Trọng tâm bắt buộc thuộc:**
  - [ ] **CSFs** (Đặc biệt: sự ủng hộ lãnh đạo cấp cao, quản trị thay đổi, đào tạo người dùng, **Data Cleaning**).
  - [ ] **Cloud ERP vs On-premise** cho doanh nghiệp SME (ưu/nhược điểm).
  - [ ] **Kỹ năng vẽ BPMN chuẩn bằng tay:** Vòng tròn (Start/End Event), Hình chữ nhật bo góc (Activity/Task), Hình thoi (**3 cổng XOR / OR / AND**), Swimlane (Phòng ban), Mũi tên luồng tuần tự & luồng thông điệp.
  - [ ] **Tư duy AI/Big Data trong ERP:** Khung 5 bước + 4 loại AI + 3 nhánh ML + Predictive Analytics Pipeline (từ `Artificial_Intelligence_in_ERP.pdf`).
  - [ ] **Odoo 20 & Barcode/RFID:** `Perpetual (at invoicing)`, `JSON-2 API`, `Automation Rules`, `Webhook/n8n`, `Barcode` vs `RFID`.
- **Tự luận:** Học thuộc khung ý **Câu 17 → Câu 20** + tự vẽ tay 2 sơ đồ BPMN mẫu.
- **Trắc nghiệm:** Web Quiz → Luyện **Mảng 5** đạt **≥ 90%**.

---

### Ngày 5 — Thực Chiến Tổng Hợp (Bấm Giờ 75 Phút Như Thi Thật)
- [ ] Làm nghiêm túc **2 đề mẫu UIT** (`raw/DE_THI_THAM_KHAO/ERP_de1.pdf` và `2021-2022_IS336_132.pdf` — đã tích hợp chế độ **Đề thi thật UIT** ngay trên Web Quiz!) trong điều kiện đóng tài liệu, bấm giờ 75 phút.
- [ ] Tự chấm chéo và ghi điểm vào `MEMORY.md`.
- [ ] Luyện viết trọn vẹn **Case Study RetailMart & câu AI cuối kỳ** trong [05_Du_Doan_De_Tu_Luan_Cuoi_Ky_Va_Giai_Chi_Tiet_AI.md](02_CHUYEN_SAU_TU_LUAN_VA_DINH_KHOAN/05_Du_Doan_De_Tu_Luan_Cuoi_Ky_Va_Giai_Chi_Tiet_AI.md) (và [03_Luyen_Case_Study_va_Ve_BPMN.md](02_CHUYEN_SAU_TU_LUAN_VA_DINH_KHOAN/03_Luyen_Case_Study_va_Ve_BPMN.md)) trong tối đa 25 phút/bài.

---

### Ngày 6 — Khóa Chặt Điểm 10/10 & Ôn Nhẩm Trước Giờ Thi
- [ ] Mở Web Quiz → vào chế độ **Sổ Tay Câu Sai (Mistake Bank)** → làm lại đến khi **0 câu tồn đọng**.
- [ ] Thi thử 2 đề **Chuẩn Đề Cương (35 câu – 75 phút)** trên Web Quiz đạt **≥ 33/35 câu (≥ 9.4/10)**.
- [ ] Đọc nhẩm 1 lượt [04_CheatSheet_Truoc_Gio_Thi.md](02_CHUYEN_SAU_TU_LUAN_VA_DINH_KHOAN/04_CheatSheet_Truoc_Gio_Thi.md) (30 phút trước khi vào phòng thi).

---

## Phiên Bản Nén Cấp Tốc (Nếu Chỉ Còn 4 Ngày)
- **Ngày 1:** Mảng 1 + 2 + 3 (Câu TL 1–13 + Quiz Mảng 1–3).
- **Ngày 2:** Mảng 4 (Định khoản + COGS + Odoo Costing + Câu TL 14–16 + Quiz Mảng 4).
- **Ngày 3:** Mảng 5 (CSFs + Cloud + BPMN + AI + Câu TL 17–20 + Case Study + Quiz Mảng 5).
- **Ngày 4:** Thi thử 2 đề 35 câu + Diệt sạch Mistake Bank + Đọc CheatSheet.
