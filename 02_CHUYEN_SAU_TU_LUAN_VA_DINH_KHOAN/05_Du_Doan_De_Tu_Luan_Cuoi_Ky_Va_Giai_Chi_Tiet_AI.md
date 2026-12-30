# Dự Đoán Đề Tự Luận Cuối Kỳ (IS336.R12 – UIT) & Lời Giải Mẫu 10/10

> **Biên soạn ngày:** 2026-12-30 • **Nguồn tổng hợp:** Đề cương ôn tập cuối kỳ, 17 bài tập Moodle IS336.R12 (GV: Văn Đức Sơn Hà), Đồ án Odoo 20, tài liệu `Artificial_Intelligence_in_ERP.pdf`, slide `ERP_08_RFID_BI_Mobile_Cloud`, và 2 đề thi thật UIT (`ERP_de1.pdf`, `2021-2022_IS336_132.pdf`).

---

## PHẦN 1: GIẢI ĐÁP — "CÂU TỰ LUẬN CUỐI CÓ LIÊN QUAN ĐẾN AI KHÔNG?"

**Nhận định của bạn RẤT CHÍNH XÁC — xác suất cực cao (gần như chắc chắn ≥ 85–90%)** câu tự luận cuối sẽ rơi vào **ứng dụng AI / Big Data tối ưu hóa trên dữ liệu ERP** (hoặc là ý cuối của bài Case Study doanh nghiệp). Có **4 bằng chứng rõ ràng** từ chính khóa học của thầy Văn Đức Sơn Hà:

1. **Mục III Đề cương ôn tập cuối kỳ của thầy** ghi trực tiếp kỹ năng cuối cùng cần thi:
   > *"Tư duy tối ưu hóa: Biết cách đề xuất ứng dụng công nghệ mới **(AI, Big Data)** dựa trên nguồn dữ liệu sẵn có từ ERP để dự báo nhu cầu hoặc quản trị rủi ro."*
2. **Câu 19/20 trong bộ tự luận trọng tâm** do chính thầy biên soạn hỏi thẳng về: *"đề xuất 02 ý tưởng ứng dụng Trí tuệ nhân tạo (AI) để tối ưu hóa quy trình chuỗi cung ứng dựa trên dữ liệu ERP"*.
3. **Thư mục `THAM KHẢO/` trên Google Drive** thầy đặt riêng một luận văn 37 trang chuyên về **`Artificial_Intelligence_in_ERP.pdf`** (bao quát AI/ML/Deep Learning, Chatbot NLP, Sales Lead Scoring, Inventory, Financial Management, Predictive Analytics Pipeline với SAP Analytics Cloud).
4. **Đề đồ án Odoo 20 (`De_Bai_Nhom.pdf`) & xu hướng đề thi UIT:**
   - Trong đề thi năm `2021-2022_IS336_132`, khoa HTTT hỏi công nghệ mới hot lúc đó là **Blockchain** trong chuỗi cung ứng.
   - Đến năm **2026**, đề đồ án mục **B9** và **B13** của thầy trực tiếp gợi ý *"dùng mô hình AI để dự báo nhu cầu nguyên vật liệu hoặc tồn kho tối ưu"* và tự động hóa tích hợp `Automation Rules` + `Webhook/n8n` + `JSON-2 API`.

---

## PHẦN 2: 6 ĐỀ TỰ LUẬN DỰ ĐOÁN XÁC SUẤT CAO NHẤT & LỜI GIẢI MẪU

### ĐỀ DỰ ĐOÁN 1 (Xác suất ⭐⭐⭐⭐⭐ — Case Study `RetailMart` trích nguyên văn từ Bài tập BPMN 2 trên Moodle)

