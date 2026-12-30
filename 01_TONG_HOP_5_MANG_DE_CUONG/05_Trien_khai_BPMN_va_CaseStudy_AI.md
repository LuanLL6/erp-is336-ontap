# Mảng 5: Quản Trị Dự Án, Triển Khai ERP, Vẽ BPMN & Đổi Mới Sáng Tạo (AI/Big Data)

> **Trọng tâm Đề cương:** Yếu tố thành công cốt lõi (`CSFs`) • `Cloud ERP` vs `On-premise` (cho SME) • Kỹ năng vẽ **BPMN** chuẩn • Kỹ năng phân tích **Case Study** chọn module ERP • Tư duy ứng dụng **AI & Big Data** trên dữ liệu ERP.
> **Liên hệ Tự luận tủ:** Câu 4, Câu 17, Câu 18, Câu 19, Câu 20.

---

## 1. Các Yếu Tố Thành Công Cốt Lõi (Critical Success Factors – CSFs) Khi Triển Khai ERP

1. **Sự ủng hộ và cam kết của Ban Lãnh đạo cấp cao (Top Management Support) — QUAN TRỌNG SỐ 1 (Câu 4):**
   - *Cấp nguồn lực:* Phê duyệt ngân sách lớn, nhân sự giỏi và thời gian cho dự án dài hạn.
   - *Giải quyết xung đột lợi ích liên phòng ban:* ERP phá vỡ "Ốc đảo thông tin" và tái cấu trúc quy trình (BPR), chắc chắn gây phản kháng giữa các phòng ban → chỉ lãnh đạo cấp cao mới đủ thẩm quyền quyết định và buộc các bên tuân thủ quy trình chuẩn.
   - *Dẫn dắt Quản trị thay đổi (Change Management):* Truyền đạt tầm nhìn rõ ràng, làm gương sử dụng hệ thống mới.
2. **Quản trị thay đổi (Change Management) & Truyền thông nội bộ:** Giảm tâm lý ngại thay đổi, sợ mất quyền lực/mất việc của nhân viên.
3. **Đào tạo người dùng cuối (User Training):** Giúp nhân viên hiểu không chỉ nút bấm mà cả **tác động của thao tác mình lên phòng ban khác** trong quy trình tích hợp.
4. **Chất lượng dữ liệu & Làm sạch dữ liệu (Data Cleaning – Câu 20):** Đảm bảo Master Data chuẩn xác trước khi Go-live (tránh nguyên tắc GIGO).
5. **Tái thiết kế quy trình nghiệp vụ (BPR – Business Process Reengineering) & Hạn chế tùy biến quá mức (Minimal Customization):** Điều chỉnh quy trình theo chuẩn thực hành tốt nhất (Best Practices) của ERP thay vì sửa code phần mềm theo thói quen cũ rườm rà.
6. **Phạm vi dự án rõ ràng & Đội ngũ triển khai có năng lực** (chọn đúng đối tác tư vấn & nhà cung cấp ERP).

---

## 2. Mô Hình Triển Khai: Cloud ERP vs. On-Premise (Đặc Biệt Cho SME – Câu 18)

