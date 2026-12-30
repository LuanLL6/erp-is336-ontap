# Giải Chi Tiết 20 Câu Hỏi Tự Luận Trọng Tâm (Bám Sát Đề Cương Thầy)

> **Cách học để ăn trọn 3/3 điểm Tự luận (đề đóng):**
> Mỗi câu bên dưới đã được trình bày theo **khung chấm điểm của giảng viên UIT**: (1) Định nghĩa/Khái niệm ngắn gọn → (2) Phân tích theo gạch đầu dòng rõ ý → (3) Ví dụ cụ thể trên SAP / Odoo → (4) Chốt ý. Khi vào phòng thi chỉ cần thuộc các **ý in đậm** là đủ viết mạch lạc, không lạc đề.

---

## NHÓM 1: TỔNG QUAN VÀ KIẾN TRÚC HỆ THỐNG

### Câu 1: Phân tích hiện tượng "ốc đảo thông tin" (Information Silos) trong các doanh nghiệp chưa ứng dụng ERP. Hệ thống ERP giải quyết vấn đề này như thế nào để tối ưu hóa quy trình nghiệp vụ?
- **Khái niệm "Ốc đảo thông tin" (Information Silos):**
  - Là tình trạng mỗi phòng ban chức năng (Bán hàng, Kho, Mua hàng, Sản xuất, Kế toán, Nhân sự) vận hành tách biệt và sử dụng phần mềm, cơ sở dữ liệu hoặc file Excel riêng lẻ, **không kết nối và không chia sẻ dữ liệu tự động** với nhau.
- **Hệ quả gây khó khăn cho doanh nghiệp:**
  - **Dữ liệu trùng lặp và sai lệch:** Cùng một thông tin khách hàng/vật tư phải nhập tay nhiều lần ở nhiều bộ phận → dễ sai sót, mâu thuẫn số liệu (VD: kho báo còn nhưng thực tế đã bán).
  - **Độ trễ thông tin cao:** Phải chờ tổng hợp báo cáo thủ công cuối tuần/cuối tháng → ban lãnh đạo chậm ra quyết định.
  - **Tối ưu cục bộ, thiệt hại toàn cục:** Các phòng ban chỉ nhìn thấy mục tiêu riêng, gây tồn kho "nơi thừa, nơi thiếu", trễ giao hàng, thất thoát chi phí.
- **Cách hệ thống ERP giải quyết:**
  - **Cơ sở dữ liệu tập trung duy nhất (Single Source of Truth):** Mọi phòng ban cùng truy cập và cập nhật trên một CSDL dùng chung, dữ liệu chỉ cần nhập **một lần duy nhất tại nguồn**.
  - **Tích hợp theo quy trình End-to-End theo thời gian thực (Real-time):** Ngay khi Bán hàng chốt đơn (SD), Kho tự động thấy nhu cầu xuất hàng (WM), Kế toán tự động ghi nhận giá vốn/doanh thu (FI) mà không cần nhập lại.
  - **Minh bạch & báo cáo tức thời:** Lãnh đạo xem được bức tranh toàn cảnh tài chính – tồn kho – sản xuất ngay lập tức để tối ưu nguồn lực toàn công ty.

---

### Câu 2: Trình bày lịch sử tiến hóa của phần mềm ERP. Tại sao hệ thống Lập kế hoạch nhu cầu nguyên vật liệu (MRP) được coi là tiền thân quan trọng nhất của ERP trong lĩnh vực sản xuất?
- **Lịch sử tiến hóa qua 5 giai đoạn:**
  1. **1960s – Inventory Control (Quản lý tồn kho):** Tập trung kiểm soát mức tồn kho theo điểm tái đặt hàng (*Reorder Point*).
  2. **1970s – MRP (Material Requirements Planning):** Tính toán chính xác nhu cầu nguyên vật liệu dựa trên *MPS* (Kế hoạch sản xuất chính), *BOM* (Định mức NVL) và *Tồn kho*.
  3. **1980s – MRP II (Manufacturing Resource Planning):** Mở rộng MRP sang quản lý năng lực sản xuất (máy móc, nhân công – *Capacity Planning*), lập lịch phân xưởng và tích hợp **tài chính sản xuất**.
  4. **1990s – ERP (Enterprise Resource Planning):** Mở rộng ra **toàn doanh nghiệp**, tích hợp mọi phân hệ (FI/CO, SD, MM, PP, HR, WM) trên một cơ sở dữ liệu thống nhất.
  5. **2000s – Nay (ERP II / Cloud ERP):** Mở rộng kết nối ra ngoài doanh nghiệp (*SCM, CRM*), chạy trên nền tảng đám mây (*SaaS*), tích hợp *BI, AI, Big Data, IoT/RFID*.
- **Tại sao MRP là tiền thân quan trọng nhất trong lĩnh vực sản xuất?**
  - MRP là bước ngoặt lần đầu tiên thay đổi tư duy từ **"bù kho thụ động khi gần hết"** sang **"hoạch định chủ động theo nhu cầu sản xuất (Demand-driven)"**.
  - MRP đặt ra **3 trụ cột dữ liệu cốt lõi** mà mọi hệ thống ERP sản xuất hiện đại vẫn dùng đến ngày nay: **MPS** (cần sản xuất bao nhiêu thành phẩm?), **BOM** (mỗi sản phẩm cần những linh kiện gì?) và **Inventory Status** (hiện có sẵn bao nhiêu?) để trả lời 3 câu hỏi sống còn: *Mua/sản xuất cái gì? Bao nhiêu? Khi nào?*

---