> **Đề bài:** Công ty **RetailMart** là chuỗi bán lẻ thời trang gồm **20 cửa hàng tại Việt Nam và 1 kênh bán hàng trực tuyến**. Hiện tại:
> - Mỗi cửa hàng quản lý tồn kho bằng Excel riêng.
> - Bộ phận mua hàng phải gọi điện/email từng cửa hàng để kiểm tra nhu cầu nhập hàng.
> - Thông tin khách hàng lưu rời rạc giữa website và cửa hàng.
> - Ban giám đốc mất **5–7 ngày** để tổng hợp báo cáo doanh thu và tồn kho.
> - Xảy ra tình trạng **cửa hàng A hết hàng nhưng cửa hàng B còn nhiều**, và **khách đặt online báo còn hàng nhưng thực tế đã hết**.
>
> **Yêu cầu:**
> **(a)** Nhận diện các vấn đề gốc rễ và đề xuất các phân hệ (module) ERP cần triển khai.
> **(b)** Vẽ sơ đồ **BPMN** mô tả quy trình khách hàng đến cửa hàng mua sản phẩm có hỗ trợ từ hệ thống ERP (mức nghiệp vụ).
> **(c)** Sau khi vận hành ERP ổn định 1 năm, hãy đề xuất **03 ý tưởng ứng dụng AI/Big Data** khai thác dữ liệu sẵn có của RetailMart để tối ưu doanh thu và tồn kho.

#### Lời giải mẫu 10/10

**(a) Nhận diện vấn đề & Đề xuất 5 Module ERP:**
- **Vấn đề cốt lõi:** RetailMart mắc nặng hội chứng **"Ốc đảo thông tin" (Information Silos)** do dữ liệu phân tán trên Excel cục bộ, không đồng bộ thời gian thực giữa 20 cửa hàng và website:
  - Gây mất cân bằng tồn kho (*nơi thừa gây đọng vốn, nơi thiếu gây mất khách*).
  - Gây **tồn kho ảo** (bán vượt tồn thực trên kênh online) làm suy giảm uy tín thương hiệu.
  - Mua hàng thủ công dễ đặt trùng/thiếu; Ban giám đốc ra quyết định chậm (độ trễ báo cáo 5–7 ngày).
- **5 Module ERP đề xuất:**
  1. **`Sales (SD / POS)`:** Quản lý giao dịch bán tại 20 cửa hàng (POS) và đơn online trên 1 hệ thống; kiểm tra tồn kho khả dụng (**ATP – Available-to-Promise**) ngay lúc chốt đơn.
  2. **`Inventory (WM)`:** Quản lý tồn kho tập trung theo từng cửa hàng/kho (`Storage Location`) theo thời gian thực (**Real-time**), hỗ trợ điều chuyển hàng nội bộ (*Inter-branch Transfer*) và đồng bộ ngay lên website.
  3. **`Purchasing (MM)`:** Tập trung hóa nhu cầu mua từ toàn chuỗi, thiết lập *Reordering Rule (Min/Max)* tự động tạo đề xuất mua/PO và kiểm soát hóa đơn bằng *3-Way Match*.
  4. **`Accounting (FI)`:** Tự động hạch toán doanh thu, giá vốn (`COGS`), công nợ và kết xuất báo cáo doanh thu/tồn kho tức thời (giảm từ 5–7 ngày xuống vài giây).
  5. **`CRM`:** Hợp nhất hồ sơ khách hàng (*Customer Master*) giữa website và 20 cửa hàng thành **1 góc nhìn 360°** để chăm sóc và tích điểm đa kênh.

**(b) Sơ đồ BPMN Quy trình bán hàng tại cửa hàng RetailMart (vẽ chuẩn Swimlanes):**

