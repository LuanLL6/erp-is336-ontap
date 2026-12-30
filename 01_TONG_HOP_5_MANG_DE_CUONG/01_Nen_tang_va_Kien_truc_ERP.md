# Mảng 1: Kiến Thức Nền Tảng & Kiến Trúc Hệ Thống ERP

> **Trọng tâm Đề cương:** Information Silos • Mục tiêu cốt lõi của ERP • Lịch sử tiến hóa (MRP → MRP II → ERP) • Kiến trúc 3 lớp (3-Tier Client-Server) • Cấu trúc tổ chức trong SAP (`Client → Company Code → Plant → Storage Location`).
> **Liên hệ Tự luận tủ:** Câu 1, Câu 2, Câu 3, Câu 6.

---

## 1. Chức Năng Kinh Doanh vs. Quy Trình Kinh Doanh & "Ốc Đảo Thông Tin" (Information Silos)

| Tiêu chí | Tổ chức theo Chức năng (Functional / Silo) | Tổ chức theo Quy trình (Business Process / ERP) |
| :--- | :--- | :--- |
| **Cách vận hành** | Chia cắt theo từng phòng ban độc lập (Bán hàng, Kho, Sản xuất, Kế toán, Nhân sự). | Xuyên suốt liên phòng ban từ điểm đầu đến điểm cuối (End-to-End). |
| **Hệ thống dữ liệu** | Mỗi phòng dùng phần mềm/file Excel riêng → tạo ra **Ốc đảo thông tin (Information Silos)**. | Một **Cơ sở dữ liệu tập trung duy nhất (Centralized Database)** dùng chung toàn doanh nghiệp. |
| **Hệ quả** | Dữ liệu trùng lặp, sai lệch giữa các phòng, nhập liệu lại nhiều lần, chậm ra quyết định, tồn kho "nơi thừa nơi thiếu". | Cập nhật thời gian thực (Real-time), minh bạch, tự động hóa luồng chứng từ và bút toán. |

### Mục tiêu cốt lõi của ERP
- **Quản lý quy trình kinh doanh toàn công ty trên một cơ sở dữ liệu chung (Single Source of Truth).**
- Tích hợp mọi nguồn lực (nhân lực, tài chính, nguyên vật liệu, máy móc, thông tin) để tối ưu hiệu quả vận hành và hỗ trợ ra quyết định tức thời.

---

## 2. Lịch Sử Tiến Hóa Của Hệ Thống ERP

```mermaid
flowchart LR
    A["Thập niên 1960s\nIC / Reorder Point\n(Quản lý tồn kho)"] --> B["Thập niên 1970s\nMRP\n(Material Requirements\nPlanning)"]
    B --> C["Thập niên 1980s\nMRP II\n(Manufacturing Resource\nPlanning)"]
    C --> D["Thập niên 1990s\nERP\n(Enterprise Resource\nPlanning)"]
    D --> E["2000s – Nay\nERP II / Cloud ERP\n(AI, BI, IoT, Mobile,\nSCM, CRM)"]
```

- **MRP (Material Requirements Planning – 1970s):** Tập trung tính toán nhu cầu nguyên vật liệu dựa trên **MPS** (Lịch trình sản xuất chính), **BOM** (Định mức nguyên vật liệu) và **Inventory Records** (Tồn kho). Trả lời 3 câu hỏi: *Cần mua/sản xuất cái gì? Số lượng bao nhiêu? Khi nào cần?*
  - **Vì sao MRP là tiền thân quan trọng nhất?** Vì nó lần đầu tiên đặt nền móng cho việc **lập kế hoạch ngược từ nhu cầu thực tế**, kết nối dữ liệu sản xuất với tồn kho và mua hàng.
- **MRP II (Manufacturing Resource Planning – 1980s):** Mở rộng MRP bằng cách tích hợp thêm **năng lực sản xuất (Capacity Planning)**, nhân công, máy móc và **tài chính/chi phí sản xuất** trong phạm vi nhà máy.
- **ERP (Enterprise Resource Planning – 1990s, Gartner đặt tên):** Mở rộng ra **toàn doanh nghiệp** (không chỉ nhà máy), tích hợp Tài chính – Kế toán (FI/CO), Bán hàng (SD), Mua hàng (MM), Nhân sự (HR), Quản lý kho (WM) trên một CSDL duy nhất.
- **ERP hiện đại / Cloud ERP (2000s–nay):** Mở rộng ra bên ngoài doanh nghiệp kết nối nhà cung cấp (**SCM**), khách hàng (**CRM**), triển khai trên đám mây (**SaaS/Cloud**), tích hợp **BI, AI, Big Data, RFID/IoT**.

---

## 3. Kiến Trúc 3 Lớp (3-Tier Client-Server Architecture)

