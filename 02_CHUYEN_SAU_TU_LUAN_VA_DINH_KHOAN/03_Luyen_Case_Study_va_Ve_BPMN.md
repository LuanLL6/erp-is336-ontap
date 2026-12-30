# Luyện Thực Chiến Case Study Doanh Nghiệp & Kỹ Năng Vẽ BPMN

> **Mục tiêu:** Ăn trọn điểm phần **Kỹ năng thực hành & Case Study** trong Phần 2 (3 điểm) theo đúng Mục III Đề cương thầy:
> 1. **Vẽ BPMN chuẩn** (vòng tròn, hình chữ nhật, hình thoi, Swimlanes).
> 2. **Phân tích Case Study** (nhận diện vấn đề → đề xuất module ERP: Sales, Inventory, Purchasing, Accounting, CRM).
> 3. **Tư duy tối ưu hóa** (đề xuất ứng dụng AI / Big Data từ dữ liệu ERP).

---

## 1. Quy Tắc Vẽ Sơ Đồ BPMN Ăn Điểm Tuyệt Đối Trên Giấy Thi

1. **Vẽ khung Swimlanes (Làn bơi) trước:** Kẻ 1 khung lớn (Pool – Tên doanh nghiệp) chia thành các hàng ngang (Lanes) ứng với từng phòng ban tham gia (VD: *Khách hàng*, *Bán hàng*, *Kho*, *Kế toán*).
2. **Bắt đầu bằng 1 Hình tròn viền mảnh (Start Event)** và **kết thúc bằng Hình tròn viền đậm (End Event)**.
3. **Mọi hoạt động vẽ Hình chữ nhật bo góc** và đặt tên dạng **[Động từ + Danh từ]** (VD: *Kiểm tra tồn kho*, *Tạo đơn bán hàng*).
4. **Mọi điều kiện rẽ nhánh vẽ Hình thoi có dấu X (XOR Gateway)** và **ghi rõ nhãn điều kiện** trên mỗi mũi tên thoát ra (VD: *Còn hàng* / *Hết hàng*, *Hợp lệ* / *Sai lệch*). Nếu làm 2 việc song song thì dùng **Hình thoi dấu + (AND Gateway)**.
5. **Mũi tên nét liền** nối các bước bên trong doanh nghiệp; **mũi tên nét đứt** nối giao tiếp với bên ngoài (Khách hàng / Nhà cung cấp).

---

## 2. Case Study Mẫu 1 — Quy Trình Bán Hàng (Order-to-Cash) Có Kiểm Tra Tồn Kho & Tín Dụng

**Đề bài giả định:** *Công ty Thương mại XYZ có 5 chi nhánh, hiện dùng Excel rời rạc để quản lý đơn hàng và kho. Nhân viên bán hàng hay chốt đơn xong mới phát hiện kho hết hàng, phải báo hủy với khách; bộ phận kế toán mất 10 ngày cuối tháng mới đối chiếu xong công nợ khách hàng.*
**Yêu cầu:** (a) Nhận diện vấn đề & đề xuất module ERP; (b) Vẽ sơ đồ BPMN quy trình bán hàng chuẩn; (c) Đề xuất 1 ứng dụng AI.

### Lời giải chuẩn
- **(a) Nhận diện vấn đề & Đề xuất module:**
  - *Vấn đề:* Doanh nghiệp bị **"Ốc đảo thông tin" (Information Silos)** giữa Bán hàng – Kho – Kế toán, không có tồn kho thời gian thực và phải đối chiếu công nợ thủ công.
  - *Module ERP đề xuất:* **Sales (SD)** (chốt đơn & kiểm tra ATP/tín dụng), **Inventory (WM)** (cập nhật tồn kho đa chi nhánh real-time), **Accounting (FI)** (tự động ghi nhận giá vốn, doanh thu & công nợ AR), **CRM** (lưu lịch sử chăm sóc khách hàng).
- **(b) Sơ đồ BPMN Quy trình Bán hàng chuẩn (Order-to-Cash):**

```mermaid
flowchart LR
    subgraph KH["Khách hàng"]
        E1(("Gửi yêu cầu\nmua hàng"))
        T_Pay["Thanh toán\nhóa đơn"]
    end

    subgraph SD["Phòng Bán hàng (Sales)"]
        T1["Tạo Báo giá /\nĐơn bán hàng (SO)"]
        G1{"Kiểm tra\nTồn kho (ATP)\n& Tín dụng?"}
        T_Wait["Thông báo chờ\nhoặc tạo PR/SX"]
    end

    subgraph WM["Phòng Kho (Inventory)"]
        T2["Soạn hàng &\nXuất kho (GI)"]
    end

    subgraph FI["Phòng Kế toán (Accounting)"]
        T3["Xuất Hóa đơn\n(Billing/Invoice)"]
        T4["Ghi nhận thu tiền\n& Xóa nợ AR"]
        E2((("Hoàn tất\nđơn hàng")))
    end

    E1 -.-> T1
    T1 --> G1
    G1 -- "Không đủ" --> T_Wait
    G1 -- "Đủ hàng & Đạt hạn mức" --> T2
    T2 --> T3
    T3 -.-> T_Pay
    T_Pay -.-> T4
    T4 --> E2
```
*(Khi vẽ tay trên giấy thi: nhớ vẽ `E1` hình tròn mảnh, `E2` hình tròn đậm, các ô `T` hình chữ nhật bo góc, `G1` hình thoi có dấu `X`, và kẻ đường ngang chia rõ 4 làn bơi).*