```mermaid
flowchart LR
    subgraph KH["Khách hàng"]
        S0(("Đến cửa hàng\ncó nhu cầu mua"))
        K1["Thanh toán &\nNhận hàng"]
    end

    subgraph NV["Nhân viên bán hàng (POS / Sales)"]
        A1["Tiếp nhận & Tra cứu\nsản phẩm trên ERP"]
        G1{"Còn hàng\ntại cửa hàng?"}
        G2{"Cửa hàng khác\ncòn hàng?"}
        A2["Tư vấn chuyển hàng /\nĐặt giao online"]
        A3["Chốt đơn bán &\nNhận thanh toán"]
        A4["Báo hết hàng &\nGhi nhận nhu cầu (CRM)"]
    end

    subgraph ERP["Hệ thống ERP (Inventory / Accounting / CRM)"]
        E1["Cập nhật trừ tồn kho\nreal-time & đồng bộ web"]
        E2["Tự động ghi nhận\ndoanh thu & COGS (FI)"]
        E3["Cập nhật lịch sử mua\nvào hồ sơ khách (CRM)"]
        E4(("Hoàn tất\ngiao dịch"))
    end

    S0 -.-> A1 --> G1
    G1 -- "Còn" --> A3
    G1 -- "Hết" --> G2
    G2 -- "Có" --> A2 --> A3
    G2 -- "Không" --> A4 --> E4
    A3 -.-> K1 -.-> E1
    E1 --> E2
    E1 --> E3
    E2 --> E4
    E3 --> E4
```
*(Lưu ý khi vẽ tay trên giấy thi: Kẻ 3 làn bơi rõ ràng; `S0` hình tròn viền mảnh; `E4` hình tròn viền đậm; các ô việc hình chữ nhật bo góc ghi Động từ + Danh từ; `G1`/`G2` hình thoi có dấu `X` (XOR); tách 2 nhánh song song xuống `E2` và `E3` có thể vẽ thêm cổng **AND (`+`)** để ăn điểm tối đa; mũi tên giao tiếp với Khách hàng vẽ **nét đứt**).*

**(c) 03 Ứng dụng AI/Big Data trên dữ liệu ERP của RetailMart:**

| # | Ý tưởng AI | Dữ liệu đầu vào từ ERP | Kỹ thuật AI/ML | Đầu ra & KPI kỳ vọng |
| :-: | :--- | :--- | :--- | :--- |
| **1** | **Dự báo nhu cầu theo từng chi nhánh & Gợi ý điều chuyển kho thông minh** | Lịch sử Sales Order (SD) 20 cửa hàng + online, tồn kho thực (WM), mùa vụ/lễ Tết/khuyến mãi | *Supervised ML / Time-series Forecasting* (tương tự SAP Analytics Cloud) | Tự động dự báo sức mua từng mã size/màu ở mỗi cửa hàng và đề xuất lệnh điều chuyển từ shop thừa sang shop thiếu → **giảm 25–35% tồn kho ảo/đọng vốn**, giảm đứt hàng. |
| **2** | **Cá nhân hóa bán hàng & Chatbot tư vấn đa kênh** | Hồ sơ CRM 360°, lịch sử mua online + tại quầy, tồn kho real-time | *Unsupervised Learning* (phân cụm KH) + *NLP Chatbot* + *Recommendation System* | Tự động gợi ý phối đồ (*Cross-sell/Up-sell*), chatbot trả lời còn hàng ở cửa hàng gần nhất 24/7 → **tăng tỷ lệ chuyển đổi và giá trị đơn hàng trung bình (AOV)**. |
| **3** | **Phát hiện bất thường tồn kho ảo & gian lận giao dịch** | Log nhập/xuất/điều chỉnh kiểm kê (Inventory), hóa đơn hủy/hoàn tiền (Accounting), giao dịch POS | *Anomaly Detection* (Unsupervised ML) | Cảnh báo sớm mã hàng có chênh lệch tồn kho bất thường giữa ERP và thực tế hoặc nhân viên hủy hóa đơn bất thường → **giảm thất thoát, bảo vệ uy tín bán online**. |

- **Điều kiện tiên quyết để AI chạy đúng:** Phải thực hiện **Làm sạch dữ liệu (Data Cleaning)** trước (chuẩn hóa 1 mã SKU duy nhất toàn chuỗi, xóa trùng hồ sơ khách hàng, kiểm kê chính xác tồn đầu kỳ) — nếu không sẽ dính nguyên tắc **GIGO (Garbage In, Garbage Out)**.

---