### Câu 3: Giải thích kiến trúc 3 lớp (3-tier client-server) của một hệ thống ERP điển hình (lớp giao diện, lớp ứng dụng và lớp dữ liệu). Vai trò của từng lớp trong việc xử lý giao dịch là gì?
- **Tổng quan:** Kiến trúc 3 lớp tách biệt phần mềm ERP thành 3 tầng độc lập chạy trên các máy chủ/thiết bị khác nhau:
  1. **Lớp Giao diện (Presentation Layer / Client):**
     - *Ví dụ:* SAP GUI, SAP Fiori, trình duyệt web Odoo.
     - *Vai trò:* Tiếp nhận yêu cầu và dữ liệu nhập từ người dùng, gửi xuống lớp Ứng dụng và hiển thị kết quả/báo cáo trả về một cách trực quan. Không trực tiếp xử lý logic phức tạp hay lưu dữ liệu.
  2. **Lớp Ứng dụng (Application Layer):**
     - *Ví dụ:* SAP Application Servers, Odoo Python Server.
     - *Vai trò:* Là **"bộ não" xử lý giao dịch** — kiểm tra phân quyền người dùng, thực thi toàn bộ quy tắc nghiệp vụ (kiểm tra tồn kho ATP, kiểm tra hạn mức tín dụng, áp dụng công thức tính thuế/giá vốn, thực hiện 3-way match), sau đó dịch yêu cầu thành truy vấn gửi xuống lớp Dữ liệu.
  3. **Lớp Dữ liệu (Database Layer):**
     - *Ví dụ:* SAP HANA, PostgreSQL (Odoo), Oracle.
     - *Vai trò:* Lưu trữ tập trung, an toàn và nhất quán toàn bộ Organizational Data, Master Data và Transaction Data; đảm bảo tính toàn vẹn giao dịch (ACID), sao lưu và khôi phục dữ liệu.
- **Lợi ích:** Dễ mở rộng quy mô (thêm nhiều Application Server cân bằng tải), bảo mật cao (người dùng không chạm trực tiếp vào CSDL), dễ bảo trì và nâng cấp độc lập từng tầng.

---

### Câu 4: Tại sao sự ủng hộ của ban lãnh đạo cấp cao lại được coi là yếu tố thành công cốt lõi (Critical Success Factor) hàng đầu trong một dự án triển khai ERP?
- **1. Quyết định nguồn lực chiến lược (Ngân sách – Nhân sự – Thời gian):** Dự án ERP tốn kém chi phí và kéo dài; chỉ lãnh đạo cấp cao mới đủ thẩm quyền phê duyệt ngân sách, giải phóng nhân sự chủ chốt ở các phòng ban tham gia dự án.
- **2. Giải quyết xung đột lợi ích & phá vỡ "Ốc đảo thông tin":** ERP làm thay đổi quyền lực và thói quen làm việc liên phòng ban (tái thiết kế quy trình – BPR). Khi phòng Bán hàng, Kho và Kế toán mâu thuẫn về quy trình chung, chỉ ban lãnh đạo mới đủ quyền lực phân xử và ra quyết định cuối cùng.
- **3. Dẫn dắt Quản trị thay đổi (Change Management):** Nhân viên thường có tâm lý e ngại hệ thống mới (sợ bị giám sát, sợ phức tạp). Sự cam kết và làm gương trực tiếp từ lãnh đạo tạo niềm tin và kỷ luật buộc toàn công ty chuyển đổi, tránh tình trạng bỏ hệ thống quay lại dùng Excel.
- **4. Định hướng chiến lược đúng mục tiêu:** Đảm bảo dự án ERP phục vụ mục tiêu kinh doanh dài hạn của doanh nghiệp chứ không biến thành dự án thuần CNTT rời rạc.

---

## NHÓM 2: DỮ LIỆU TRONG HỆ THỐNG ERP

### Câu 5: Phân biệt 3 loại dữ liệu chính trong hệ thống ERP: Dữ liệu tổ chức (Organizational Data), Dữ liệu gốc (Master Data) và Dữ liệu giao dịch (Transaction Data). Cho ví dụ minh họa cho mỗi loại dữ liệu.
- **1. Dữ liệu tổ chức (Organizational Data):**
  - *Bản chất:* Mô tả cấu trúc pháp lý và cấu trúc vận hành của doanh nghiệp. Rất ít thay đổi.
  - *Ví dụ:* `Client` (Tập đoàn GBI), `Company Code` (`US00` – GBI Mỹ, `DE00` – GBI Đức), `Plant` (Nhà máy Dallas `DL00`), `Storage Location` (Kho thành phẩm `FG00`), `Sales Organization`.
- **2. Dữ liệu gốc (Master Data):**
  - *Bản chất:* Dữ liệu mô tả các đối tượng kinh doanh cốt lõi, được **dùng chung xuyên suốt nhiều quy trình**; ít thay đổi nhưng được bảo trì định kỳ.
  - *Ví dụ:* `Material Master` (Xe đạp `DXTR1000`), `Customer Master` (Khách hàng Philly Bikes), `Vendor Master` (Nhà cung cấp Olympic Protective Gear), `BOM`, `Work Center`, `Routing`, Hệ thống tài khoản kế toán (`Chart of Accounts`).
- **3. Dữ liệu giao dịch (Transaction Data):**
  - *Bản chất:* Dữ liệu phát sinh liên tục từ các hoạt động nghiệp vụ hàng ngày; **khối lượng lớn, thay đổi liên tục**, luôn kết hợp giữa Org Data + Master Data + Số lượng/Giá trị/Thời gian.
  - *Ví dụ:* Đơn bán hàng (`Sales Order`), Đơn mua hàng (`Purchase Order`), Phiếu nhập kho (`Goods Receipt`), Lệnh sản xuất (`Production Order`), Hóa đơn (`Invoice`).