```mermaid
flowchart TD
    L1["Lớp 1: Presentation Layer (Lớp Giao diện / Client)\nSAP GUI, Fiori, Trình duyệt web Odoo\nThu nhận thao tác & hiển thị kết quả cho người dùng"]
    L2["Lớp 2: Application Layer (Lớp Ứng dụng / Logic nghiệp vụ)\nApplication Servers\nXử lý quy tắc nghiệp vụ, tính toán, kiểm tra quyền, điều phối giao dịch"]
    L3["Lớp 3: Database Layer (Lớp Dữ liệu)\nSAP HANA / PostgreSQL / Oracle\nLưu trữ tập trung Master Data, Org Data, Transaction Data"]
    L1 <--> L2 <--> L3
```

- **Lợi ích cốt lõi của kiến trúc 3 lớp:**
  - **Khả năng mở rộng (Scalability):** Có thể thêm nhiều Application Server để cân bằng tải (Load Balancing) mà không ảnh hưởng CSDL hay máy trạm.
  - **Bảo mật & toàn vẹn dữ liệu:** Người dùng không truy cập trực tiếp vào Database; mọi thao tác phải đi qua lớp kiểm duyệt nghiệp vụ ở Application Layer.
  - **Dễ bảo trì & nâng cấp:** Cập nhật logic nghiệp vụ tại Application Layer mà không cần cài lại toàn bộ máy khách.

---

## 4. Cấu Trúc Tổ Chức Trong SAP (Organizational Structure – CỰC QUAN TRỌNG)

```mermaid
flowchart TD
    C["1. Client (Khách hàng / Tập đoàn)\nCấp cao nhất trong hệ thống SAP\nĐộc lập về dữ liệu gốc (VD: GBI Tập đoàn)"]
    CC1["2. Company Code (Công ty thành viên)\nĐơn vị pháp lý độc lập lập BCTC\n(VD: US00 - Mỹ, DE00 - Đức)"]
    CC2["Company Code khác"]
    P1["3. Plant (Nhà máy / Chi nhánh)\nNơi sản xuất, phân phối, định giá tồn kho\n(VD: DL00 - Dallas, MI00 - Miami)"]
    P2["Plant khác"]
    SL1["4. Storage Location (Vị trí kho)\nNơi lưu trữ vật lý hàng hóa trong Plant\n(VD: RM00 - Kho NVL, FG00 - Kho TP)"]
    SL2["Storage Location khác"]

    C --> CC1
    C --> CC2
    CC1 --> P1
    CC1 --> P2
    P1 --> SL1
    P1 --> SL2
```

### Quy tắc phân cấp & bẫy trắc nghiệm
1. **Client:** Cấp tổ chức cao nhất, đại diện cho toàn bộ tập đoàn. Dữ liệu giữa các Client hoàn toàn tách biệt.
2. **Company Code:** Đơn vị pháp lý độc lập nhỏ nhất có thể lập bộ **Báo cáo tài chính hoàn chỉnh** (Bảng cân đối kế toán & Báo cáo KQHĐKD) theo luật thuế/kế toán của từng quốc gia. Một Client có thể có **nhiều** Company Code.
3. **Plant:** Đơn vị vận hành nơi diễn ra sản xuất, cung cấp dịch vụ hoặc lưu trữ/phân phối hàng hóa.
   - **QUY TẮC VÀNG:** **Một Plant CHỈ ĐƯỢC thuộc về MỘT Company Code duy nhất** (quan hệ `N:1` từ Plant → Company Code).
   - **Tại sao?** Vì Plant là nơi phát sinh giao dịch kho và định giá tồn kho → mọi biến động giá trị hàng tồn kho ở Plant phải được ghi nhận tự động vào sổ sách kế toán (BCTC) của **một pháp nhân (Company Code) duy nhất** để tránh trùng lặp/lệch sổ tài chính và tuân thủ thuế.
4. **Storage Location:** Vị trí lưu kho vật lý bên trong một Plant (kho nguyên vật liệu `RM00`, kho bán thành phẩm `SF00`, kho thành phẩm `FG00`). Một Plant có nhiều Storage Location; một Storage Location chỉ thuộc một Plant.

---

## 5. Từ Khóa Song Ngữ & Bẫy Trắc Nghiệm Mảng 1
- **Information Silos / Silo Effect:** Hiện tượng ốc đảo thông tin (phòng ban cô lập dữ liệu).
- **Single Source of Truth:** Nguồn dữ liệu chân lý duy nhất.
- **Real-time Integration:** Tích hợp dữ liệu thời gian thực.
- **Bẫy hay gặp:**
  - *Sai:* "Một Plant có thể thuộc nhiều Company Code cùng lúc" → **SAI** (chỉ 1 Company Code duy nhất!).
  - *Sai:* "MRP bao gồm cả quản lý tài chính và nhân sự" → **SAI** (MRP chỉ tính nhu cầu NVL; MRP II thêm năng lực SX & tài chính nhà máy; ERP mới tích hợp toàn doanh nghiệp).
  - *Sai:* "Storage Location là cấp lập Báo cáo tài chính" → **SAI** (Company Code mới là cấp lập BCTC).