### ĐỀ DỰ ĐOÁN 2 (Xác suất ⭐⭐⭐⭐⭐ — Câu Tự Luận Cuối Chuyên Sâu Về AI Trong ERP)

> **Đề bài:** Phân tích vai trò của Trí tuệ nhân tạo (AI) đối với hệ thống ERP hiện đại. Trình bày quy trình Phân tích dự đoán (*Predictive Analytics*) trên dữ liệu ERP, nêu rõ ít nhất 03 phân hệ ERP hưởng lợi nhiều nhất từ AI (kèm ví dụ/kỹ thuật ML tương ứng), và phân tích các thách thức/điều kiện cần khi triển khai AI vào ERP.

#### Lời giải mẫu 10/10
1. **Vì sao ERP hiện đại cần tích hợp AI?**
   - ERP truyền thống giỏi **thu thập, tích hợp và ghi nhận** giao dịch thời gian thực (*Single Source of Truth*), nhưng các phiên bản đầu **yếu về khả năng tự phân tích sâu và dự đoán tương lai**.
   - AI (chủ yếu thuộc nhóm **Limited Memory AI** — học từ dữ liệu lịch sử) bổ sung năng lực *tự học, dự đoán, phát hiện bất thường và tự động hóa tác vụ lặp lại*, biến ERP từ hệ thống ghi chép thụ động thành **hệ thống hỗ trợ ra quyết định thông minh**.
2. **Quy trình Phân tích dự đoán (*Predictive Analytics Pipeline*) 5 bước trên ERP** *(theo `Artificial_Intelligence_in_ERP.pdf`)*:
   - **Bước 1:** Xác định bài toán kinh doanh & chọn dữ liệu liên quan trong ERP/CRM (bổ sung dữ liệu thị trường bên ngoài nếu thiếu).
   - **Bước 2:** Thu thập và làm sạch dữ liệu (loại trùng lặp, xử lý dữ liệu thiếu).
   - **Bước 3:** Tổng hợp và lưu trữ tập trung trong CSDL / kho dữ liệu.
   - **Bước 4:** Huấn luyện mô hình Machine Learning (*Supervised / Unsupervised / Time-series*) và xuất báo cáo phân tích nâng cao.
   - **Bước 5:** Ra quyết định nghiệp vụ (điều chỉnh kế hoạch sản xuất, giá bán, tồn kho an toàn) và liên tục cập nhật mô hình bằng dữ liệu mới.
   - *Minh họa thực tế:* **SAP Analytics Cloud (Smart Predict)** dùng dữ liệu lịch sử doanh số nhựa (`plasticsales.csv`, cặp biến ngày tháng + doanh số) huấn luyện mô hình dự báo chuỗi thời gian đạt sai số **MAPE chỉ 1,94%**.
3. **Ứng dụng AI trên 4 phân hệ ERP trọng điểm:**
   - **Customer Service (Chatbot & NLP):** Trợ lý ảo hiểu ngôn ngữ tự nhiên giúp trả lời khách 24/7 và giúp nhân viên tra cứu ERP trực quan hơn (**giảm learning curve** — rào cản học dùng SAP/Oracle/Odoo).
   - **Sales & CRM (*Sales Automation*):** *Supervised ML* chấm điểm cơ hội (*Lead Scoring*) dựa trên lịch sử email/giao dịch thay vì cảm tính; gợi ý *Up-sell/Cross-sell*; định giá động (*Reinforcement Learning*). *(HBR trích dẫn trong tài liệu: AI giúp tăng lead >50%, giảm chi phí 40–60%, giảm thời gian gọi 60–70%.)*
   - **Inventory & Supply Chain:** Tự động giám sát tồn kho thời gian thực, robot kho, giảm sai số dự báo nhu cầu & tối ưu *Safety Stock* (rất quan trọng vì tồn kho thường chiếm **50–80% tài sản ngắn hạn**).
   - **Finance & Accounting:** Tự động bóc tách/nhập hóa đơn, đối chiếu *3-Way Match*, phát hiện gian lận thanh toán trùng/bất thường (*Anomaly Detection*), hỗ trợ khóa sổ tháng/năm ít sai sót.
