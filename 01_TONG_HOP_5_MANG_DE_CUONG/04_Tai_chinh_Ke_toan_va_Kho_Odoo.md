# Mảng 4: Tài Chính, Kế Toán Tích Hợp & Quản Trị Kho Trên Odoo

> **Trọng tâm Đề cương:** Nguyên tắc kế toán cơ bản & 4 nhóm tài khoản • Bút toán tự động khi giao dịch kho (GR, GI SX, GI Bán hàng) • Tích hợp Logistics – Tài chính (AR/AP) • Ý nghĩa BCTC (Bảng CĐKT & Báo cáo KQHĐKD) • Định giá hàng tồn kho trên Odoo (`Standard Price`, `Average Price`, `FIFO`) • Silo Effect với tồn kho đa chi nhánh.
> **Liên hệ Tự luận tủ:** Câu 14, Câu 15, Câu 16.

---

## 1. Nguyên Tắc Kế Toán Cơ Bản & Phân Loại 4 Nhóm Tài Khoản

### Phương trình Kế toán nền tảng
$$\text{Tài sản (Assets)} = \text{Nợ phải trả (Liabilities)} + \text{Vốn chủ sở hữu (Equity)}$$
*(Hay gọi chung: **Tài sản = Nguồn vốn**; và Lợi nhuận = Doanh thu − Chi phí sẽ kết chuyển vào Vốn chủ sở hữu).*

### Quy tắc ghi Nợ (Debit) – Có (Credit) bắt buộc thuộc lòng

| Nhóm Tài khoản | Đầu TK (VN – TT200) | Phát sinh TĂNG ghi | Phát sinh GIẢM ghi | Số dư cuối kỳ |
| :--- | :---: | :---: | :---: | :---: |
| **1. Tài sản** *(Assets)* | Đầu **1**, **2** (`111, 112, 131, 152, 155, 156, 211`) | **Nợ (Debit)** | **Có (Credit)** | Dư Nợ |
| **2. Nguồn vốn** *(Nợ phải trả & VCSH)* | Đầu **3**, **4** (`331, 3331, 341, 411, 421`) | **Có (Credit)** | **Nợ (Debit)** | Dư Có |
| **3. Doanh thu** *(Revenue)* | Đầu **5**, **7** (`511, 515, 711`) | **Có (Credit)** | **Nợ (Debit)** | Không có số dư cuối kỳ |
| **4. Chi phí** *(Expenses)* | Đầu **6**, **8** (`632, 641, 642, 635`) | **Nợ (Debit)** | **Có (Credit)** | Không có số dư cuối kỳ |

> **Mẹo nhớ siêu tốc 1 giây:**
> - **Tài sản & Chi phí (Đầu 1, 2, 6, 8):** **Tăng Nợ – Giảm Có**.
> - **Nguồn vốn & Doanh thu (Đầu 3, 4, 5, 7):** **Tăng Có – Giảm Nợ**.
> - **Nguyên tắc Ghi sổ kép (Double-Entry):** Mọi bút toán luôn có **Tổng Nợ = Tổng Có**.

---

## 2. Cơ Chế Tích Hợp Logistics ↔ Tài Chính & Bút Toán Tự Động Trong ERP

Trong ERP, kế toán viên **không cần tự tay nhập lại** phiếu nhập/xuất kho vào sổ kế toán. Nhờ cơ chế **Account Determination** (dựa vào `Valuation Class` trong Material Master và `Movement Type` của giao dịch kho), ngay khi thủ kho nhấn *Post*:

| Giao dịch Logistics (MM / PP / SD) | Chứng từ Kho | Bút toán Kế toán (FI) tự động sinh ra | Ảnh hưởng BCTC |
| :--- | :--- | :--- | :--- |
| **1. Nhập kho NVL mua từ NCC** | Goods Receipt (GR) | **Nợ** TK `152` (NVL) / **Có** TK `GR/IR` (hoặc `331`) | Tăng Tài sản & Tăng Nợ phải trả |
| **2. Nhận Hóa đơn NCC** | Vendor Invoice (AP) | **Nợ** TK `GR/IR`, **Nợ** `133` (VAT) / **Có** TK `331` (Phải trả NCC) | Xác nhận công nợ AP chính thức |
| **3. Xuất kho NVL cho sản xuất** | Goods Issue to Production | **Nợ** TK `154` (CPSXKD dở dang) / **Có** TK `152` (NVL) | Chuyển đổi cơ cấu Tài sản |
| **4. Nhập kho Thành phẩm từ SX** | Goods Receipt from Production | **Nợ** TK `155` (Thành phẩm) / **Có** TK `154` (CPSXDD) | Chuyển đổi cơ cấu Tài sản |
| **5. Xuất kho giao hàng cho KH** | Goods Issue to Customer (GI) | **Nợ** TK `632` (Giá vốn hàng bán – COGS) / **Có** TK `155/156` | Tăng Chi phí (KQHDKD), Giảm TS (CĐKT) |
| **6. Xuất Hóa đơn bán hàng** | Customer Invoice (AR) | **Nợ** TK `131` (Phải thu KH) / **Có** TK `511` (Doanh thu), **Có** `3331` (VAT) | Tăng TS (Phải thu) & Tăng Doanh thu |

### Cơ chế Sổ phụ & Tài khoản Đối chiếu (Sub-ledger & Reconciliation Account – Câu 14)
- **Phải thu (Accounts Receivable – AR / TK 131):** Khi bộ phận Bán hàng (SD) xuất hóa đơn, hệ thống tự động ghi Nợ vào **Sổ phụ của từng Khách hàng cụ thể** (Customer Sub-ledger), đồng thời tự động cộng dồn thời gian thực lên **Tài khoản Tổng hợp đối chiếu (Reconciliation Account – 131)** trên Sổ cái (General Ledger – GL). Khi nhận tiền, hệ thống ghi Có tương ứng để xóa công nợ.
- **Phải trả (Accounts Payable – AP / TK 331):** Tương tự, khi bộ phận Mua hàng (MM) xác nhận hóa đơn NCC, hệ thống tự động ghi Có vào **Sổ phụ Nhà cung cấp** (Vendor Sub-ledger) và cập nhật tức thời lên **Tài khoản Đối chiếu 331** trên Sổ cái GL.

---

## 3. Ý Nghĩa 2 Báo Cáo Tài Chính Cơ Bản

| Báo cáo | Bản chất & Thời điểm | Cấu trúc chính | Ý nghĩa quản trị |
| :--- | :--- | :--- | :--- |
| **Bảng Cân Đối Kế Toán** *(Balance Sheet)* | Bức ảnh chụp nhanh (**tại một thời điểm** cụ thể, VD: 31/12/2026). | Tài sản = Nợ phải trả + Vốn chủ sở hữu. | Đánh giá **sức khỏe tài chính**, quy mô tài sản, khả năng thanh toán và đòn bẩy nợ của doanh nghiệp. |
| **Báo Cáo Kết Quả Hoạt Động Kinh Doanh** *(Income Statement / P&L)* | Đo lường kết quả (**trong một kỳ** kế toán, VD: Quý 4 hoặc Năm 2026). | Doanh thu − Giá vốn (COGS) = Lãi gộp; Lãi gộp − Chi phí hoạt động = Lợi nhuận thuần. | Đánh giá **hiệu quả sinh lời**, biên lợi nhuận và khả năng kiểm soát chi phí trong kỳ. |

---

## 4. Các Phương Pháp Định Giá Hàng Tồn Kho Trên Odoo (Costing Methods – Câu 15!)

Odoo hỗ trợ **3 phương pháp định giá hàng tồn kho (Costing Method)** cấu hình trên `Product Category`:

| Phương pháp | Cơ chế tính giá vốn | Ưu điểm | Nhược điểm |
| :--- | :--- | :--- | :--- |
| **1. Standard Price** *(Giá tiêu chuẩn)* | Dùng một **mức giá cố định** do doanh nghiệp thiết lập sẵn cho sản phẩm, không đổi theo giá nhập thực tế. | Đơn giản, ổn định, dễ lập ngân sách và phân tích chênh lệch giá (Price Variance). | **Không phản ánh giá thị trường thực tế**; chênh lệch giá mua phải hạch toán riêng. |
| **2. Average Price – AVCO** *(Giá bình quân gia quyền liên hoàn)* | Mỗi lần nhập kho mới, hệ thống tự tính lại đơn giá bình quân: $\text{Giá BQ mới} = \frac{\text{Giá trị tồn cũ} + \text{Giá trị nhập mới}}{\text{SL tồn cũ} + \text{SL nhập mới}}$. | Làm mượt (san phẳng) biến động giá ngắn hạn, tính tự động dễ dàng. | Khi giá thị trường biến động mạnh, giá tồn kho bị **"trễ" (làm mờ)** do pha trộn với giá các lô cũ. |
| **3. FIFO** *(First-In, First-Out – Nhập trước, Xuất trước)* | Hàng nhập vào kho trước sẽ được xuất bán (tính vào COGS) trước → **Hàng còn tồn lại cuối kỳ là các lô nhập gần đây nhất**. | **Phản ánh sát nhất giá trị thị trường hiện tại cho hàng tồn kho cuối kỳ**; phù hợp luồng hàng vật lý (thực phẩm, linh kiện, bán lẻ). | Phức tạp hơn khi theo dõi từng lớp giá (Valuation Layers); trong thời kỳ lạm phát có thể làm tăng lợi nhuận sổ sách (và thuế TNDN). |

> **Chốt điểm Câu 15 (Khi giá thị trường biến động mạnh, phương pháp nào phản ánh giá trị tồn kho sát thực tế nhất?):**
> - **Đáp án chắc chắn là FIFO!**
> - **Giải thích:** Vì theo FIFO, các lô hàng mua trước với mức giá cũ đã được xuất đi (tính vào giá vốn COGS) trước. Do đó, số hàng hóa **còn tồn lại trong kho cuối kỳ** chính là những lô hàng **vừa mới nhập gần đây nhất**, mang mức giá sát nhất với giá thị trường hiện hành. (Trong khi *Standard Price* đứng yên hoàn toàn, còn *Average Price* bị kéo lệch bởi giá bình quân của các lô cũ).

---

## 5. Hiệu Ứng Silo Với Tồn Kho Doanh Nghiệp Bán Lẻ Đa Chi Nhánh (Câu 16)
- **Vấn đề khi có Silo Effect:** Mỗi chi nhánh/cửa hàng quản lý kho bằng phần mềm/Excel cục bộ, không chia sẻ tồn kho theo thời gian thực → dẫn đến tình trạng **"nơi thừa, nơi thiếu"**: Chi nhánh A hết hàng mất khách (Stockout) trong khi Chi nhánh B tồn kho ứ đọng (Overstock) mà không biết để điều chuyển nội bộ; phòng Mua hàng đặt mua thêm lãng phí vốn lưu động.
- **Cách ERP giải quyết:**
  1. **Cơ sở dữ liệu tồn kho tập trung Real-time (Inventory Visibility):** Toàn hệ thống nhìn thấy ngay tồn kho từng mã SKU tại mọi chi nhánh (`Plant` / `Storage Location`).
  2. **Điều chuyển nội bộ (Stock Transfer Order):** Tự động gợi ý luân chuyển hàng từ chi nhánh dư sang chi nhánh thiếu thay vì mua mới.
  3. **Tái đặt hàng tự động (Reorder Point / MRP):** Căn cứ tồn kho tổng hợp toàn chuỗi và tốc độ bán thực tế để gom đơn mua tập trung hưởng chiết khấu số lượng.