---

### Câu 6: Giải thích mối quan hệ phân cấp giữa Client, Company Code và Plant trong hệ thống SAP. Tại sao một Plant chỉ có thể thuộc về một Company Code duy nhất?
- **Mối quan hệ phân cấp (từ cao xuống thấp):**
  - **Client** (Cấp cao nhất – Tập đoàn) **`1 : N`** **Company Code** (Công ty thành viên / Pháp nhân độc lập lập BCTC) **`1 : N`** **Plant** (Nhà máy / Chi nhánh vận hành sản xuất, kho vận).
  - Một Client có nhiều Company Code; một Company Code có thể quản lý nhiều Plant.
- **Tại sao một Plant CHỈ ĐƯỢC thuộc về MỘT Company Code duy nhất?**
  - **1. Gắn liền với định giá tồn kho và hạch toán tự động (Valuation Area):** Trong SAP, `Plant` thường là cấp định giá hàng tồn kho. Mọi giao dịch nhập/xuất kho (GR/GI) xảy ra tại Plant đều tự động sinh bút toán kế toán ghi vào sổ cái của Company Code chủ quản.
  - **2. Tuân thủ pháp lý và lập Báo cáo tài chính (BCTC):** Mỗi Company Code là một **thực thể pháp lý độc lập** chịu trách nhiệm kê khai thuế và lập BCTC riêng theo luật định. Nếu một Plant thuộc 2 Company Code, hệ thống không thể xác định tài sản tồn kho và chi phí sản xuất tại Plant đó thuộc về pháp nhân nào, gây **trùng lặp hoặc sai lệch nghiêm trọng BCTC và nghĩa vụ thuế**.

---

### Câu 7: Tại sao Material Master (Dữ liệu gốc vật tư) được coi là loại dữ liệu phức tạp nhất trong hệ thống? Hãy liệt kê ít nhất 4 "góc nhìn" (views) khác nhau của Material Master và cho biết bộ phận nào chịu trách nhiệm quản lý chúng.
- **Tại sao Material Master phức tạp nhất?**
  - Vì vật tư/sản phẩm là đối tượng trung tâm đi qua **hầu hết mọi quy trình và phòng ban** (Mua hàng, Bán hàng, Sản xuất, Kho, Kế toán, Chất lượng).
  - Mỗi bộ phận lại cần lưu trữ một tập thuộc tính hoàn toàn khác nhau cho cùng một mã vật tư và ở các cấp tổ chức khác nhau (cấp Client, cấp Plant, cấp Sales Org). Do đó ERP phải chia thành nhiều **Views (Góc nhìn)** để phân quyền và quản trị hiệu quả.
- **4+ "Góc nhìn" (Views) quan trọng & Bộ phận quản lý:**
  1. **Basic Data (Dữ liệu cơ bản):** Bộ phận **Kỹ thuật / Quản trị dữ liệu gốc** — quản lý tên vật tư, đơn vị tính cơ bản, trọng lượng, nhóm hàng.
  2. **Purchasing (Mua hàng):** Bộ phận **Mua hàng (MM)** — quản lý nhóm mua hàng, thời gian xử lý nhập kho, đơn vị đặt mua.
  3. **Sales (Bán hàng):** Bộ phận **Bán hàng (SD)** — quản lý kênh phân phối, thuế đầu ra, đơn vị bán, nhà máy giao hàng.
  4. **MRP (Hoạch định nhu cầu NVL):** Bộ phận **Kế hoạch / Sản xuất (PP)** — quản lý chiến lược MTO/MTS, tồn kho an toàn (*Safety Stock*), kích cỡ lô (*Lot Size*), *Lead Time*.
  5. **Accounting (Kế toán):** Bộ phận **Tài chính – Kế toán (FI/CO)** — quản lý *Valuation Class*, phương pháp định giá tồn kho (*Standard Price / Moving Average*), đơn vị tiền tệ.
  6. *(Thêm)* **Plant Data / Storage:** Bộ phận **Quản lý Kho (WM)** — quản lý điều kiện bảo quản, hạn sử dụng, vị trí lưu trữ.

---

### Câu 8: Cấu trúc của một chứng từ giao dịch (Transaction Document) thường bao gồm phần Header và Line Items. Hãy giải thích ý nghĩa của cách phân chia này và cho ví dụ cụ thể đối với một Đơn bán hàng (Sales Order).
- **Ý nghĩa của cách phân chia Header & Line Items:**
  - **1. Tránh trùng lặp dữ liệu (Chuẩn hóa CSDL):** Các thông tin chung của cả giao dịch chỉ lưu duy nhất 1 lần ở `Header`, không phải lặp lại ở từng dòng sản phẩm.
  - **2. Linh hoạt xử lý nghiệp vụ ở cấp từng mặt hàng:** Mỗi `Line Item` có thể có ngày giao hàng khác nhau, xuất từ nhà máy (`Plant`) khác nhau, áp dụng mức chiết khấu/thuế riêng hoặc hủy/giao từng phần độc lập.
  - **3. Dễ theo dõi trạng thái (Document Flow):** Hệ thống kiểm soát chính xác dòng nào đã giao hàng, dòng nào đang chờ sản xuất hay đã xuất hóa đơn.