| Tiêu chí | Cloud ERP (SaaS – VD: Odoo Online, SAP S/4HANA Cloud) | On-Premise ERP (Cài đặt tại chỗ) |
| :--- | :--- | :--- |
| **Chi phí ban đầu (CAPEX vs OPEX)** | **Thấp**, trả phí thuê bao định kỳ (**OPEX**), không cần mua máy chủ. | **Rất cao** (**CAPEX**): mua license vĩnh viễn, máy chủ, hạ tầng mạng, đội IT vận hành. |
| **Thời gian triển khai** | **Nhanh** (vài tuần – vài tháng), dùng ngay qua trình duyệt. | **Lâu** (6 tháng – vài năm), cài đặt phức tạp. |
| **Bảo trì & Nâng cấp** | Nhà cung cấp tự động cập nhật tính năng & vá lỗi bảo mật. | Doanh nghiệp tự chịu trách nhiệm bảo trì, nâng cấp tốn kém. |
| **Khả năng mở rộng & Truy cập** | Mở rộng user linh hoạt; làm việc mọi lúc mọi nơi qua Internet. | Khó mở rộng nhanh (phải nâng cấp phần cứng); phụ thuộc mạng nội bộ/VPN. |
| **Tùy biến (Customization)** | **Hạn chế hơn** (theo khung chuẩn của nhà cung cấp). | **Rất cao**, toàn quyền can thiệp mã nguồn & cơ sở dữ liệu. |
| **Kiểm soát dữ liệu & Bảo mật** | Dữ liệu lưu trên máy chủ bên thứ 3; phụ thuộc kết nối Internet. | **Toàn quyền kiểm soát** dữ liệu vật lý nội bộ (phù hợp ngành yêu cầu bảo mật tối đa). |
| **Phù hợp với SME?** | **Rất phù hợp cho SME** (vốn hạn chế, ít nhân sự IT, cần triển khai nhanh và linh hoạt). | Thường phù hợp doanh nghiệp lớn, quy trình đặc thù cao, có sẵn đội IT mạnh. |

---

## 3. Kỹ Năng Vẽ BPMN (Business Process Model and Notation – Câu 17)

### Vì sao BPMN quan trọng với chuyên viên triển khai ERP?
- **Ngôn ngữ giao tiếp chung:** Là cầu nối trực quan, chuẩn quốc tế giữa **bộ phận nghiệp vụ (Business Users)** và **đội kỹ thuật/triển khai ERP (IT/Consultants)**, tránh hiểu nhầm yêu cầu.
- **Phân tích hiện trạng (As-Is) & Thiết kế tương lai (To-Be):** Giúp nhìn rõ nút thắt cổ chai, bước thừa, điểm đứt gãy dữ liệu để tái thiết kế quy trình (BPR) trước khi cấu hình phần mềm.
- **Chuẩn hóa & Đào tạo:** Làm tài liệu hướng dẫn vận hành chuẩn (SOP) và đào tạo người dùng cuối.

### 3 Ký hiệu cốt lõi bắt buộc thuộc & vẽ chuẩn bằng tay

| Ký hiệu | Hình dạng | Ý nghĩa & Phân loại khi vẽ thi |
| :--- | :--- | :--- |
| **1. Event (Sự kiện)** | **Hình tròn** | Đánh dấu điều gì đó xảy ra:<br>• **Viền mảnh:** Sự kiện bắt đầu (*Start Event* — VD: Nhận yêu cầu mua hàng).<br>• **Viền đôi:** Sự kiện trung gian (*Intermediate Event* — chờ thời gian, nhận hóa đơn).<br>• **Viền đậm:** Sự kiện kết thúc (*End Event* — VD: Hoàn tất thanh toán). |
| **2. Activity / Task (Hoạt động)** | **Hình chữ nhật bo góc** | Biểu diễn một công việc/thao tác cụ thể cần thực hiện (VD: *Tạo đơn bán hàng*, *Kiểm tra tồn kho*, *Xuất hóa đơn*). Luôn đặt tên dạng **Động từ + Danh từ**. |
| **3. Gateway (Cổng điều khiển / Điểm quyết định)** | **Hình thoi** | Rẽ nhánh hoặc hợp nhất luồng quy trình:<br>• **Exclusive – XOR (dấu X hoặc để trống):** Rẽ nhánh loại trừ (*Chỉ đi 1 nhánh duy nhất* — VD: *Hàng còn kho? Có / Không*).<br>• **Inclusive – OR (vòng tròn `O`):** Rẽ nhánh *bao gồm* (*Chọn 1, nhiều hoặc tất cả các nhánh* thỏa điều kiện — VD: *Gửi email / SMS / thông báo app* tùy tùy chọn khách hàng).<br>• **Parallel – AND (dấu +):** Thực hiện *Song song đồng thời* tất cả các nhánh (VD: vừa *Đóng gói hàng* vừa *Lập hóa đơn*). |