- **(c) Đề xuất ứng dụng AI:** Sử dụng **AI Demand Forecasting** học từ lịch sử Sales Order (SD) và tồn kho (WM) của 5 chi nhánh để tự động dự báo nhu cầu từng chi nhánh, gợi ý điều chuyển kho nội bộ và cảnh báo tái đặt hàng trước khi hết hàng.

---

## 3. Case Study Mẫu 2 — Quy Trình Mua Hàng (Procure-to-Pay) Với Cơ Chế 3-Way Match

**Đề bài giả định:** *Công ty Sản xuất ABC thường xuyên bị tình trạng đặt mua nguyên vật liệu trùng lặp, nhận hàng thiếu số lượng nhưng kế toán vẫn chuyển khoản đủ theo hóa đơn nhà cung cấp gây thất thoát.*
**Yêu cầu:** Đề xuất module ERP, vẽ BPMN quy trình Mua hàng có kiểm soát 3 bước (3-way match) và đề xuất giải pháp Big Data/AI.

### Lời giải chuẩn
- **(a) Module ERP đề xuất:** **Purchasing (MM)** (quản lý PR/PO tập trung), **Inventory (WM)** (lập phiếu nhập kho GR thực tế), **Accounting (FI)** (cơ chế đối chiếu 3-way match trước khi mở thanh toán AP).
- **(b) Sơ đồ BPMN Quy trình Mua hàng có 3-Way Match:**

```mermaid
flowchart LR
    subgraph REQ["Bộ phận Yêu cầu / Kho"]
        S0(("Phát sinh\nnhu cầu NVL"))
        A1["Lập Đề xuất\nmua hàng (PR)"]
        A4["Nhận hàng &\nLập Phiếu nhập kho (GR)"]
    end

    subgraph MM["Phòng Mua hàng (Purchasing)"]
        A2["Duyệt PR &\nChọn NCC"]
        A3["Phát hành Đơn\nmua hàng (PO)"]
    end

    subgraph FI["Phòng Kế toán (Accounting)"]
        A5["Nhận Hóa đơn NCC &\nThực hiện 3-Way Match\n(PO = GR = Invoice)"]
        G2{"Khớp 3\nchứng từ?"}
        A6["Chặn thanh toán &\nKhiếu nại NCC"]
        A7["Xác nhận công nợ AP\n& Thanh toán NCC"]
        S_END((("Hoàn tất\nmua hàng")))
    end

    S0 --> A1 --> A2 --> A3 --> A4 --> A5 --> G2
    G2 -- "Sai lệch" --> A6
    G2 -- "Khớp" --> A7 --> S_END
```

- **(c) Đề xuất ứng dụng AI/Big Data:** Xây dựng **Hệ thống Chấm điểm Rủi ro Nhà cung cấp (AI Supplier Scoring)** từ dữ liệu lịch sử PO, tỷ lệ giao hàng trễ/thiếu tại GR và biến động giá trên Invoice để tự động xếp hạng NCC, cảnh báo rủi ro gian lận hóa đơn và đề xuất NCC thay thế.

---

## 4. Case Study Mẫu 3 — Công Ty Sản Xuất SME Chọn Cloud ERP & Tối Ưu Tồn Kho
- **Tình huống:** Doanh nghiệp sản xuất vừa và nhỏ (80 nhân viên, vốn hạn chế, chưa có đội IT chuyên sâu) gặp tình trạng giá nguyên vật liệu đầu vào tăng giảm mạnh mỗi tháng, tính giá thành sản phẩm bị sai lệch và không biết lượng NVL cần mua cho từng đơn hàng.
- **Khung trả lời chốt điểm:**
  1. **Mô hình triển khai:** Chọn **Cloud ERP** (VD: Odoo Online) vì chi phí đầu tư ban đầu thấp (OPEX), triển khai nhanh, không cần đội IT vận hành máy chủ.
  2. **Module đề xuất:** **Manufacturing (PP)** (thiết lập `BOM`, `Routing`, chạy `MRP`), **Inventory** (chọn phương pháp định giá **FIFO** để phản ánh sát nhất giá trị tồn kho khi giá NVL biến động mạnh), **Purchasing (MM)** và **Accounting (FI)**.
  3. **Yếu tố triển khai sống còn:** Cam kết của Giám đốc (Top Management Support), **Làm sạch dữ liệu (Data Cleaning)** đặc biệt là BOM và tồn kho đầu kỳ, đào tạo nhân viên vận hành.
  4. **Ứng dụng AI:** Dự báo biến động giá nguyên vật liệu & nhu cầu sản xuất để đề xuất thời điểm gom mua tối ưu chi phí.
