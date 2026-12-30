# Mảng 3: Các Quy Trình Nghiệp Vụ Tích Hợp (P2P, O2C, Production)

> **Trọng tâm Đề cương:** Quy trình Mua hàng (`Procure-to-Pay` & `3-way match`) • Quy trình Bán hàng (`Order-to-Cash` & `Sell-from-stock` vs `Configure-to-order`) • Quy trình Sản xuất (`BOM`, `Routing`, `Production Order`) • Tác động Kho & Tài chính của từng chứng từ.
> **Liên hệ Tự luận tủ:** Câu 9, Câu 10, Câu 11, Câu 12, Câu 13.

---

## 1. Quy Trình Mua Hàng (Procurement / Procure-to-Pay – P2P)

```mermaid
flowchart LR
    S1["1. Yêu cầu mua hàng\n(Purchase Requisition - PR)"] --> S2["2. Chọn NCC &\nTạo Đơn mua hàng\n(Purchase Order - PO)"]
    S2 --> S3["3. Nhập kho hàng hóa\n(Goods Receipt - GR)\n[Tác động KHO + KẾ TOÁN]"]
    S3 --> S4["4. Nhận & Kiểm tra Hóa đơn\n(Invoice Verification)\n[3-WAY MATCH + KẾ TOÁN]"]
    S4 --> S5["5. Thanh toán NCC\n(Payment)\n[Tác động KẾ TOÁN]"]
```

### Bảng tác động Kho & Kế toán trong Procure-to-Pay (CỰC HAY RA THI!)

| Bước | Chứng từ | Tác động Kho (Inventory)? | Sinh bút toán Kế toán (FI) tự động? | Bút toán tự động phát sinh |
| :---: | :--- | :---: | :---: | :--- |
| 1 | **Purchase Requisition (PR)** *(Đề xuất mua hàng)* | Không | **Không** | Chứng từ nội bộ, chỉ thể hiện nhu cầu. |
| 2 | **Purchase Order (PO)** *(Đơn mua hàng)* | Không | **Không** | Cam kết mua với NCC, chưa nhận hàng/chưa phát sinh nợ. |
| 3 | **Goods Receipt (GR)** *(Phiếu nhập kho)* | **CÓ (+ Tồn kho)** | **CÓ (Tự động!)** | **Nợ** TK Hàng tồn kho (`152/156`) / **Có** TK Trung gian GR/IR (hoặc `331` tạm tính). |
| 4 | **Invoice Verification** *(Xác nhận hóa đơn NCC)* | Không | **CÓ (Tự động!)** | **Nợ** TK Trung gian GR/IR (+ **Nợ** VAT `133`) / **Có** TK Phải trả NCC (`331` – AP). |
| 5 | **Payment** *(Thanh toán NCC)* | Không | **CÓ (Tự động!)** | **Nợ** TK Phải trả NCC (`331` – AP) / **Có** TK Tiền mặt / Ngân hàng (`111/112`). |

### Cơ chế "Kiểm tra 3 bước" (3-Way Match) — Câu Tự luận 10!
Trước khi Kế toán xác nhận hóa đơn và thanh toán cho Nhà cung cấp, hệ thống ERP bắt buộc đối chiếu **3 chứng từ**:
1. **Purchase Order (PO):** Kiểm tra *Ta đã đặt mua đúng mặt hàng này, đúng số lượng và đúng đơn giá thỏa thuận chưa?*
2. **Goods Receipt (GR):** Kiểm tra *Kho đã thực sự nhận đủ số lượng và đúng chất lượng hàng hóa đó chưa?*
3. **Vendor Invoice (Hóa đơn NCC):** Kiểm tra *Số lượng, đơn giá và tổng tiền NCC đòi thanh toán có khớp hoàn toàn với PO và GR không?*

- **Ý nghĩa của 3-Way Match:** Ngăn chặn gian lận nội bộ, chống thanh toán nhầm cho hàng chưa giao/giao thiếu, phát hiện sai lệch giá (Price Variance) hoặc lệch số lượng (Quantity Variance) kịp thời trước khi tiền rời khỏi tài khoản công ty.

---

## 2. Quy Trình Bán Hàng (Fulfillment / Order-to-Cash – O2C)