*Thành phần bổ trợ ghi điểm tối đa khi vẽ trên giấy:*
- **Pool & Swimlanes (Bể & Làn bơi):** Chia ngang thành từng làn đại diện cho từng phòng ban (VD: *Khách hàng*, *Bán hàng*, *Kho*, *Kế toán*) để thấy rõ ai làm bước nào.
- **Sequence Flow (Mũi tên nét liền):** Thứ tự thực hiện giữa các bước trong cùng 1 tổ chức.
- **Message Flow (Mũi tên nét đứt):** Trao đổi thông tin/chứng từ giữa 2 tổ chức khác nhau (VD: Khách hàng ↔ Công ty).

---

## 4. Khung Tư Duy Phân Tích Case Study & Đề Xuất Module ERP

Khi gặp bài **Case Study doanh nghiệp** trong phần Tự luận (3 điểm), trình bày theo công thức 4 bước ăn trọn điểm:
1. **Nhận diện "Nỗi đau" (Pain Points):** Chốt rõ doanh nghiệp đang bị *Silo Effect*, sai lệch tồn kho, chậm xử lý đơn hàng, thất thoát mua hàng, hay báo cáo tài chính trễ.
2. **Đề xuất Module ERP tương ứng & Lý do:**
   - Mất khách hàng, chăm sóc kém, báo giá chậm → **CRM & Sales (SD)**.
   - Tồn kho sai lệch, nơi thừa nơi thiếu, không kiểm soát nhập xuất → **Inventory / Warehouse Management (WM)**.
   - Mua trùng, giá mua không minh bạch, thanh toán nhầm hóa đơn → **Purchasing (MM)** (áp dụng *3-way match*).
   - Báo cáo tài chính chậm, đối chiếu công nợ thủ công dễ sai → **Accounting / Finance (FI/CO)** (tích hợp bút toán tự động).
   - Trễ tiến độ sản xuất, thiếu nguyên vật liệu → **Manufacturing / Production (PP)** (dùng *BOM, Routing, MRP*).
3. **Vẽ sơ đồ BPMN luồng To-Be** (chia rõ Swimlane các phòng ban + đầy đủ Vòng tròn, Hình chữ nhật, Hình thoi).
4. **Đề xuất ứng dụng AI / Big Data tối ưu hóa (Câu 19):** Luôn gắn trực tiếp với **dữ liệu đầu vào sẵn có từ ERP** → **Mô hình AI xử lý** → **Giá trị kinh doanh cụ thể**.

### 3 Ý Tưởng Ứng Dụng AI & Big Data Trên Dữ Liệu ERP (Học thuộc để dùng cho Câu 19 & Case Study)
1. **Dự báo nhu cầu thông minh & Tối ưu tồn kho (AI Demand Forecasting & Dynamic Safety Stock):**
   - *Dữ liệu từ ERP:* Lịch sử đơn bán hàng (SD), biến động tồn kho (Inventory), xu hướng mùa vụ kết hợp dữ liệu bên ngoài (thời tiết, lễ Tết).
   - *Giá trị:* Dự báo nhu cầu chính xác hơn phương pháp truyền thống, tự động điều chỉnh mức tồn kho an toàn (*Safety Stock*) và lịch đặt hàng MRP, giảm đồng thời hàng tồn ứ đọng lẫn tình trạng đứt hàng.
2. **Đánh giá rủi ro & Lựa chọn Nhà cung cấp tối ưu (AI Supplier Risk & Performance Analytics):**
   - *Dữ liệu từ ERP:* Lịch sử đơn mua hàng (PO), tỷ lệ giao hàng đúng hạn (Lead time thực tế từ GR), tỷ lệ hàng lỗi (QM), biến động giá hóa đơn.
   - *Giá trị:* Chấm điểm tín nhiệm NCC theo thời gian thực, cảnh báo sớm nguy cơ đứt gãy nguồn cung để tự động gợi ý NCC dự phòng.