- **Ví dụ cụ thể với Đơn bán hàng (Sales Order `#SO-10025`):**
  - **Phần Header (Thông tin chung cho cả đơn):** Số đơn hàng `#SO-10025`, Ngày tạo `22/12/2026`, Khách hàng (`Sold-to / Ship-to`: Công ty ABC), Tổ chức bán hàng (`Sales Org: UE00`), Điều khoản thanh toán (`Net 30`), Loại tiền tệ (`USD`), Tổng giá trị đơn hàng.
  - **Phần Line Items (Chi tiết từng dòng hàng):**
    - *Item 10:* Mã hàng `DXTR1000` (Xe đạp Touring) | Số lượng: `5` | Đơn giá: `$3,000` | Plant giao: `DL00` | Ngày giao dự kiến: `25/12/2026`.
    - *Item 20:* Mã hàng `RHMT1000` (Mũ bảo hiểm) | Số lượng: `10` | Đơn giá: `$50` | Plant giao: `MI00` | Ngày giao dự kiến: `24/12/2026`.

---

## NHÓM 3: CÁC QUY TRÌNH NGHIỆP VỤ TÍCH HỢP

### Câu 9: Mô tả chi tiết quy trình Mua hàng (Procure-to-Pay) từ khâu phát sinh nhu cầu đến khi thanh toán. Những bước nào trong quy trình này sẽ tạo ra bút toán kế toán tự động?
- **5 bước chi tiết của quy trình Mua hàng (Procure-to-Pay):**
  1. **Xác định nhu cầu & Tạo Đề xuất mua hàng (Purchase Requisition – PR):** Bộ phận kho/sản xuất (hoặc MRP tự động) phát sinh nhu cầu vật tư và lập PR gửi phê duyệt nội bộ.
  2. **Lựa chọn NCC & Tạo Đơn mua hàng (Purchase Order – PO):** Phòng Mua hàng đánh giá báo giá (RFQ), chọn Nhà cung cấp tối ưu và phát hành PO chính thức gửi NCC.
  3. **Nhập kho hàng hóa (Goods Receipt – GR):** Khi NCC giao hàng, thủ kho kiểm đếm số lượng/chất lượng đối chiếu với PO và lập Phiếu nhập kho (GR).
  4. **Nhận & Kiểm tra Hóa đơn (Invoice Verification):** Bộ phận Kế toán nhận hóa đơn từ NCC, thực hiện kiểm tra 3 bước (**3-way match**: PO – GR – Invoice) và xác nhận hóa đơn hợp lệ.
  5. **Thanh toán cho NCC (Payment):** Kế toán thực hiện chi tiền (tiền mặt/chuyển khoản) thanh toán công nợ cho NCC.
- **Các bước tạo ra bút toán kế toán tự động (3 bước cuối):**
  - **Bước 3 – Nhập kho (Goods Receipt – GR):** *Nợ TK Hàng tồn kho (152/156) / Có TK Trung gian GR/IR (hoặc 331 tạm tính).*
  - **Bước 4 – Xác nhận Hóa đơn (Invoice Verification):** *Nợ TK Trung gian GR/IR, Nợ TK Thuế GTGT đầu vào (133) / Có TK Phải trả NCC (331 – AP).*
  - **Bước 5 – Thanh toán (Payment):** *Nợ TK Phải trả NCC (331 – AP) / Có TK Tiền mặt / Ngân hàng (111/112).*
  - *(Lưu ý: PR và PO KHÔNG sinh bút toán kế toán vì chưa có sự chuyển giao hàng hóa hay nghĩa vụ nợ thực tế).*

---

### Câu 10: Giải thích cơ chế "Kiểm tra 3 bước" (3-way match) trong quy trình mua hàng. Tại sao kế toán cần phải so khớp giữa Đơn mua hàng (PO), Phiếu nhập kho (Goods Receipt) và Hóa đơn (Vendor Invoice) trước khi thanh toán?
- **Khái niệm 3-Way Match:** Là cơ chế kiểm soát nội bộ trong ERP tự động đối chiếu khớp dữ liệu (mã hàng, số lượng, đơn giá, tổng tiền) giữa **3 chứng từ độc lập**:
  1. **Purchase Order (PO):** Xác nhận những gì công ty **đã phê duyệt đặt mua** và **đơn giá cam kết**.
  2. **Goods Receipt (GR):** Xác nhận những gì kho **đã thực sự nhận đủ và đạt chất lượng**.
  3. **Vendor Invoice (Hóa đơn NCC):** Xác nhận số tiền Nhà cung cấp **đang yêu cầu thanh toán**.
- **Tại sao kế toán bắt buộc phải so khớp trước khi thanh toán?**
  - **Chống thanh toán cho hàng chưa nhận / giao thiếu:** Nếu chỉ đối chiếu PO và Invoice mà bỏ qua GR, công ty có thể trả tiền cho lô hàng NCC chưa hề giao hoặc giao thiếu.
  - **Phát hiện sai lệch đơn giá (Price Variance) & số lượng (Quantity Variance):** Ngăn chặn NCC tính giá cao hơn hợp đồng PO hoặc ghi khống số lượng.
  - **Ngăn ngừa gian lận nội bộ & thanh toán trùng lặp:** Phân tách trách nhiệm giữa người đặt mua (MM), người nhận hàng (Kho) và người trả tiền (FI); nếu sai lệch vượt ngưỡng cho phép, hệ thống tự động **chặn thanh toán (Payment Block)**.

---