4. **4 Thách thức & Điều kiện thành công khi tích hợp AI vào ERP:**
   - **Chất lượng dữ liệu (*GIGO*):** Phải làm sạch *Master Data* và lịch sử giao dịch trước khi huấn luyện AI.
   - **Chi phí & bài toán ROI:** Đặc biệt với SME, cần chọn **Cloud ERP tích hợp sẵn AI** thay vì tự xây mô hình từ đầu.
   - **Bảo mật & Quyền riêng tư:** Kiểm soát phân quyền chặt chẽ, che khóa API/dữ liệu nhạy cảm khi kết nối mô hình AI bên ngoài qua API/Webhook.
   - **Yếu tố con người & Quản trị thay đổi:** Cần cam kết của ban lãnh đạo và đào tạo nhân viên hiểu cách phối hợp với gợi ý AI (không ỷ lại mù quáng).

---

### ĐỀ DỰ ĐOÁN 3 (Xác suất ⭐⭐⭐⭐ — Case Study Sản Xuất SME Tích Hợp P2P–PP–O2C, 3-Way Match & Cloud ERP Odoo)

> **Đề bài:** Một xưởng sản xuất vừa và nhỏ (60 nhân viên, chưa có đội IT chuyên sâu) gặp vấn đề: mua trùng NVL và thanh toán nhầm khi NCC giao thiếu; giá NVL biến động mạnh mỗi tháng làm sai lệch giá thành; hay trễ đơn hàng do không rõ tiến độ sản xuất.
> Hãy đề xuất: **(a)** Mô hình triển khai ERP (Cloud vs On-Premise); **(b)** Cơ chế kiểm soát 3 bên (*3-Way Match*), luồng nối bán → sản xuất (`MTO`), và phương pháp định giá tồn kho trên Odoo; **(c)** 01 sơ đồ BPMN P2P hoặc bút toán tự động chính; **(d)** 01 ứng dụng AI.

#### Khung lời giải mẫu 10/10
- **(a) Mô hình triển khai:** Chọn **Cloud ERP** (VD: Odoo Online Enterprise) — chi phí đầu tư ban đầu thấp (**OPEX** thay vì **CAPEX**), triển khai nhanh (vài tuần – vài tháng), không cần đội IT tự quản server, nhà cung cấp tự nâng cấp và bảo mật.
- **(b) Thiết kế nghiệp vụ trên Odoo:**
  - *Chống thanh toán nhầm giao thiếu:* Bật **`Bill Control = Received quantities`** để thực thi **3-Way Match (`PO = GR = Vendor Invoice`)** — chỉ được lập hóa đơn trả tiền theo đúng số lượng thực nhận trên phiếu nhập kho (phần giao thiếu tạo **Backorder**).
  - *Nối bán – sản xuất – mua:* Cấu hình `BoM` + `Routing/Work Center` + bật route **`Replenish on Order (MTO)` + `Manufacture`** cho thành phẩm (khi xác nhận đơn bán → tự sinh Lệnh sản xuất `MO`); gắn **`Reordering Rule (Min/Max)`** cho NVL (xuống dưới Min tự tạo RFQ mua thêm).
  - *Định giá tồn kho khi giá biến động mạnh:* Bật **`Perpetual (at invoicing)`** và chọn **`FIFO`** (Nhập trước – Xuất trước) vì hàng tồn cuối kỳ mang giá các lô mới nhập gần nhất → phản ánh **sát thực tế thị trường nhất** (so với *Standard Price* đứng yên và *AVCO* bị trễ).