```mermaid
flowchart LR
    B1["1. Tiền bán hàng\n(Inquiry / Quotation)"] --> B2["2. Tạo Đơn bán hàng\n(Sales Order - SO)\n[Kiểm tra tồn kho ATP\n& Hạn mức tín dụng]"]
    B2 --> B3["3. Soạn hàng & Đóng gói\n(Picking & Packing)"]
    B3 --> B4["4. Xuất kho giao hàng\n(Goods Issue - GI)\n[Tác động KHO + KẾ TOÁN]"]
    B4 --> B5["5. Xuất hóa đơn\n(Billing / Invoice)\n[Tác động KẾ TOÁN]"]
    B5 --> B6["6. Thu tiền khách hàng\n(Receipt / Payment)\n[Tác động KẾ TOÁN]"]
```

### Bảng tác động Kho & Kế toán trong Order-to-Cash (CỰC HAY RA THI!)

| Bước | Chứng từ | Tác động Kho? | Sinh bút toán Kế toán tự động? | Bút toán tự động phát sinh |
| :---: | :--- | :---: | :---: | :--- |
| 1 | **Inquiry / Quotation** *(Yêu cầu / Báo giá)* | Không | **Không** | Giai đoạn chào giá, chưa có ràng buộc giao dịch. |
| 2 | **Sales Order (SO)** *(Đơn bán hàng)* | Chỉ giữ chỗ (Reserve), chưa trừ vật lý | **Không** | Chưa chuyển quyền sở hữu hàng hóa. |
| 3 | **Goods Issue (GI)** *(Xuất kho giao hàng)* | **CÓ (− Tồn kho)** | **CÓ (Tự động!)** | **Nợ** TK Giá vốn hàng bán (`632` – COGS) / **Có** TK Hàng tồn kho (`155/156`). |
| 4 | **Billing / Customer Invoice** *(Hóa đơn bán hàng)* | Không | **CÓ (Tự động!)** | **Nợ** TK Phải thu KH (`131` – AR) / **Có** TK Doanh thu (`511`) & **Có** Thuế VAT (`3331`). |
| 5 | **Customer Payment** *(Thu tiền KH)* | Không | **CÓ (Tự động!)** | **Nợ** TK Tiền mặt / Ngân hàng (`111/112`) / **Có** TK Phải thu KH (`131` – AR). |

> **Chốt riêng cho Câu 13 (Tác động của Goods Issue – GI):**
> - **Phân hệ Quản lý kho (Inventory/WM):** Trừ trực tiếp số lượng tồn kho vật lý tại Storage Location; cập nhật tình trạng giao hàng trong Document Flow; chuyển quyền sở hữu hàng hóa cho khách.
> - **Phân hệ Tài chính Kế toán (FI):** Tự động tạo Chứng từ Kế toán ghi **giảm Tài sản Hàng tồn kho** (Có TK 155/156) và **tăng Chi phí Giá vốn hàng bán – COGS** (Nợ TK 632), làm thay đổi ngay lập tức cả Bảng Cân đối Kế toán và Báo cáo KQHĐKD theo thời gian thực.

### So sánh: Bán hàng từ kho (Sell-from-Stock / MTS) vs. Sản xuất theo đơn đặt hàng (Configure-to-Order / MTO) — Câu 11!

| Tiêu chí | Sell-from-Stock (Make-to-Stock – MTS) | Configure-to-Order (Make-to-Order – CTO/MTO) |
| :--- | :--- | :--- |
| **Điểm kích hoạt sản xuất** | Sản xuất **trước** dựa trên **Dự báo nhu cầu (Forecast)** và lưu sẵn thành phẩm trong kho. | Chỉ bắt đầu lắp ráp/sản xuất **sau khi** nhận được **Sales Order** với cấu hình riêng của khách. |
| **Đặc điểm sản phẩm** | Sản phẩm chuẩn hóa, nhu cầu ổn định (nước giải khát, xe đạp phổ thông, đồ gia dụng). | Sản phẩm tùy biến cao hoặc giá trị lớn (máy tính cấu hình riêng, ô tô đặt màu, máy móc công nghiệp). |
| **Dòng dữ liệu trong ERP** | `Sales Order` → kiểm tra tồn kho sẵn có (ATP) → `Outbound Delivery` → `Goods Issue` trực tiếp từ kho thành phẩm (`FG00`). | `Sales Order` (chứa cấu hình sản phẩm) → tự động sinh `Planned Order` / `Production Order` gắn với mã SO → Sản xuất hoàn tất → nhập kho riêng cho SO → `Goods Issue`. |
| **Ưu & Nhược điểm** | Giao hàng **rất nhanh**, nhưng tốn **chi phí tồn kho** và rủi ro dự báo sai (hàng ế). | Giảm tối đa **tồn kho thành phẩm**, đáp ứng đúng ý khách, nhưng **thời gian giao hàng (Lead time) dài hơn**. |