### Câu 11: Trình bày quy trình Bán hàng (Order-to-Cash) cơ bản. Phân biệt sự khác biệt về mặt nghiệp vụ và dòng dữ liệu giữa chiến lược Bán hàng từ kho (Sell-from-stock) và Sản xuất theo đơn đặt hàng (Configure-to-order).
- **Quy trình Bán hàng cơ bản (Order-to-Cash – O2C):**
  1. **Tiền bán hàng (Pre-sales):** Tiếp nhận yêu cầu hỏi hàng (*Inquiry*) và gửi báo giá (*Quotation*).
  2. **Tạo Đơn bán hàng (Sales Order – SO):** Chốt đơn với khách; hệ thống kiểm tra tồn kho khả dụng (*ATP*) và hạn mức tín dụng khách hàng.
  3. **Soạn hàng & Đóng gói (Picking & Packing):** Kho tạo lệnh giao hàng (*Outbound Delivery*), lấy hàng và đóng gói.
  4. **Xuất kho giao hàng (Goods Issue – GI):** Trừ kho vật lý, chuyển quyền sở hữu hàng và tự động ghi nhận Giá vốn (COGS).
  5. **Xuất hóa đơn (Billing / Invoice):** Phát hành hóa đơn cho khách, tự động ghi nhận Doanh thu (511) và Phải thu KH (131).
  6. **Thu tiền khách hàng (Customer Payment):** Ghi nhận tiền về và xóa công nợ phải thu (AR).
- **Phân biệt Sell-from-Stock (MTS) vs. Configure-to-Order (CTO/MTO):**
  - **Về nghiệp vụ:**
    - *Sell-from-Stock:* Sản xuất hàng chuẩn hóa **trước** dựa trên dự báo (Forecast) và lưu sẵn trong kho thành phẩm → giao ngay khi khách đặt.
    - *Configure-to-Order:* Chỉ tiến hành cấu hình/lắp ráp/sản xuất **sau khi** khách đặt hàng theo thông số riêng → giảm tồn kho thành phẩm nhưng thời gian chờ giao hàng (*Lead time*) lâu hơn.
  - **Về dòng dữ liệu trong ERP:**
    - *Sell-from-Stock:* `Sales Order` → kiểm tra tồn kho có sẵn (`ATP`) → tạo trực tiếp `Outbound Delivery` → `Goods Issue` từ kho thành phẩm chung.
    - *Configure-to-Order:* `Sales Order` (mang mã cấu hình biến thể) → kích hoạt tạo `Planned Order / Production Order` gắn trực tiếp với mã SO đó → Sản xuất theo BOM/Routing tùy biến → nhập kho riêng cho SO → `Outbound Delivery` → `Goods Issue`.

---

### Câu 12: Trong quy trình thực thi sản xuất, hãy phân biệt vai trò của Định mức nguyên vật liệu (BOM) và Quy trình công nghệ (Routing). Cách hệ thống ERP kết hợp hai loại dữ liệu này để tính toán chi phí sản xuất?
- **Phân biệt vai trò:**
  - **BOM (Bill of Materials – Định mức nguyên vật liệu):** Xác định **thành phần cấu tạo** của sản phẩm (*Cần những nguyên vật liệu/linh kiện gì? Số lượng bao nhiêu cho 1 đơn vị thành phẩm?*).
  - **Routing (Quy trình công nghệ):** Xác định **trình tự các bước chế tạo/lắp ráp** (*Làm qua những công đoạn nào? Thực hiện tại Work Center nào? Tốn bao nhiêu thời gian chuẩn bị, giờ máy và giờ công nhân?*).
- **Cách ERP kết hợp BOM & Routing để tính Chi phí Sản xuất (Product Costing):**
  1. **Chi phí Nguyên vật liệu trực tiếp (từ BOM):** ERP lấy danh sách & số lượng từng linh kiện trong **BOM** nhân với đơn giá vật tư trong **Material Master (Accounting View)**.
  2. **Chi phí Nhân công & Sản xuất chung (từ Routing):** ERP lấy thời gian từng công đoạn trong **Routing** (giờ máy, giờ nhân công) nhân với đơn giá hoạt động (*Activity Rate*) gắn với **Work Center / Cost Center** tương ứng.
  3. **Tổng hợp:** Cộng 2 thành phần trên (cộng thêm tỷ lệ chi phí chung phân bổ nếu có) ra **Tổng giá thành kế hoạch/thực tế** của Lệnh sản xuất (`Production Order`).

---

### Câu 13: Phân tích tác động của bước Xuất kho giao hàng (Goods Issue) trong quy trình bán hàng đối với phân hệ Quản lý kho và phân hệ Tài chính kế toán.
- **1. Tác động đối với phân hệ Quản lý kho (Inventory / Warehouse Management):**
  - **Giảm số lượng tồn kho vật lý** ngay lập tức tại `Plant` và `Storage Location` tương ứng.
  - Tạo ra **Chứng từ vật tư (Material Document)** ghi nhận biến động xuất kho.
  - Cập nhật trạng thái hoàn tất giao hàng trong **Document Flow** của Sales Order và chuyển quyền sở hữu hàng hóa sang khách hàng, kích hoạt điều kiện để lập Hóa đơn (Billing).
- **2. Tác động đối với phân hệ Tài chính kế toán (Financial Accounting – FI):**
  - Hệ thống tự động sinh **Chứng từ Kế toán (Accounting Document)** theo thời gian thực:
    - **Nợ TK Giá vốn hàng bán (`632` – COGS):** Ghi tăng chi phí trên Báo cáo Kết quả hoạt động kinh doanh.
    - **Có TK Hàng tồn kho (`155/156` – Inventory):** Ghi giảm giá trị tài sản hàng tồn kho trên Bảng Cân đối Kế toán.
  - Đảm bảo tính nhất quán tuyệt đối giữa **số lượng kho vật lý** và **giá trị tiền trên sổ sách kế toán**.

---

