# Mảng 2: Dữ Liệu Trong Hệ Thống ERP

> **Trọng tâm Đề cương:** 3 loại dữ liệu (`Organizational Data`, `Master Data`, `Transaction Data`) • `Material Master` và các góc nhìn (Views) • Cấu trúc chứng từ giao dịch (`Header` vs `Line Items`) • Làm sạch dữ liệu (`Data Cleaning`).
> **Liên hệ Tự luận tủ:** Câu 5, Câu 7, Câu 8, Câu 20.

---

## 1. Phân Biệt 3 Loại Dữ Liệu Cốt Lõi Trong ERP

| Loại dữ liệu | Bản chất & Tần suất thay đổi | Vai trò | Ví dụ minh họa (SAP / Odoo) |
| :--- | :--- | :--- | :--- |
| **1. Organizational Data** *(Dữ liệu tổ chức)* | Định nghĩa cấu trúc pháp lý và cấu trúc vận hành của doanh nghiệp. **Rất ít thay đổi** (chỉ đổi khi tái cấu trúc/mở chi nhánh mới). | Tạo khung xương cho mọi quy trình và báo cáo tài chính. | Client, Company Code (`US00`), Plant (`DL00`), Storage Location (`FG00`), Sales Organization, Purchasing Organization. |
| **2. Master Data** *(Dữ liệu gốc)* | Dữ liệu nền tảng về các đối tượng kinh doanh cốt lõi, được **dùng chung xuyên suốt nhiều quy trình**. **Ít thay đổi** (nhưng cần bảo trì định kỳ). | Giảm nhập liệu lặp lại, đảm bảo tính nhất quán dữ liệu toàn công ty. | **Material Master** (Vật tư/Sản phẩm), **Vendor Master** (Nhà cung cấp), **Customer Master** (Khách hàng), **BOM** (Định mức NVL), **Work Center** (Trung tâm sản xuất), **Routing** (Quy trình công nghệ), Chart of Accounts. |
| **3. Transaction Data** *(Dữ liệu giao dịch)* | Dữ liệu phát sinh liên tục từ các hoạt động nghiệp vụ hàng ngày. **Thay đổi liên tục, khối lượng lớn nhất**, gắn với thời gian và con số cụ thể. | Phản ánh diễn biến thực tế của doanh nghiệp; kết hợp Org Data + Master Data. | Đơn bán hàng (**Sales Order**), Đơn mua hàng (**Purchase Order**), Phiếu nhập kho (**Goods Receipt**), Lệnh sản xuất (**Production Order**), Hóa đơn (**Invoice**). |

> **Công thức nhớ nhanh cho đề đóng:**
> `Transaction Data` = `Organizational Data` *(Ở đâu?)* + `Master Data` *(Ai? Cái gì?)* + `Số lượng, Giá trị, Ngày tháng` *(Bao nhiêu? Khi nào?)*.

---

## 2. Material Master (Dữ Liệu Gốc Vật Tư) — Vì Sao Phức Tạp Nhất?

### Tại sao Material Master là dữ liệu phức tạp nhất trong ERP?
1. **Được sử dụng bởi hầu hết mọi phòng ban & quy trình:** Mua hàng (MM), Bán hàng (SD), Sản xuất (PP), Quản lý kho (WM), Kế toán tài chính (FI), Kế toán quản trị (CO), Quản lý chất lượng (QM).
2. **Mỗi bộ phận quan tâm một tập thuộc tính khác nhau** của cùng một vật tư (VD: Bán hàng cần giá bán & thuế; Kho cần kích thước, trọng lượng, vị trí; Kế toán cần phương pháp định giá & tài khoản sổ cái; Sản xuất cần lead time & kích cỡ lô).
3. Để tránh quá tải và phân quyền rõ ràng, ERP chia Material Master thành nhiều **Góc nhìn (Views)** — cùng một mã vật tư (`Material Number`), mỗi phòng ban chỉ xem và cập nhật View thuộc trách nhiệm của mình.

### Các "Góc nhìn" (Views) quan trọng của Material Master (Cần thuộc ít nhất 4 Views)

| STT | View (Góc nhìn) | Bộ phận quản lý | Thông tin đặc trưng trong View |
| :---: | :--- | :--- | :--- |
| 1 | **Basic Data** *(Dữ liệu cơ bản)* | Phòng Kỹ thuật / Quản trị dữ liệu chung | Mã vật tư, mô tả, đơn vị tính cơ bản (Base UoM), trọng lượng, nhóm vật tư *(dùng chung toàn Client)*. |
| 2 | **Purchasing** *(Mua hàng)* | Phòng Mua hàng (MM) | Nhóm mua hàng, thời gian xử lý nhập kho, đơn vị mua, điều khoản đặt hàng. |
| 3 | **Sales** *(Bán hàng)* | Phòng Bán hàng (SD) | Kênh phân phối, thuế đầu ra, đơn vị bán, nhóm định giá, nhà máy giao hàng mặc định. |
| 4 | **MRP (Material Requirements Planning)** | Phòng Kế hoạch & Sản xuất (PP) | Chiến lược hoạch định (MTO/MTS), tồn kho an toàn (*Safety Stock*), *Lot Size*, *Lead Time*. |
| 5 | **Accounting** *(Kế toán)* | Phòng Tài chính – Kế toán (FI/CO) | Lớp định giá (*Valuation Class*), phương pháp kiểm soát giá (*Standard Price* vs *Moving Average Price*), đơn vị tiền tệ. |
| 6 | **Plant Data / Storage** *(Kho vận)* | Phòng Quản lý Kho (WM/Inventory) | Điều kiện bảo quản, hạn sử dụng, vị trí lưu trữ (*Storage Bin*). |

