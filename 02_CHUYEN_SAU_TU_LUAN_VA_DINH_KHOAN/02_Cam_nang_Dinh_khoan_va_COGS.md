# Cẩm Nang Định Khoản Kế Toán & Tính Giá Xuất Kho (COGS / Odoo Costing)

> **Dùng cho:** Câu trắc nghiệm định khoản (Mảng 4) & bài tập tính giá xuất kho / định giá tồn kho (Câu 14, 15).
> **Nguồn đối chiếu:** `Kế toán trong ERP.pdf`, `Bai_tap_dinh_khoan.docx`, `BAI_TAP_DINH_KHOAN_KE_TOAN.docx` (Thông tư 200).

---

## 1. Bảng Hệ Thống Tài Khoản Rút Gọn Bắt Buộc Thuộc (16 Tài Khoản Vàng)

| Nhóm | Số TK | Tên Tài khoản | Tăng ghi | Giảm ghi | Xuất hiện ở đâu trong ERP? |
| :--- | :---: | :--- | :---: | :---: | :--- |
| **Tài sản** | `111` | Tiền mặt | Nợ | Có | Thanh toán / Thu tiền (FI) |
| **Tài sản** | `112` | Tiền gửi ngân hàng | Nợ | Có | Chuyển khoản NCC / KH (FI) |
| **Tài sản** | `131` | Phải thu khách hàng (**AR**) | Nợ | Có | Xuất hóa đơn bán hàng (SD → FI) |
| **Tài sản** | `133` | Thuế GTGT được khấu trừ (đầu vào) | Nợ | Có | Hóa đơn mua hàng (MM → FI) |
| **Tài sản** | `152` | Nguyên liệu, vật liệu | Nợ | Có | Nhập kho NVL (GR) / Xuất SX (MM/PP) |
| **Tài sản** | `153` | Công cụ, dụng cụ (CCDC) | Nợ | Có | Nhập/xuất CCDC |
| **Tài sản** | `154` | Chi phí SXKD dở dang (WIP) | Nợ | Có | Tập hợp chi phí SX → Tính giá thành (PP) |
| **Tài sản** | `155` | Thành phẩm | Nợ | Có | Nhập kho TP từ SX / Xuất bán (PP/SD) |
| **Tài sản** | `156` | Hàng hóa | Nợ | Có | Mua thương mại / Xuất bán (MM/SD) |
| **Tài sản** | `211` / `214` | TSCĐ hữu hình / Hao mòn TSCĐ *(214 ghi ngược: Tăng Có, Giảm Nợ)* | Nợ *(211)* | Có *(211)* | Mua sắm & Khấu hao tài sản |
| **Nguồn vốn** | `331` | Phải trả cho người bán (**AP**) | Có | Nợ | Hóa đơn NCC (MM → FI) |
| **Nguồn vốn** | `3331` | Thuế GTGT phải nộp (đầu ra) | Có | Nợ | Hóa đơn bán hàng (SD → FI) |
| **Nguồn vốn** | `334` / `338` | Phải trả người lao động / BHXH-BHYT-KPCĐ | Có | Nợ | Tính lương & trích bảo hiểm (HR → FI) |
| **Nguồn vốn** | `341` / `411` | Vay và nợ thuê tài chính / Vốn đầu tư CSH | Có | Nợ | Vay ngân hàng / Góp vốn |
| **Doanh thu** | `511` | Doanh thu bán hàng và cung cấp dịch vụ | Có | Nợ | Xuất hóa đơn bán hàng (SD → FI) |
| **Chi phí** | `621, 622, 627` | CP NVL trực tiếp / Nhân công TT / SX chung | Nợ | Có | Xuất SX, lương SX, khấu hao phân xưởng |
| **Chi phí** | `632` | **Giá vốn hàng bán (COGS)** | Nợ | Có | **Xuất kho giao hàng (Goods Issue – SD)** |
| **Chi phí** | `641` / `642` | Chi phí bán hàng / Chi phí quản lý DN | Nợ | Có | Lương, điện nước, khấu hao khối bán hàng/VP |

---

## 2. 10 Mẫu Bút Toán Kinh Điển Trong Bài Tập & Đề Thi ERP

### A. Nhóm Giao dịch Tiền & Nguồn vốn (Trích từ `Bai_tap_dinh_khoan.docx`)
1. **Rút tiền gửi ngân hàng nhập quỹ tiền mặt (80.000):**
   - `Nợ TK 111: 80.000` / `Có TK 112: 80.000`
2. **Nhận vốn góp bằng TSCĐ hữu hình (500.000):**
   - `Nợ TK 211: 500.000` / `Có TK 411: 500.000`
3. **Vay ngân hàng trả nợ cho người bán (4.000.000):**
   - `Nợ TK 331: 4.000.000` / `Có TK 341: 4.000.000`
4. **Chi tiền mặt trả lương nhân viên (10.000):**
   - `Nợ TK 334: 10.000` / `Có TK 111: 10.000`

### B. Nhóm Quy trình Mua Hàng (Procure-to-Pay)
5. **Mua hàng hóa/NVL nhập kho, giá chưa thuế 100.000, VAT 10% (10.000), chưa thanh toán NCC:**
   - `Nợ TK 156 (hoặc 152): 100.000`
   - `Nợ TK 1331: 10.000`
   - `Có TK 331: 110.000`
   *(Chú ý: Nếu thanh toán 1 phần tiền mặt 100.000, còn nợ 120.000 trên tổng 220.000 → `Nợ 156: 200.000, Nợ 1331: 20.000 / Có 111: 100.000, Có 331: 120.000`).*