## NHÓM 4: TÀI CHÍNH, KẾ TOÁN VÀ QUẢN TRỊ KHO

### Câu 14: Hệ thống ERP giúp tích hợp giữa Logistics và Tài chính như thế nào? Giải thích cách hệ thống tự động cập nhật các tài khoản Phải thu (Accounts Receivable) và Phải trả (Accounts Payable) khi phát sinh giao dịch.
- **Cơ chế tích hợp Logistics ↔ Tài chính:**
  - Mọi giao dịch vật lý ở các phân hệ Logistics (`MM` – Mua hàng, `SD` – Bán hàng, `PP` – Sản xuất, `WM` – Kho) đều được cấu hình ánh xạ sẵn với hệ thống tài khoản Sổ cái thông qua **Account Determination** (dựa trên *Valuation Class* của vật tư và *Movement Type*).
  - Khi người dùng Logistics xác nhận giao dịch (GR, GI, Invoice), ERP **tự động sinh đồng thời chứng từ kế toán (FI)** theo thời gian thực — loại bỏ việc kế toán nhập lại tay và đảm bảo sổ kho luôn khớp sổ cái.
- **Cách tự động cập nhật Phải thu (AR) và Phải trả (AP):**
  - Sử dụng kiến trúc **Sổ phụ (Sub-ledger) liên kết Tài khoản Tổng hợp đối chiếu (Reconciliation Account)** trên Sổ cái (GL):
  - **Phải thu (AR – TK 131):** Khi Bán hàng (SD) xuất hóa đơn (`Billing`), ERP tự động ghi **Nợ** vào sổ phụ của từng khách hàng cụ thể và tự động cộng dồn lên TK tổng hợp `131` trên Sổ cái (*Nợ 131 / Có 511, Có 3331*). Khi khách trả tiền, ghi *Nợ 111/112 / Có 131* để tự động cấn trừ công nợ.
  - **Phải trả (AP – TK 331):** Khi Mua hàng (MM) xác nhận hóa đơn NCC (`Invoice Verification`), ERP tự động ghi **Có** vào sổ phụ của từng NCC cụ thể và cập nhật tức thời lên TK tổng hợp `331` (*Nợ GR/IR, Nợ 133 / Có 331*). Khi chi tiền thanh toán, ghi *Nợ 331 / Có 111/112* để xóa nợ.

---

### Câu 15: Trình bày các phương pháp định giá hàng tồn kho phổ biến trên Odoo (Standard Price, Average Price, FIFO). Trong trường hợp giá thị trường biến động mạnh, phương pháp nào sẽ phản ánh giá trị tồn kho sát thực tế nhất?
- **3 phương pháp định giá hàng tồn kho trên Odoo:**
  1. **Standard Price (Giá tiêu chuẩn):** Sản phẩm được định giá theo một mức giá cố định do doanh nghiệp thiết lập thủ công, không tự động thay đổi theo giá mua thực tế. Dễ lập kế hoạch nhưng xa rời giá thị trường nếu giá nhập biến động.
  2. **Average Price – AVCO (Giá bình quân gia quyền):** Mỗi khi có lô hàng mới nhập kho, Odoo tự động tính lại đơn giá bình quân cho toàn bộ hàng tồn dựa trên tổng giá trị chia tổng số lượng hiện có. Giúp làm mượt biến động giá nhưng tạo độ trễ khi giá biến động mạnh.
  3. **FIFO (First-In, First-Out – Nhập trước, Xuất trước):** Hàng nhập vào trước sẽ được xuất bán (tính vào giá vốn COGS) trước; hàng tồn lại trong kho là các lô nhập gần đây nhất.
- **Khi giá thị trường biến động mạnh, phương pháp phản ánh giá trị tồn kho sát thực tế nhất là `FIFO`:**
  - *Giải thích:* Vì các lô hàng mua trước đây (mang mức giá cũ) đã được xuất đi trước. Do đó, số hàng hóa **còn tồn lại trong kho tại thời điểm hiện tại** chính là các lô **mới nhập gần nhất** với mức giá mới nhất, phản ánh sát nhất giá trị thay thế trên thị trường hiện hành (trong khi *Standard Price* không đổi, còn *Average Price* bị pha loãng bởi giá các lô cũ).

---

### Câu 16: "Hiệu ứng Silo" ảnh hưởng như thế nào đến khả năng kiểm soát tồn kho của một doanh nghiệp bán lẻ đa chi nhánh? ERP giúp giải quyết tình trạng "nơi thừa, nơi thiếu" như thế nào?
- **Ảnh hưởng của Hiệu ứng Silo đến tồn kho bán lẻ đa chi nhánh:**
  - Mỗi cửa hàng/chi nhánh lưu dữ liệu tồn kho riêng lẻ trên máy cục bộ/Excel, không nhìn thấy tồn kho của nhau và chậm đồng bộ về trụ sở chính.
  - Dẫn tới **mất khả năng kiểm soát tồn kho toàn chuỗi**: Chi nhánh A cháy hàng (Stockout) gây mất khách và giảm doanh thu, trong khi Chi nhánh B lại dư thừa tồn kho (Overstock) gây đọng vốn, hết hạn hoặc giảm giá xả hàng; bộ phận mua hàng trung tâm lại tiếp tục nhập thêm hàng dù chuỗi vẫn đang dư.