### Các Master Data sản xuất đi kèm cần nhớ
- **BOM (Bill of Materials – Định mức nguyên vật liệu):** Danh sách cấu trúc các linh kiện, nguyên vật liệu và số lượng cần thiết để tạo ra 1 đơn vị thành phẩm.
- **Work Center (Trung tâm làm việc):** Nơi thực hiện công đoạn sản xuất (máy móc, dây chuyền, nhóm công nhân), gắn với năng lực (Capacity) và trung tâm chi phí (Cost Center).
- **Routing (Quy trình công nghệ):** Trình tự các bước/công đoạn chế tạo sản phẩm, mỗi bước thực hiện tại Work Center nào và mất bao nhiêu thời gian (Setup time, Machine time, Labor time).

---

## 3. Cấu Trúc Chứng Từ Giao Dịch: Header vs. Line Items

Mọi chứng từ giao dịch trong ERP (Sales Order, Purchase Order, Invoice...) đều chia làm 2 phần:

```mermaid
flowchart TD
    DOC["Chứng Từ Giao Dịch (VD: Sales Order #SO-2026-001)"]
    H["Phần 1: HEADER (Thông tin chung)\nÁp dụng cho TOÀN BỘ chứng từ\n• Số đơn hàng, Ngày tạo\n• Khách hàng (Sold-to / Ship-to)\n• Tổ chức bán hàng (Sales Org)\n• Điều khoản thanh toán, Loại tiền tệ\n• Tổng giá trị đơn hàng"]
    L["Phần 2: LINE ITEMS (Chi tiết từng dòng hàng)\nÁp dụng RIÊNG cho từng mặt hàng\n• Dòng 10: Xe đạp DXTR1000 | SL: 5 | Giá: $3,000 | Ngày giao | Plant DL00\n• Dòng 20: Mũ bảo hiểm RHMT1000 | SL: 10 | Giá: $50 | Ngày giao | Plant MI00"]
    DOC --> H
    DOC --> L
```

- **Ý nghĩa của cách phân chia Header & Line Items:**
  1. **Tránh trùng lặp dữ liệu (Normalization):** Không phải lặp lại tên khách hàng, ngày lập, điều khoản thanh toán trên từng dòng sản phẩm.
  2. **Linh hoạt trong xử lý nghiệp vụ:** Trong cùng 1 Sales Order, từng Line Item có thể xuất từ **Plant khác nhau**, giao vào **ngày khác nhau** (Schedule Lines), áp mức **chiết khấu/thuế riêng**, hoặc hủy riêng 1 dòng mà không ảnh hưởng cả đơn.
  3. **Dễ theo dõi trạng thái & truy vết (Document Flow):** Hệ thống theo dõi trạng thái giao hàng/xuất hóa đơn chính xác đến từng dòng hàng.

---

## 4. Làm Sạch Dữ Liệu (Data Cleaning) Trước Khi Triển Khai ERP

- **Nguyên tắc "Garbage In, Garbage Out" (GIGO):** Dữ liệu đầu vào sai rác → mọi báo cáo, hoạch định MRP, giá vốn và quyết định quản trị đều sai theo.
- **Hậu quả nếu Master Data bị sai lệch ngay từ đầu:**
  - **Trùng lặp khách hàng/NCC:** Không kiểm soát được công nợ (AR/AP), cấp vượt hạn mức tín dụng, hoặc trả tiền trùng hóa đơn.
  - **Sai BOM / Lead Time / Tồn kho đầu kỳ:** MRP tính sai nhu cầu NVL → đặt mua thừa gây ứ đọng vốn hoặc mua thiếu gây dừng dây chuyền sản xuất.
  - **Sai mã thuế / Valuation Class / Giá chuẩn:** Hệ thống tự động hạch toán sai tài khoản kế toán hàng loạt, làm sai lệch Báo cáo tài chính.
  - **Mất niềm tin người dùng:** Nhân viên quay lại dùng Excel riêng → tái sinh "Ốc đảo thông tin", dự án ERP thất bại.

---

## 5. Bẫy Trắc Nghiệm Mảng 2
- **Bẫy 1:** "Đơn đặt hàng (PO) là Master Data" → **SAI** (PO là **Transaction Data**; Vendor Master mới là Master Data).
- **Bẫy 2:** "BOM là dữ liệu giao dịch" → **SAI** (BOM là **Master Data** của phân hệ Sản xuất).
- **Bẫy 3:** "Plant là Master Data" → **SAI** (Plant là **Organizational Data**).
- **Bẫy 4:** "Mọi thông tin trong Material Master đều dùng chung cho toàn bộ các Plant" → **SAI** (Chỉ Basic Data dùng chung ở cấp Client; còn MRP, Accounting, Plant Storage phụ thuộc cấp Plant/Org).