- **(c) Bút toán tự động chuẩn hệ thống TK Việt Nam (P2P–PP–O2C):**
  - Nhập kho NVL / Xác nhận hóa đơn NCC: `Nợ TK 152` (NVL), `Nợ TK 133` (VAT đầu vào) / `Có TK 331` (Phải trả NCC).
  - Thanh toán NCC: `Nợ TK 331` / `Có TK 111/112`.
  - Xác nhận hóa đơn bán (Odoo `Perpetual at invoicing`): ghi doanh thu `Nợ TK 131 / Có TK 511, 3331` và **tự động ghi giá vốn `Nợ TK 632 / Có TK 155`**.
  - Thu tiền khách: `Nợ TK 111/112` / `Có TK 131`.
  - *(Nếu khách trả hàng lỗi: tạo phiếu `Return` nhập lại kho + `Credit Note` đảo giảm doanh thu và TK 131).*
- **(d) Ứng dụng AI:**
  - *AI dự báo nhu cầu NVL theo đơn hàng & biến động giá thị trường* (tối ưu thời điểm gom mua) **hoặc** *Bảo trì dự đoán (`Predictive Maintenance`)* theo dõi nhật ký hoạt động các `Work Center` để bảo trì máy trước khi hỏng làm trễ chuyền.

---

### ĐỀ DỰ ĐOÁN 4 (Xác suất ⭐⭐⭐⭐ — Dạng Tính Toán MPS / Aggregate Planning Trích Từ `ERP_de1.pdf`)

#### Bài 4.1 — Bảng 1: Kế hoạch sản xuất kem (MPS)
**Đề bài (`ERP_de1.pdf` Mục A.1):**

| Chỉ tiêu | T1 | T2 | T3 |
| :--- | :---: | :---: | :---: |
| Dự báo (Forecast) | 15 | 10 | 13 |
| Đơn hàng đã có (Customer Orders) | 5 | 0 | 1 |
| Tồn kho (đầu T1 = 10) | **10** | ? | ? |
| Kế hoạch sản xuất (MPS) | ? | ? | ? |

- **Quy tắc tính MPS chuẩn (chống thiếu hàng, không tồn âm):**
  - $\text{Nhu cầu thực mỗi tháng} = \max(\text{Dự báo}, \text{Đơn hàng đã có})$
  - Nếu $\text{Tồn kho đầu kỳ} \ge \text{Nhu cầu thực}$ → không cần SX thêm (hoặc SX = phần thiếu nếu cần đạt tồn tối thiểu).
  - $\text{Kế hoạch SX (MPS)} = \max(0,\ \text{Nhu cầu thực} - \text{Tồn kho đầu kỳ})$
  - $\text{Tồn kho cuối kỳ (chuyển sang đầu kỳ sau)} = \text{Tồn kho đầu kỳ} + \text{MPS} - \text{Nhu cầu thực}$.
- **Kết quả chi tiết:**
  - **T1:** Nhu cầu thực = $\max(15, 5) = 15$; Tồn đầu = $10$ → **MPS = $15 - 10 = 5$** → Tồn cuối T1 = $10 + 5 - 15 = 0$.
  - **T2:** Nhu cầu thực = $\max(10, 0) = 10$; Tồn đầu = $0$ → **MPS = $10$** → Tồn cuối T2 = $0$.
  - **T3:** Nhu cầu thực = $\max(13, 1) = 13$; Tồn đầu = $0$ → **MPS = $13$** → Tồn cuối T3 = $0$.
  - *(Ghi chú khi làm bài: luôn viết rõ giả định "không quy định tồn kho an toàn, chỉ sản xuất vừa đủ đáp ứng nhu cầu lớn hơn giữa Dự báo và Đơn hàng đã có" để giảng viên chấm trọn điểm tư duy!)*

#### Bài 4.2 — Bảng 2: Kế hoạch tổng hợp sản xuất điện thoại (Tồn kho an toàn = 20% Dự báo)
**Đề bài (`ERP_de1.pdf` Mục B.2):**

- **Công thức chuẩn:**
  - $\text{Tồn kho an toàn (SS)} = 20\% \times \text{Dự báo}$
  - $\text{Lượng cần SX} = \max(0,\ \text{Dự báo} + \text{SS} - \text{Tồn kho đầu kỳ})$
  - $\text{Tồn kho cuối kỳ} = \text{Tồn kho đầu kỳ} + \text{Lượng cần SX} - \text{Dự báo}$ (= SS của tháng đó).