- **Cách ERP giải quyết tình trạng "nơi thừa, nơi thiếu":**
  - **1. Dữ liệu tồn kho tập trung theo thời gian thực (Real-time Inventory Visibility):** Toàn hệ thống (trụ sở + mọi chi nhánh) tra cứu được ngay số lượng tồn kho chính xác từng mã hàng tại từng `Plant / Storage Location`.
  - **2. Điều chuyển hàng nội bộ (Inter-branch Stock Transfer):** Thay vì mua mới, hệ thống cho phép lập lệnh điều chuyển hàng từ chi nhánh dư thừa sang chi nhánh đang thiếu.
  - **3. Hoạch định tái đặt hàng tập trung (Centralized Reordering / MRP):** Dựa trên tồn kho tổng hợp và tốc độ bán thực tế của từng chi nhánh để phân bổ hàng hợp lý và gom đơn đặt mua tập trung giúp giảm chi phí mua hàng.

---

## NHÓM 5: MÔ HÌNH HÓA QUY TRÌNH VÀ ĐỔI MỚI SÁNG TẠO

### Câu 17: Tại sao kỹ năng mô hình hóa quy trình bằng ngôn ngữ BPMN lại quan trọng đối với một chuyên viên triển khai ERP? Hãy nêu ý nghĩa của các ký hiệu: Hình tròn, Hình chữ nhật và Hình thoi trong sơ đồ BPMN.
- **Tầm quan trọng của BPMN với chuyên viên triển khai ERP:**
  - **Cầu nối giao tiếp chuẩn quốc tế:** Giúp bộ phận nghiệp vụ (Business) và đội kỹ thuật (IT/ERP Consultant) hiểu thống nhất quy trình, tránh hiểu sai yêu cầu.
  - **Phân tích As-Is và thiết kế To-Be:** Dễ dàng phát hiện bước dư thừa, nút thắt cổ chai, điểm đứt gãy dữ liệu để tái thiết kế quy trình (BPR) trước khi cấu hình ERP.
  - **Cơ sở cấu hình, kiểm thử & đào tạo:** Làm tài liệu chuẩn (SOP) để cấu hình workflow trong ERP và hướng dẫn nhân viên vận hành.
- **Ý nghĩa 3 ký hiệu cốt lõi trong BPMN:**
  1. **Hình tròn (Event – Sự kiện):** Biểu thị một sự việc xảy ra ảnh hưởng đến luồng quy trình:
     - *Viền mảnh:* Sự kiện bắt đầu (*Start Event*).
     - *Viền đôi:* Sự kiện trung gian (*Intermediate Event*).
     - *Viền đậm:* Sự kiện kết thúc (*End Event*).
  2. **Hình chữ nhật bo góc (Activity / Task – Hoạt động):** Biểu diễn một công việc, hành động cụ thể do con người hoặc hệ thống thực hiện (VD: *Tạo Đơn bán hàng*, *Kiểm tra tồn kho*).
  3. **Hình thoi (Gateway – Cổng điều khiển / Điểm quyết định):** Điều hướng rẽ nhánh hoặc hợp nhất luồng quy trình:
     - **Exclusive – XOR (dấu `X`):** Rẽ nhánh loại trừ (chỉ đi đúng **1 nhánh** thỏa điều kiện — VD: *Còn hàng? Có / Không*).
     - **Inclusive – OR (vòng tròn `O`):** Rẽ nhánh bao gồm (đi **1, nhiều hoặc tất cả các nhánh** thỏa điều kiện — VD: *Kênh thông báo: Email / SMS / App*).
     - **Parallel – AND (dấu `+`):** Tách/gộp các công việc chạy **song song đồng thời** (VD: vừa *Đóng gói hàng* vừa *Lập hóa đơn*).

---

### Câu 18: Phân tích ưu và nhược điểm của việc triển khai ERP theo mô hình Điện toán đám mây (Cloud ERP) so với mô hình cài đặt tại chỗ (On-premise) đối với một doanh nghiệp vừa và nhỏ (SME).
- **Ưu điểm của Cloud ERP (so với On-premise) đối với SME:**
  - **Chi phí đầu tư ban đầu thấp (OPEX thay vì CAPEX):** Trả phí thuê bao theo tháng/năm, không tốn tiền tỷ mua server, bản quyền vĩnh viễn và duy trì đội IT vận hành lớn.
  - **Triển khai nhanh chóng:** Có thể đưa vào sử dụng sau vài tuần – vài tháng, rút ngắn thời gian hoàn vốn.
  - **Tự động nâng cấp & bảo trì:** Nhà cung cấp lo cập nhật tính năng mới, sao lưu và vá lỗi bảo mật.
  - **Linh hoạt truy cập & mở rộng:** Nhân viên làm việc mọi lúc mọi nơi qua Internet; dễ dàng tăng/giảm số lượng user khi SME mở rộng quy mô.
- **Nhược điểm của Cloud ERP (so với On-premise) đối với SME:**
  - **Hạn chế khả năng tùy biến sâu (Customization):** Phải tuân theo khung quy trình chuẩn của nhà cung cấp, khó chỉnh sửa mã nguồn sâu như On-premise.
  - **Phụ thuộc vào Internet & nhà cung cấp:** Mất mạng sẽ gián đoạn vận hành; chi phí thuê bao cộng dồn dài hạn (5–10 năm) có thể cao hơn; rủi ro khóa nhà cung cấp (*Vendor Lock-in*).
  - **Lo ngại về kiểm soát dữ liệu:** Dữ liệu nhạy cảm lưu trên hạ tầng đám mây bên thứ 3 thay vì máy chủ vật lý trong công ty.
- **Kết luận cho SME:** Với nguồn vốn và đội ngũ IT hạn chế, **Cloud ERP** (như Odoo Online, SAP Business ByDesign) thường là lựa chọn tối ưu hơn so với On-premise.

---