3. **Phát hiện bất thường & Gian lận tài chính / Bảo trì dự đoán (Anomaly Detection / Predictive Maintenance):**
   - *Dữ liệu từ ERP:* Hóa đơn thanh toán (AP), bút toán kế toán (FI) hoặc nhật ký vận hành máy móc tại *Work Center* (PP).
   - *Giá trị:* Tự động phát hiện hóa đơn trùng/bất thường trước khi thanh toán hoặc dự đoán máy sắp hỏng để bảo trì trước khi dừng dây chuyền.

---

## 5. Tổng Hợp AI Trong ERP (Theo Tài Liệu `Artificial_Intelligence_in_ERP.pdf`)

### 5.1. 4 Loại AI & 3 Nhánh Học Máy (Machine Learning)
- **4 cấp độ AI:**
  1. *Reactive Machine:* Không có bộ nhớ, chỉ xử lý tình huống tức thời chuyên biệt 1 việc (VD: *IBM Deep Blue*).
  2. *Limited Memory AI:* Học từ dữ liệu lịch sử lưu trong bộ nhớ để ra quyết định (**AI trong ERP hiện đại thuộc nhóm này** — VD: dự báo doanh số, nhận diện hình ảnh).
  3. *Theory of Mind AI:* Tương lai — hiểu cảm xúc và hành vi xã hội của con người.
  4. *Self-Aware AI:* Giả thuyết tương lai — máy tự nhận thức độc lập.
- **3 nhánh Machine Learning (ML):**
  - **Supervised Learning (Học có giám sát):** Học từ dữ liệu **đã gán nhãn** (Input + Output mẫu) → dùng cho *dự báo doanh số*, *phát hiện gian lận hóa đơn*, *chấm điểm khách hàng tiềm năng (Lead Scoring)*.
  - **Unsupervised Learning (Học không giám sát):** Tự tìm **mẫu ẩn / gom cụm** từ dữ liệu chưa gán nhãn → dùng cho *phân khúc khách hàng*, *phát hiện hành vi bất thường*.
  - **Reinforcement Learning (Học tăng cường):** Học qua **thử – sai – phản hồi thưởng/phạt** → dùng cho *định giá động (Dynamic Pricing)*, *tự động hóa công nghiệp / robot kho*.
- **Deep Learning & Neural Networks:** Mạng nơ-ron nhiều lớp ẩn (*Input Layer → Hidden Layers → Output Layer*) xử lý dữ liệu phức tạp (tài chính, CSKH, dự báo). **NLP (Natural Language Processing)** giúp chatbot ERP hiểu ngôn ngữ tự nhiên, **giảm đường cong học tập (learning curve)** cho người dùng ERP.

### 5.2. 5 Mảng Ứng Dụng AI Chính Trong ERP
1. **Customer Service (Chatbot & Trợ lý ảo NLP):** Tự động giải đáp 24/7, giảm thao tác tra cứu menu phức tạp và rút ngắn thời gian đào tạo ERP (giảm learning curve).
2. **Sales Automation & B2B/B2C Sales:** Chấm điểm cơ hội (*Lead Scoring* dựa trên lịch sử CRM/email), gợi ý bán chéo/bán thêm (*Up-sell / Cross-sell*), tối ưu giá bán. *(Theo nghiên cứu Harvard Business Review trích trong tài liệu: AI giúp tăng lead >50%, giảm chi phí 40–60%, giảm thời gian gọi 60–70%.)*
3. **Inventory Management:** Tự động hóa theo dõi tồn kho thời gian thực, robot kho, khai phá dữ liệu tiêu thụ (*Data Mining*) và **giảm sai số dự báo** (tồn kho chiếm 50–80% tài sản ngắn hạn của doanh nghiệp).
4. **Financial Management:** Tự động tạo/gửi/đối chiếu hóa đơn, hỗ trợ khóa sổ tháng/năm và hạn chế sai sót nhập liệu thủ công.
5. **Predictive Analytics (Phân tích dự đoán — VD: SAP Analytics Cloud):**
   - **Quy trình 5 bước:** `(1) Xác định bài toán & nguồn dữ liệu ERP/CRM` → `(2) Thu thập dữ liệu (bổ sung nguồn ngoài nếu cần)` → `(3) Tổng hợp & lưu CSDL` → `(4) Huấn luyện mô hình & tạo báo cáo nâng cao (Time-series Forecasting)` → `(5) Ra quyết định kinh doanh`.
   - **Minh họa thực tế trong tài liệu:** Dùng *SAP Analytics Cloud (Smart Predict)* dự báo doanh số nhựa theo chuỗi thời gian (`plasticsales.csv`, biến thời gian + biến doanh số) đạt **MAPE = 1.94%** (sai số rất thấp).