| Chỉ tiêu | T1 | T2 | T3 | T4 |
| :--- | :---: | :---: | :---: | :---: |
| Tồn kho đầu kỳ | **5.000** | 4.000 | 3.600 | 5.000 |
| Dự báo | **20.000** | **18.000** | **25.000** | **20.000** |
| Tồn kho an toàn (20% dự báo) | **4.000** | **3.600** | **5.000** | **4.000** |
| Lượng cần sản xuất | **19.000** | **17.600** | **26.400** | **19.000** |
| Tồn kho cuối kỳ | **4.000** | **3.600** | **5.000** | **4.000** |

*Kiểm tra lại từng tháng:*
- **T1:** $20.000 + 4.000 - 5.000 = 19.000$; cuối T1 = $5.000 + 19.000 - 20.000 = 4.000$. ✓
- **T2:** $18.000 + 3.600 - 4.000 = 17.600$; cuối T2 = $4.000 + 17.600 - 18.000 = 3.600$. ✓
- **T3:** $25.000 + 5.000 - 3.600 = 26.400$; cuối T3 = $3.600 + 26.400 - 25.000 = 5.000$. ✓
- **T4:** $20.000 + 4.000 - 5.000 = 19.000$; cuối T4 = $5.000 + 19.000 - 20.000 = 4.000$. ✓

#### Bài 4.3 — Chứng từ đối lập giữa Mua hàng (P2P) và Bán hàng (O2C) (`ERP_de1.pdf` Mục B.1 & C.1)
| Bước | Mua hàng (Procure-to-Pay) | Bán hàng (Order-to-Cash) |
| :--- | :--- | :--- |
| 1. Nhu cầu / Hỏi hàng | Purchase Requisition (PR) | Customer Inquiry |
| 2. Báo giá | RFQ / Vendor Quotation | Sales Quotation |
| 3. Đơn hàng chính thức | **Purchase Order (PO)** | **Sales Order (SO)** |
| 4. Giao nhận kho | **Goods Receipt (GR)** *(+Kho)* | **Goods Issue (GI) / Delivery** *(-Kho)* |
| 5. Hóa đơn | Vendor Invoice (AP – TK 331) | Customer Invoice / Billing (AR – TK 131) |
| 6. Thanh toán | Outgoing Payment *(Chi tiền)* | Incoming Payment *(Thu tiền)* |

---

### ĐỀ DỰ ĐOÁN 5 (Xác suất ⭐⭐⭐ — Vẽ BPMN Thể Hiện Đủ 3 Cổng `XOR`, `OR`, `AND` theo `Bài tập BPMN 1`)

**Bảng phân biệt 3 cổng bắt buộc thuộc:**
- **Exclusive Gateway (`XOR` – dấu `X`):** Chọn **chỉ 1** nhánh thỏa điều kiện (VD: *Thanh toán đạt? Đủ tiền / Thiếu tiền*).
- **Inclusive Gateway (`OR` – vòng tròn `O`):** Chọn **1, nhiều hoặc tất cả** các nhánh thỏa điều kiện (VD: *Dịch vụ khách chọn: Gói quà / Bảo hành mở rộng / In hóa đơn VAT*).
- **Parallel Gateway (`AND` – dấu `+`):** Thực hiện **song song tất cả** các nhánh cùng lúc và phải **đợi đủ các nhánh hoàn tất** tại cổng gộp mới đi tiếp (VD: *Vừa đóng gói xuất kho, vừa xuất hóa đơn*).

