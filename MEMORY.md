# MEMORY — Tiến Độ Ôn Tập Môn ERP (IS336 – UIT)

## Thông Tin Kỳ Thi
- **Môn học:** Hoạch định nguồn lực doanh nghiệp (ERP – IS336, UIT).
- **Hình thức thi:** 75 phút, **không được sử dụng tài liệu**.
- **Cấu trúc điểm:**
  - **Trắc nghiệm (7 điểm – 70%):** ~35 câu (0.2đ/câu).
  - **Tự luận & Case Study (3 điểm – 30%):** Xoay quanh 20 câu tự luận trọng tâm + vẽ BPMN + Case Study đề xuất module ERP + ứng dụng AI/Big Data.
- **Mục tiêu:** 10/10 tuyệt đối (lộ trình 6 ngày nước rút, có thể nén 4 ngày).

## Nhật Ký Hệ Thống Ôn Tập
- **2026-12-22:**
  - Đã khảo sát toàn bộ kho Google Drive `TÀI LIỆU ERP` và tiếp nhận Đề cương ôn tập chính thức 6 trang của giảng viên.
  - Khởi tạo cấu trúc workspace `d:\ERP\Ôn tập\`:
    - `00_LO_TRINH_6_NGAY.md` — Lịch ôn chi tiết 6 ngày + checklist.
    - `01_TONG_HOP_5_MANG_DE_CUONG/` — 5 tài liệu tóm tắt chuẩn đề đóng.
    - `02_CHUYEN_SAU_TU_LUAN_VA_DINH_KHOAN/` — Giải 20 câu tự luận thầy giao, Cẩm nang định khoản & COGS, Luyện Case Study & BPMN, CheatSheet trước giờ thi.
    - `03_WEB_QUIZ_ON_TAP/` — Ứng dụng Web Quiz offline chuẩn 35 câu / 75 phút + Mistake Bank.

- **2026-12-30:**
  - Đăng nhập Moodle `IS336.R12` (GV: **Văn Đức Sơn Hà**), quét toàn bộ 8 mục khóa học, 17 bài tập/quiz và tải **186 file** (loại 5 bản trùng exact) từ Moodle + Google Drive `TÀI LIỆU ERP` về `d:\ERP\Ôn tập\raw\` (`00_MOODLE_IS336_R12`, `01_SLIDES_BAI_GIANG`, `02_DE_THI_VA_QUIZ_THAM_KHAO`, `03_AI_VA_THAM_KHAO`, `04_THUC_HANH_ODOO_SAP_GBI`, `05_EBOOKS`).
  - Lập file tổng hợp khóa học [MOODLE_COURSE_SUMMARY.md](raw/00_MOODLE_IS336_R12/MOODLE_COURSE_SUMMARY.md) (ghi nguyên văn đề **BPMN 1 – 3 cổng XOR/OR/AND**, **BPMN 2 – Case Study RetailMart**, Barcode 17/11, Odoo 20 JSON-2 API 08/12, Đồ án Odoo 20).
  - Cập nhật [05_Trien_khai_BPMN_va_CaseStudy_AI.md](01_TONG_HOP_5_MANG_DE_CUONG/05_Trien_khai_BPMN_va_CaseStudy_AI.md), [01_Giai_Chi_Tiet_20_Cau_Tu_Luan_Thay.md](02_CHUYEN_SAU_TU_LUAN_VA_DINH_KHOAN/01_Giai_Chi_Tiet_20_Cau_Tu_Luan_Thay.md), [04_CheatSheet_Truoc_Gio_Thi.md](02_CHUYEN_SAU_TU_LUAN_VA_DINH_KHOAN/04_CheatSheet_Truoc_Gio_Thi.md) và [00_LO_TRINH_6_NGAY.md](00_LO_TRINH_6_NGAY.md) (bổ sung cổng Inclusive OR, nội dung `Artificial_Intelligence_in_ERP.pdf`, Barcode vs RFID, Odoo 20 `Perpetual at invoicing` / `JSON-2 API`).
  - Soạn mới [05_Du_Doan_De_Tu_Luan_Cuoi_Ky_Va_Giai_Chi_Tiet_AI.md](02_CHUYEN_SAU_TU_LUAN_VA_DINH_KHOAN/05_Du_Doan_De_Tu_Luan_Cuoi_Ky_Va_Giai_Chi_Tiet_AI.md) — phân tích 4 bằng chứng câu cuối liên quan đến AI + 6 đề dự đoán chi tiết (`RetailMart`, `AI/ML + SAP Analytics Cloud`, `Sản xuất SME Odoo 20`, `MPS Kem & Điện thoại`, `BPMN 3 cổng`, `Barcode/RFID & API`) + khung 5 bước viết câu AI.
  - Nâng cấp ngân hàng câu hỏi (`raw/expand_questions.py`) từ 285 → **361 câu sạch, kiểm định bất biến** (xóa 2 câu vỡ hình cũ, thêm **36 câu Đề thi thật UIT 2020–2022**, **10 câu Quiz SV đã kiểm chứng**, và **35 câu Trọng tâm mới DC-31..DC-65** về AI/BPMN 3 cổng/Odoo 20/định khoản). Mảng 5 tăng từ 13 → **38 câu**.
  - Nâng cấp Web Quiz (`03_WEB_QUIZ_ON_TAP/`): bổ sung chế độ **Đề thi thật UIT (36)**, **Trọng tâm Đề cương, AI & Odoo (65)**, giải thích đáp án trực tiếp, và **Tab Flashcard 20 câu Tự luận + 6 Đề dự đoán AI** (`data/essays.js`, tìm kiếm, ẩn/hiện đáp án, đánh dấu Đã thuộc lưu `localStorage`).
  - Xuất trọn bộ **5 file PDF chuẩn khổ A4 chuyên để in ấn** tại `04_TAI_LIEU_IN_AN_PDF/` (tổng **53 trang**, bằng script [build_print_pdfs.py](raw/build_print_pdfs.py) + Chrome headless, 11 sơ đồ vector SVG chuẩn BPMN, công thức toán sạch, đã Visual QA trực tiếp từng file).
  - Đã đẩy lên GitHub Public (`LuanLL6/erp-is336-ontap`, 30 file / 3.81 MB, đã quét `gitleaks` 0 secret & ẩn link nội bộ lớp học) và bật **GitHub Pages**:
    - Repo: `https://github.com/LuanLL6/erp-is336-ontap`
    - Web Quiz Online: `https://luanll6.github.io/erp-is336-ontap/`
  - Thiết kế & xuất bản in gộp **1 cuốn duy nhất** [IS336_Cuon_OnThi_InAn_1Tap.pdf](04_TAI_LIEU_IN_AN_PDF/IS336_Cuon_OnThi_InAn_1Tap.pdf) (**60 trang = 30 tờ A4 in 2 mặt**, **4.22 MB**) theo đúng phong cách `PH002_Cuon_OnThi_InAn_1Tap.pdf` (script [build_one_volume_pdf.py](raw/build_one_volume_pdf.py)): Trang bìa sidebar navy, Mục lục 2-pass khớp 21/21 số trang, Cheat Sheet 2 mặt (tr. 21–22), 20 câu tự luận dạng card, 4 sơ đồ BPMN SVG, Đề thật + 65 câu Trọng tâm + 6 Đề dự đoán AI kèm khung chấm bi ghi bài & bảng đáp án navy. Đã Visual QA toàn bộ các trang trọng điểm và đẩy lên GitHub.

## Bảng Theo Dõi Điểm Thi Thử (Tự cập nhật khi ôn)
| Lần | Ngày | Chế độ | Điểm Trắc nghiệm (/7.0) | Tự luận (/3.0) | Lỗ hổng cần vá |
| :--- | :--- | :--- | :---: | :---: | :--- |
| 1 | | Đề mẫu 1 (`ERP_de1`) | | | |
| 2 | | Đề mẫu 2 (`2021-2022_IS336_132`) | | | |
| 3 | | Web Quiz Random 35 câu #1 | | | |
| 4 | | Web Quiz Random 35 câu #2 | | | |