---

## 6. Công Nghệ Bổ Trợ & Thực Hành Odoo 20 (Từ Moodle IS336.R12 & `ERP_08`)

### 6.1. So Sánh Nhanh Barcode vs. RFID (Bài tập quá trình 17/11 & `ERP_08`)
| Tiêu chí | Barcode (Mã vạch) | RFID (Sóng vô tuyến) |
| :--- | :--- | :--- |
| **Cách quét** | Quét quang học **từng mã một**, cần đường nhìn thẳng (line-of-sight). | Đọc **nhiều thẻ cùng lúc** từ xa bằng sóng vô tuyến, không cần nhìn thẳng. |
| **Chi phí** | **Rất rẻ**, dễ in và dán lên mọi sản phẩm. | Cao hơn (thẻ chip + đầu đọc chuyên dụng). |
| **Khả năng lưu trữ & cập nhật** | Dữ liệu tĩnh, dung lượng nhỏ, dễ rách/mờ. | Lưu nhiều thông tin hơn, **đọc/ghi cập nhật được**, bền hơn. |
| **Ứng dụng ERP** | Bán lẻ POS, kho SME, kiểm kê thủ công. | Quản lý kho tự động quy mô lớn, theo dõi pallet/container theo thời gian thực. |

### 6.2. Các Khái Niệm Kỹ Thuật Cốt Lõi Của Odoo 20 Trong Đồ Án IS336.R12
- **`Perpetual (at invoicing)`:** Chế độ định giá tồn kho tự động theo thời gian thực tại thời điểm xác nhận hóa đơn (xác nhận hóa đơn bán tự sinh bút toán `COGS` – Giá vốn hàng bán). Kết hợp phương pháp `FIFO` hoặc `AVCO`.
- **`Bill Control = Received quantities`:** Ép kiểm soát 3 bên (*3-Way Match*): chỉ cho phép lập/xác nhận hóa đơn NCC theo đúng số lượng thực nhận trên phiếu nhập kho.
- **Chuỗi vận hành thực chiến:** `Backorder` (nhận/giao thiếu tạo phiếu phần còn lại) • `Return` & `Credit Note` (khách trả hàng & giảm trừ công nợ) • `Scrap` (ghi nhận hao hụt NVL trong lệnh SX) • `MTO` (`Replenish on Order` nối SO → MO tự động) • `Reordering Rule` (`Min/Max` tự tạo RFQ mua NVL).
- **Tích hợp & Tự động hóa hiện đại:**
  - **`Automation Rules` + `Send Webhook Notification`:** Bắt sự kiện (`State is set to`, `Based on date field`, `On create`) để tự tạo Activity, gửi message hoặc gọi Webhook sang **n8n → Telegram / Google Sheets / AI Service**.
  - **Odoo 20 `JSON-2 API`:** `POST https://<database>.odoo.com/json/2/<model>/<method>` với header `Authorization: bearer <API key>` (thay thế XML-RPC/JSON-RPC cũ).