---

## 3. Quy Trình Sản Xuất (Production / Plan-to-Produce – PP)

```mermaid
flowchart LR
    P1["1. Đề xuất lệnh SX\n(Planned Order\ntừ MRP / SOP)"] --> P2["2. Lệnh sản xuất\n(Production Order)\n[Duyệt & Release]"]
    P2 --> P3["3. Xuất NVL cho SX\n(Goods Issue NVL)\n[Kho giảm NVL,\nTăng CP SXDD 154]"]
    P3 --> P4["4. Xác nhận công đoạn\n(Confirmation)\n[Ghi nhận giờ công,\ngiờ máy tại Work Center]"]
    P4 --> P5["5. Nhập kho Thành phẩm\n(Goods Receipt TP)\n[Kho tăng TP 155,\nGiảm CP SXDD 154]"]
    P5 --> P6["6. Kết chuyển & Quyết toán\n(Order Settlement)\n[Tính chênh lệch chi phí]"]
```

### Vai trò của BOM & Routing và cách ERP tính Chi phí Sản xuất — Câu 12!
1. **BOM (Bill of Materials – Định mức nguyên vật liệu):**
   - Cho biết **"CẦN NHỮNG GÌ và BAO NHIÊU?"** (danh sách linh kiện, bán thành phẩm, nguyên vật liệu và định lượng để tạo ra 1 thành phẩm).
   - Cung cấp thành phần **Chi phí Nguyên vật liệu trực tiếp (Direct Material Cost)**.
2. **Routing (Quy trình công nghệ):**
   - Cho biết **"LÀM NHƯ THẾ NÀO, Ở ĐÂU và MẤT BAO LÂU?"** (trình tự các công đoạn gia công/lắp ráp, mỗi công đoạn chạy trên **Work Center** nào, tốn bao nhiêu giờ chuẩn bị/giờ máy/giờ công nhân).
   - Cung cấp thành phần **Chi phí Nhân công trực tiếp (Direct Labor)** và **Chi phí Sản xuất chung (Overhead)** thông qua liên kết `Routing → Work Center → Cost Center → Activity Rate (Đơn giá giờ máy/giờ công)`.
3. **Công thức ERP tính tổng Chi phí Sản xuất (Product Costing):**
   $$\text{Tổng Chi phí SX} = \underbrace{\sum (\text{SL trong BOM} \times \text{Đơn giá NVL})}_{\text{Từ BOM + Material Master}} + \underbrace{\sum (\text{Thời gian trong Routing} \times \text{Đơn giá giờ tại Work Center})}_{\text{Từ Routing + Work Center/Cost Center}}$$

---

## 4. Từ Khóa & Bẫy Trắc Nghiệm Mảng 3
- **ATP (Available-to-Promise):** Kiểm tra số lượng hàng khả dụng có thể cam kết giao cho khách.
- **SOP → MPS → MRP:** Kế hoạch bán hàng & vận hành → Lịch trình sản xuất chính → Hoạch định nhu cầu NVL.
- **Bẫy số 1:** "Tạo Purchase Order (PO) làm tăng tồn kho và sinh bút toán kế toán" → **SAI** (Chỉ **Goods Receipt – GR** mới làm tăng kho và sinh bút toán!).
- **Bẫy số 2:** "Tạo Sales Order (SO) ghi nhận ngay doanh thu" → **SAI** (**Billing/Invoice** mới ghi nhận Doanh thu 511 & Phải thu 131; còn **Goods Issue – GI** ghi nhận Giá vốn 632 & giảm kho!).
- **Bẫy số 3:** "3-way match gồm PR, PO và Invoice" → **SAI** (Phải là **PO + GR + Vendor Invoice**!).