6. **Chi phí vận chuyển NVL về kho (2.200.000 chưa thuế + VAT 5% = 110.000, trả tiền mặt 2.310.000):**
   - Nguyên tắc: **Chi phí vận chuyển mua hàng được cộng thẳng vào giá gốc hàng nhập kho (`152/156`)!**
   - `Nợ TK 152: 2.200.000`
   - `Nợ TK 1331: 110.000`
   - `Có TK 111: 2.310.000`
7. **Thanh toán nợ cho Nhà cung cấp bằng chuyển khoản (50.000):**
   - `Nợ TK 331: 50.000` / `Có TK 112: 50.000`

### C. Nhóm Quy trình Sản Xuất (Production – Trích từ `BAI_TAP_DINH_KHOAN_KE_TOAN.docx`)
8. **Xuất kho NVL cho sản xuất (Trực tiếp SX: 64.650.000; Quản lý phân xưởng: 21.550.000):**
   - `Nợ TK 621: 64.650.000`
   - `Nợ TK 627: 21.550.000`
   - `Có TK 152: 86.200.000`
   *(Nếu theo mô hình ERP rút gọn quốc tế/SAP, có thể ghi thẳng `Nợ TK 154 (WIP) / Có TK 152`).*
9. **Kết chuyển chi phí SX sang 154 và Nhập kho Thành phẩm hoàn thành:**
   - Kết chuyển: `Nợ TK 154` / `Có TK 621`, `Có TK 622`, `Có TK 627`.
   - Công thức Giá thành:
     $$\text{Tổng giá thành TP} = \text{CP dở dang đầu kỳ} + \text{Tổng CP phát sinh trong kỳ (621+622+627)} - \text{CP dở dang cuối kỳ}$$
   - Nhập kho Thành phẩm: `Nợ TK 155` / `Có TK 154`.

### D. Nhóm Quy trình Bán Hàng (Order-to-Cash) — BẮT BUỘC NHỚ 2 BÚT TOÁN ĐÔI!
10. **Khi bán hàng xuất kho cho khách (Giá vốn 60tr, Giá bán chưa thuế 100tr, VAT 10%, chưa thu tiền):**
    - **Bút toán 1 – Ghi nhận Giá vốn (tại bước Goods Issue – GI):**
      - `Nợ TK 632 (Giá vốn hàng bán): 60.000.000`
      - `Có TK 155/156 (Thành phẩm / Hàng hóa): 60.000.000`
    - **Bút toán 2 – Ghi nhận Doanh thu (tại bước Billing / Invoice):**
      - `Nợ TK 131 (Phải thu khách hàng): 110.000.000`
      - `Có TK 511 (Doanh thu bán hàng): 100.000.000`
      - `Có TK 3331 (Thuế GTGT phải nộp): 10.000.000`
    - **Bút toán 3 – Khi khách trả tiền chuyển khoản (Payment):**
      - `Nợ TK 112: 110.000.000` / `Có TK 131: 110.000.000`

---

## 3. Bài Tập Mẫu Tính Giá Xuất Kho (COGS) & Định Giá Tồn Kho (Standard / Average / FIFO)

**Đề bài giả định (Dạng hay ra trong Trắc nghiệm & Tự luận Odoo Costing):**
- Ngày 01/12: Tồn đầu kỳ **100 cái**, đơn giá **10.000đ** (Giá trị: 1.000.000đ).
- Ngày 05/12: Nhập kho **100 cái**, đơn giá **14.000đ** (Giá trị: 1.400.000đ).
- Ngày 10/12: Xuất bán **120 cái** (Goods Issue).
*(Giá tiêu chuẩn Standard Price cấu hình sẵn là 11.000đ/cái).*

**Tính Giá vốn hàng bán (COGS) ngày 10/12 và Giá trị tồn kho cuối kỳ (80 cái) theo 3 phương pháp Odoo:**

| Phương pháp | Cách tính Giá vốn xuất bán (120 cái – TK 632) | Giá trị Tồn kho cuối kỳ (80 cái – TK 156) | Nhận xét khi giá tăng mạnh (10k → 14k) |
| :--- | :--- | :--- | :--- |
| **1. Standard Price** *(11.000đ cố định)* | $120 \times 11.000 = \mathbf{1.320.000\text{đ}}$ | $80 \times 11.000 = \mathbf{880.000\text{đ}}$ | Lệch xa giá thị trường hiện tại (14.000đ). |
| **2. Average Price (AVCO)** *(Bình quân liên hoàn)* | Giá BQ sau ngày 05/12 = $\frac{1.000.000 + 1.400.000}{100 + 100} = 12.000\text{đ}$<br>COGS = $120 \times 12.000 = \mathbf{1.440.000\text{đ}}$ | $80 \times 12.000 = \mathbf{960.000\text{đ}}$ | Bị kéo xuống bởi lô cũ 10k, thấp hơn giá thị trường 14k. |
| **3. FIFO** *(Nhập trước – Xuất trước)* | Xuất hết 100 cái cũ (10k) + 20 cái mới (14k):<br>COGS = $100\times 10.000 + 20\times 14.000 = \mathbf{1.280.000\text{đ}}$ | Còn lại 80 cái của lô mới nhất (14k):<br>$80 \times 14.000 = \mathbf{1.120.000\text{đ}}$ | **Sát giá thị trường hiện tại nhất (14.000đ/cái)!** |

> **Kiểm tra nhanh:** Ở cả Average và FIFO, luôn nhớ định luật bảo toàn:
> $\text{Giá trị Tồn đầu} + \text{Giá trị Nhập} = \text{Giá vốn Xuất (COGS)} + \text{Giá trị Tồn cuối}$
> ($1.000.000 + 1.400.000 = 2.400.000 = 1.440.000 + 960.000 = 1.280.000 + 1.120.000$).