```mermaid
flowchart LR
    S(("Nhận đơn hàng\nonline")) --> T1["Kiểm tra đơn &\nTồn kho"]
    T1 --> GX{"Còn đủ hàng?\n(XOR - X)"}
    GX -- "Không" --> T_Cancel["Thông báo hết hàng &\nHủy đơn"] --> E_Fail((("Kết thúc\nhủy")))
    GX -- "Đủ hàng" --> GA1{{"Tách song song\n(AND - +)"}}
    GA1 --> T_Pack["Đóng gói &\nXuất kho"]
    GA1 --> GO1{{"Tùy chọn khách\n(OR - O)"}}
    GO1 -- "Chọn gửi SMS" --> T_SMS["Gửi SMS\nxác nhận"]
    GO1 -- "Chọn gửi Email" --> T_Mail["Gửi Email\nhóa đơn"]
    T_SMS --> GO2{{"Gộp (OR - O)"}}
    T_Mail --> GO2
    T_Pack --> GA2{{"Gộp (AND - +)"}}
    GO2 --> GA2
    GA2 --> T_Done["Hoàn tất giao hàng"] --> E_Ok((("Kết thúc\nthành công")))
```

---

### ĐỀ DỰ ĐOÁN 6 (Xác suất ⭐⭐⭐ — Công Nghệ Mới & Tích Hợp Hệ Thống Hiện Đại: Barcode/RFID, API/Webhook & AI)

- **Barcode vs. RFID (`ERP_08` & Bài tập 17/11):**
  - *Barcode:* Rẻ, dễ in, quét quang học **từng mã & cần nhìn thẳng** → hợp bán lẻ POS / kho nhỏ.
  - *RFID:* Đọc **hàng loạt từ xa qua sóng vô tuyến**, không cần nhìn thẳng, đọc/ghi cập nhật được → hợp kho lớn tự động hóa, kiểm soát chuỗi cung ứng real-time.
- **Mô hình tích hợp hiện đại trên ERP (từ bài tập Odoo 20 API & Đồ án B8–B9):**
  - `ERP (Odoo 20)` ↔ **`Automation Rules` + `Send Webhook Notification`** ↔ **`n8n`** ↔ `Telegram / Google Sheets / Sàn TMĐT / Dịch vụ AI dự báo`.
  - Gọi ngược dữ liệu vào ERP qua **`JSON-2 API`** (`POST /json/2/<model>/<method>`, xác thực bằng `Authorization: bearer <API key>`) để tự động tạo đơn mua/đơn bán/ghi log note, khép kín luồng tự động hóa.

---

## PHẦN 3: KHUNG 5 BƯỚC "ĂN TRỌN ĐIỂM" CHO MỌI CÂU TỰ LUẬN AI (Áp Dụng Cho Mọi Ngành)

Dù đề bài hỏi AI cho **thời trang (RetailMart)**, **F&B**, **sản xuất**, **dược phẩm** hay **logistics**, chỉ cần lắp đúng 5 dòng sau là có ngay bài viết mạch lạc, chuẩn điểm tối đa trong 10 phút:

1. **Nỗi đau gốc rễ (Pain Point):** Doanh nghiệp đang bị gì (*Silo*, tồn kho ảo, dự báo cảm tính, mất khách, giao trễ)?
2. **Dữ liệu đầu vào từ ERP (*Single Source of Truth*):** Chỉ đích danh chứng từ/phân hệ nào cung cấp dữ liệu (`Sales Order`, `PO/GR`, `Inventory`, `Work Center`, `AP/AR Invoice`, `CRM`).
3. **Kỹ thuật AI/ML áp dụng:** Gọi đúng tên (`Supervised ML / Time-series` để dự báo số lượng; `Unsupervised / Anomaly Detection` để bắt gian lận/bất thường; `NLP Chatbot` để giảm learning curve & CSKH; `Reinforcement Learning` để định giá động).
4. **Hành động & KPI đo lường:** AI xuất ra gợi ý gì và giảm/tăng được chỉ số nào *(VD: giảm tồn kho dư 20–30%, giảm tỷ lệ đứt hàng, tăng tốc lập báo cáo, tăng lead/chuyển đổi)*.
5. **Điều kiện tiên quyết & Rủi ro:** Luôn chốt 1 câu về **Làm sạch dữ liệu (`Data Cleaning` / chống `GIGO`)**, **bảo mật phân quyền**, **chi phí/ROI** và **quản trị thay đổi (`Change Management`)**.