### Câu 19: Giả sử một doanh nghiệp đã vận hành ERP thành công và có nguồn dữ liệu tập trung dồi dào. Hãy đề xuất 02 ý tưởng ứng dụng Trí tuệ nhân tạo (AI) để tối ưu hóa quy trình chuỗi cung ứng dựa trên dữ liệu ERP đó.
- **Ý tưởng 1: Dự báo nhu cầu thông minh & Tối ưu tồn kho an toàn động (AI Demand Forecasting & Dynamic Safety Stock)**
  - *Nguồn dữ liệu từ ERP:* Lịch sử đơn bán hàng (SD), biến động xuất nhập tồn kho (Inventory), lịch sử khuyến mãi kết hợp dữ liệu thị trường/mùa vụ.
  - *Quy trình & Mô hình AI (Predictive Analytics Pipeline):* Thu thập & làm sạch dữ liệu từ ERP/CRM → tổng hợp vào kho dữ liệu → huấn luyện mô hình học máy có giám sát (**Supervised Learning / Time-series Forecasting**, tương tự ví dụ **SAP Analytics Cloud – Smart Predict** đạt MAPE 1.94% trong tài liệu `Artificial_Intelligence_in_ERP.pdf`) → tự động đề xuất mức tồn kho an toàn (*Safety Stock*) và lịch đặt hàng MRP tối ưu.
  - *Lợi ích:* Giảm đồng thời tình trạng đứt hàng (Stockout) và tồn kho ứ đọng (tồn kho chiếm 50–80% tài sản ngắn hạn), giải phóng vốn lưu động.
- **Ý tưởng 2: Quản trị rủi ro & Tự động gợi ý Nhà cung cấp tối ưu (AI Supplier Risk & Performance Analytics)**
  - *Nguồn dữ liệu từ ERP:* Lịch sử Đơn mua hàng (PO), thời gian giao hàng thực tế so với cam kết từ Phiếu nhập kho (GR), tỷ lệ hàng lỗi trả về (QM), biến động giá từ Hóa đơn (AP).
  - *Cách AI tối ưu:* Dùng **ML (Supervised / Unsupervised Anomaly Detection)** tự động chấm điểm độ tin cậy của từng NCC theo thời gian thực, phát hiện sớm xu hướng trễ hẹn/tăng giá bất thường để cảnh báo rủi ro đứt gãy chuỗi cung ứng và đề xuất phân bổ đơn hàng sang NCC dự phòng.
  - *Lợi ích:* Nâng cao khả năng chống chịu của chuỗi cung ứng, tối ưu chi phí mua hàng và đảm bảo tiến độ sản xuất.
*(Ý tưởng dự phòng 3: **Chatbot ERP ứng dụng NLP** giảm learning curve cho nhân viên vận hành, hoặc **Bảo trì dự đoán – Predictive Maintenance** tại Work Center để ngăn dừng chuyền đột ngột).*

---

### Câu 20: Phân tích tầm quan trọng của việc "Làm sạch dữ liệu" (Data Cleaning) trước khi đưa dữ liệu vào hệ thống ERP mới. Điều gì sẽ xảy ra nếu dữ liệu gốc (Master Data) bị sai lệch ngay từ đầu?
- **Tầm quan trọng của Data Cleaning trước khi Go-live ERP:**
  - ERP là hệ thống tích hợp chặt chẽ tuân theo nguyên tắc **"Garbage In, Garbage Out" (GIGO)**: dữ liệu đầu vào là "rác" thì mọi tự động hóa và báo cáo đầu ra đều sai lệch.
  - Làm sạch dữ liệu (loại bỏ bản ghi trùng lặp, chuẩn hóa định dạng mã vật tư/KH/NCC, cập nhật số dư tồn kho và công nợ chính xác, xóa dữ liệu lỗi thời) giúp hệ thống mới chạy trơn tru, tăng tốc độ tra cứu và xây dựng niềm tin cho người dùng ngay từ ngày đầu vận hành.
- **Hậu quả nghiêm trọng nếu Master Data bị sai lệch ngay từ đầu:**
  - **1. Sai lệch dây chuyền trên toàn hệ thống:** Vì Master Data được dùng chung bởi nhiều phân hệ, chỉ một lỗi nhỏ (VD: sai đơn vị tính hoặc sai BOM) sẽ làm sai toàn bộ kế hoạch mua hàng (MRP), sai lệnh sản xuất và sai giá thành.
  - **2. Rủi ro tài chính & công nợ:** Trùng lặp mã Khách hàng/NCC khiến hệ thống không kiểm soát được hạn mức tín dụng, gửi nhầm hóa đơn hoặc thanh toán trùng lặp; sai *Valuation Class* làm hệ thống hạch toán sai tài khoản kế toán hàng loạt, sai lệch Báo cáo tài chính.
  - **3. Dự án ERP thất bại do người dùng mất niềm tin:** Khi báo cáo từ ERP không khớp thực tế, nhân viên sẽ bỏ hệ thống và quay lại dùng Excel thủ công, tái lập "Ốc đảo thông tin".

---

> **Bước tiếp theo bắt buộc đọc:** Sau khi nắm chắc 20 câu tự luận gốc của thầy ở trên, hãy học kỹ bộ **6 Đề Tự Luận Dự Đoán Cuối Kỳ & Lời Giải Mẫu (Trọng tâm câu cuối AI + Case Study `RetailMart` + Tính toán MPS + BPMN 3 cổng)** tại [05_Du_Doan_De_Tu_Luan_Cuoi_Ky_Va_Giai_Chi_Tiet_AI.md](05_Du_Doan_De_Tu_Luan_Cuoi_Ky_Va_Giai_Chi_Tiet_AI.md).
