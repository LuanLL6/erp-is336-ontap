# -*- coding: utf-8 -*-
"""
Expand ERP (IS336 - UIT) quiz bank from existing clean base (285 items)
with:
1. Past UIT exams (ERP_de1.pdf + 2021-2022_IS336_132.pdf) — tagged isPastExam=True
2. Verified questions from student-authored quizzes (Nho_m_3, Nho_m_8, Nho_m_13, SD, Quiz SX)
3. 35 new curated syllabus questions (DC-31..DC-65): AI in ERP, BPMN 3 gateways, Odoo 20, Barcode/RFID, Accounting
"""

import json
import re
import unicodedata
from collections import Counter

BASE_JSON = r"d:\ERP\Ôn tập\03_WEB_QUIZ_ON_TAP\data\questions.json"
OUT_JSON = r"d:\ERP\Ôn tập\03_WEB_QUIZ_ON_TAP\data\questions.json"
OUT_JS = r"d:\ERP\Ôn tập\03_WEB_QUIZ_ON_TAP\data\questions.js"

TOPIC_NAMES = {
    1: "Mảng 1: Nền tảng & Kiến trúc ERP",
    2: "Mảng 2: Dữ liệu trong ERP",
    3: "Mảng 3: Quy trình Nghiệp vụ Tích hợp",
    4: "Mảng 4: Tài chính, Kế toán & Kho Odoo",
    5: "Mảng 5: Triển khai ERP, BPMN & AI",
}


def norm_stem(s: str) -> str:
    s = s.lower().strip()
    s = unicodedata.normalize("NFKC", s)
    s = re.sub(r"^(câu\s*\d+\s*[:\.\-]\s*)", "", s)
    s = re.sub(r"[^a-z0-9àáạảãâầấậẩẫăằắặẳẵèéẹẻẽêềếệểễìíịỉĩòóọỏõôồốộổỗơờớợởỡùúụủũưừứựửữỳýỵỷỹđ]+", " ", s)
    return re.sub(r"\s+", " ", s).strip()


# ---------------------------------------------------------------------------
# 1. PAST EXAM QUESTIONS (UIT: ERP_de1.pdf [2020-2021] + IS336_132 [2021-2022])
# ---------------------------------------------------------------------------
PAST_EXAM_QUESTIONS = [
    # --- ERP_de1.pdf (HK1 2020-2021, bỏ Q15 vì phụ thuộc Hình 1) ---
    {
        "id": "EXAM-2021-01",
        "source": "Đề thi thật UIT",
        "examRef": "Đề 01 (2020-2021) – Câu 1",
        "isPastExam": True,
        "topic": 3,
        "question": "Đối tượng nào sau đây không thuộc Đơn hàng bán (Sale Order)?",
        "options": ["Khách hàng", "Nhà cung cấp", "Mặt hàng", "Đơn giá"],
        "answer": 1,
        "explanation": "Đơn hàng bán (Sales Order) làm việc với Khách hàng, không phải Nhà cung cấp (Vendor thuộc Purchase Order).",
    },
    {
        "id": "EXAM-2021-02",
        "source": "Đề thi thật UIT",
        "examRef": "Đề 01 (2020-2021) – Câu 2",
        "isPastExam": True,
        "topic": 2,
        "question": "Trong quy trình bán hàng, dữ liệu nào được liệt kê sau đây là dữ liệu nền (master data)?",
        "options": ["Phiếu xuất kho", "Hóa đơn", "Danh mục khách hàng", "Báo giá"],
        "answer": 2,
        "explanation": "Danh mục khách hàng (Customer Master) là dữ liệu gốc ít thay đổi, dùng chung nhiều giao dịch. Phiếu xuất, hóa đơn, báo giá là Transaction Data.",
    },
    {
        "id": "EXAM-2021-03",
        "source": "Đề thi thật UIT",
        "examRef": "Đề 01 (2020-2021) – Câu 3",
        "isPastExam": True,
        "topic": 3,
        "question": "Customer lead time thể hiện khoảng thời gian nào sau đây?",
        "options": [
            "Thời gian trung chuyển",
            "Thời gian gom hàng và đóng gói",
            "Thời gian chất hàng",
            "Thời gian giao hàng hứa với khách khi nhận đơn hàng",
        ],
        "answer": 3,
        "explanation": "Customer lead time là tổng thời gian cam kết giao hàng cho khách kể từ khi xác nhận đơn hàng.",
    },
    {
        "id": "EXAM-2021-04",
        "source": "Đề thi thật UIT",
        "examRef": "Đề 01 (2020-2021) – Câu 4",
        "isPastExam": True,
        "topic": 2,
        "question": "Trong quy trình sản xuất, dữ liệu nào được liệt kê sau đây là dữ liệu giao dịch (transaction data)?",
        "options": [
            "Bill of Material (BOM)",
            "Product information",
            "Work Center",
            "Production Order (Manufacturing Order)",
        ],
        "answer": 3,
        "explanation": "Production Order / Manufacturing Order phát sinh theo từng đợt sản xuất cụ thể nên là Transaction Data; BOM, Product, Work Center là Master Data.",
    },
    {
        "id": "EXAM-2021-05",
        "source": "Đề thi thật UIT",
        "examRef": "Đề 01 (2020-2021) – Câu 5",
        "isPastExam": True,
        "topic": 3,
        "question": "Chứng từ nào sau đây không thuộc quy trình sản xuất?",
        "options": [
            "Phiếu xuất kho nguyên vật liệu",
            "Lệnh sản xuất",
            "Đơn bán hàng",
            "Phiếu nhập kho thành phẩm",
        ],
        "answer": 2,
        "explanation": "Đơn bán hàng (Sales Order) thuộc quy trình Bán hàng (Order-to-Cash), không phải chứng từ thực thi sản xuất.",
    },
    {
        "id": "EXAM-2021-06",
        "source": "Đề thi thật UIT",
        "examRef": "Đề 01 (2020-2021) – Câu 6",
        "isPastExam": True,
        "topic": 4,
        "question": "Tài khoản phải trả (TK 331) dùng để ghi nhận công nợ của đối tượng nào sau đây?",
        "options": ["Nhà cung cấp", "Khách hàng", "Nhân viên", "Đối tượng khác"],
        "answer": 0,
        "explanation": "TK 331 (Phải trả cho người bán – AP) theo dõi công nợ với Nhà cung cấp; TK 131 (AR) theo dõi công nợ Khách hàng.",
    },
    {
        "id": "EXAM-2021-07",
        "source": "Đề thi thật UIT",
        "examRef": "Đề 01 (2020-2021) – Câu 7",
        "isPastExam": True,
        "topic": 4,
        "question": "Trong quy trình mua hàng, chứng từ nào sau đây không tương tác với phân hệ kế toán?",
        "options": [
            "Phiếu nhập kho",
            "Hóa đơn",
            "Đơn mua hàng",
            "Phiếu thanh toán (Phiếu chi/Báo Nợ)",
        ],
        "answer": 2,
        "explanation": "Đơn mua hàng (Purchase Order) chỉ là cam kết đặt hàng, chưa phát sinh dịch chuyển kho hay nghĩa vụ tài chính nên không sinh bút toán FI.",
    },
    {
        "id": "EXAM-2021-08",
        "source": "Đề thi thật UIT",
        "examRef": "Đề 01 (2020-2021) – Câu 8",
        "isPastExam": True,
        "topic": 5,
        "question": "Chi phí nào sau đây là chi phí khi triển khai ERP?",
        "options": ["Phần cứng", "Tư vấn", "Đào tạo", "Tất cả những điều trên"],
        "answer": 3,
        "explanation": "Tổng chi phí sở hữu (TCO) dự án ERP gồm hạ tầng/phần cứng, bản quyền, tư vấn triển khai, tùy biến, làm sạch dữ liệu và đào tạo.",
    },
    {
        "id": "EXAM-2021-09",
        "source": "Đề thi thật UIT",
        "examRef": "Đề 01 (2020-2021) – Câu 9",
        "isPastExam": True,
        "topic": 1,
        "question": "Điều nào sau đây là đúng về đối tượng sử dụng hệ thống ERP?",
        "options": [
            "Hệ thống ERP chỉ được sử dụng cho các tổ chức lớn",
            "Hệ thống ERP chỉ được sử dụng trong các tổ chức nhỏ",
            "Hệ thống ERP được sử dụng trong cả các tổ chức lớn và nhỏ",
            "Hệ thống ERP chỉ được sử dụng trong lập kế hoạch dài hạn",
        ],
        "answer": 2,
        "explanation": "ERP hiện đại (SAP S/4HANA, SAP B1, Odoo, Oracle...) phục vụ cả doanh nghiệp lớn lẫn SME.",
    },
    {
        "id": "EXAM-2021-10",
        "source": "Đề thi thật UIT",
        "examRef": "Đề 01 (2020-2021) – Câu 10",
        "isPastExam": True,
        "topic": 1,
        "question": "Theo đề thi ERP UIT, vai trò tổng hợp của hệ thống ERP giúp doanh nghiệp:",
        "options": [
            "Giải quyết xung đột giữa các bộ phận",
            "Đáp ứng các nhu cầu khác nhau của khách hàng",
            "Tự động hóa quy trình và chức năng kinh doanh, xử lý thông tin",
            "Tích hợp hệ thống thông tin",
        ],
        "answer": 3,
        "explanation": "Ở câu này khi không có đáp án 'Tất cả', mục tiêu cốt lõi nhất của ERP là tích hợp hệ thống thông tin toàn doanh nghiệp trên 1 nền tảng chung (xóa bỏ Silos).",
    },
    {
        "id": "EXAM-2021-11",
        "source": "Đề thi thật UIT",
        "examRef": "Đề 01 (2020-2021) – Câu 11",
        "isPastExam": True,
        "topic": 1,
        "question": "Điều nào sau đây là 'cốt lõi' của hệ thống ERP?",
        "options": ["Cơ sở dữ liệu", "Thông tin", "Con người, nhân viên sử dụng", "Khách hàng"],
        "answer": 0,
        "explanation": "Một Cơ sở dữ liệu tập trung dùng chung (Centralized Database – Single Source of Truth) là trái tim/cốt lõi của hệ thống ERP.",
    },
    {
        "id": "EXAM-2021-12",
        "source": "Đề thi thật UIT",
        "examRef": "Đề 01 (2020-2021) – Câu 12",
        "isPastExam": True,
        "topic": 1,
        "question": "Sự khác biệt cơ bản trong một tổ chức trước và sau khi triển khai ERP là gì?",
        "options": [
            "Các phòng ban có thể không cùng chung một vị trí địa lý",
            "Cơ sở dữ liệu giữa các phòng ban có thể chia sẻ cho nhau",
            "Cơ sở dữ liệu tập trung cho tất cả các phòng ban",
            "Tất cả những điều trên",
        ],
        "answer": 3,
        "explanation": "Sau ERP, dù phân tán địa lý, mọi phòng ban vẫn dùng chung 1 CSDL tập trung và chia sẻ dữ liệu tức thời.",
    },
    {
        "id": "EXAM-2021-13",
        "source": "Đề thi thật UIT",
        "examRef": "Đề 01 (2020-2021) – Câu 13",
        "isPastExam": True,
        "topic": 2,
        "question": "Mô tả nào là ĐÚNG về khái niệm của Master data?",
        "options": [
            "Master data mô tả dữ liệu về cấu trúc phân cấp trong tổ chức",
            "Master data mô tả dữ liệu hoạch định chiến lược chung của tổ chức",
            "Master data mô tả đối tượng/thực thể chính có liên kết với tổ chức và xuất hiện tại nhiều bước xử lý/nghiệp vụ",
            "Master data mô tả dữ liệu phát sinh từ phân hệ bán hàng và mua hàng",
        ],
        "answer": 2,
        "explanation": "Master Data mô tả thực thể lõi (Material, Customer, Vendor, BOM...) ít đổi và dùng lại xuyên suốt nhiều quy trình.",
    },
    {
        "id": "EXAM-2021-14",
        "source": "Đề thi thật UIT",
        "examRef": "Đề 01 (2020-2021) – Câu 14",
        "isPastExam": True,
        "topic": 3,
        "question": "Câu nói sau mô tả quy trình nghiệp vụ nào: 'Sử dụng dữ liệu lịch sử và dự báo bán hàng để lên kế hoạch mua sắm nguyên vật liệu và sản xuất sản phẩm'?",
        "options": ["Material Planning", "Procurement Process", "Production Process", "Fulfillment Process"],
        "answer": 0,
        "explanation": "Material Planning (MRP/Hoạch định vật tư) dùng dự báo và lịch sử để lập kế hoạch mua NVL và sản xuất.",
    },
    {
        "id": "EXAM-2021-16",
        "source": "Đề thi thật UIT",
        "examRef": "Đề 01 (2020-2021) – Câu 16",
        "isPastExam": True,
        "topic": 3,
        "question": "Bước đầu tiên của quy trình sản xuất là gì?",
        "options": [
            "Authorize Production",
            "Request Production",
            "Create Product",
            "Receive Finished Goods",
        ],
        "answer": 1,
        "explanation": "Quy trình sản xuất bắt đầu bằng yêu cầu sản xuất (Request Production / Planned Order), sau đó mới duyệt lệnh (Authorize), cấp NVL và nhập kho thành phẩm.",
    },
    {
        "id": "EXAM-2021-17",
        "source": "Đề thi thật UIT",
        "examRef": "Đề 01 (2020-2021) – Câu 17",
        "isPastExam": True,
        "topic": 4,
        "question": "Hoạt động nghiệp vụ (Business Process) nào mà mọi loại hình doanh nghiệp đều có?",
        "options": [
            "Hoạt động hỗ trợ khách hàng (Customer Services)",
            "Hoạt động bán hàng (Sales/Fulfillment)",
            "Hoạt động tài chính/kế toán (Financing/Accounting)",
            "Hoạt động sản xuất (Production)",
        ],
        "answer": 2,
        "explanation": "Mọi doanh nghiệp dù thương mại, dịch vụ hay sản xuất đều bắt buộc có quy trình Tài chính / Kế toán.",
    },
    {
        "id": "EXAM-2021-18",
        "source": "Đề thi thật UIT",
        "examRef": "Đề 01 (2020-2021) – Câu 18",
        "isPastExam": True,
        "topic": 4,
        "question": "Loại kế toán nào sau đây liên quan trực tiếp đến Customer (khách hàng)?",
        "options": [
            "General ledger accounting (Sổ cái)",
            "Accounts receivable accounting (Tài khoản phải thu)",
            "Accounts payable accounting (Tài khoản phải trả)",
            "Cả 3 câu trên đều đúng",
        ],
        "answer": 1,
        "explanation": "Accounts Receivable (AR – Phải thu khách hàng, TK 131) quản lý trực tiếp công nợ và thanh toán của khách hàng.",
    },
    {
        "id": "EXAM-2021-19",
        "source": "Đề thi thật UIT",
        "examRef": "Đề 01 (2020-2021) – Câu 19",
        "isPastExam": True,
        "topic": 4,
        "question": "Phát biểu nào sau đây KHÔNG đúng?",
        "options": [
            "Kế toán phải thu liên quan đến khách hàng",
            "Chi phí (Expenses) là những gì công ty nợ những người khác, bao gồm tiền nợ nhà cung cấp và khoản vay từ tổ chức tài chính",
            "Kế toán phải trả không liên quan đến quá trình bán hàng",
            "Trong kế toán phải thu, khi khách hàng thanh toán, tài khoản ngân hàng được ghi nợ và ghi có tài khoản khách hàng tương ứng",
        ],
        "answer": 1,
        "explanation": "'Những gì công ty nợ người khác' là định nghĩa của Nợ phải trả (Liabilities), KHÔNG phải Chi phí (Expenses).",
    },
    {
        "id": "EXAM-2021-20",
        "source": "Đề thi thật UIT",
        "examRef": "Đề 01 (2020-2021) – Câu 20",
        "isPastExam": True,
        "topic": 4,
        "question": "Trong quy trình bán hàng, khi invoice (hóa đơn bán) được tạo ra sẽ làm cho các tài khoản nào sau đây thay đổi?",
        "options": [
            "Tài khoản doanh thu tăng, Tài khoản công nợ khách hàng tăng",
            "Tài khoản doanh thu tăng, Tài khoản giá vốn hàng bán tăng",
            "Tài khoản doanh thu giảm, Tài khoản giá vốn hàng bán giảm",
            "Tài khoản doanh thu giảm, Tài khoản công nợ khách hàng giảm",
        ],
        "answer": 0,
        "explanation": "Khi phát hành hóa đơn bán hàng (Billing/Invoice): Nợ TK 131 (công nợ KH tăng) / Có TK 511 (doanh thu tăng), Có TK 3331. (Giá vốn COGS phát sinh ở bước Goods Issue trên SAP hoặc cùng lúc ở Odoo Perpetual at invoicing.)",
    },
    # --- 2021-2022_IS336_132.pdf (các câu không trùng với đề trên và đã lọc trùng nội bộ) ---
    {
        "id": "EXAM-2022-01",
        "source": "Đề thi thật UIT",
        "examRef": "IS336 Mã 132 (2021-2022) – Câu 1",
        "isPastExam": True,
        "topic": 3,
        "question": "Hệ thống nào bên dưới hỗ trợ hoạch định các yêu cầu sản xuất và tối ưu hóa hoạt động vận chuyển nguyên vật liệu và dịch vụ hậu cần (logistics)?",
        "options": [
            "Customer Relationship Management",
            "Supplier Relationship Management",
            "Supply Chain Management",
            "Product Lifecycle Management",
        ],
        "answer": 2,
        "explanation": "SCM (Supply Chain Management) kết nối hoạch định cung ứng, sản xuất, vận chuyển và logistics xuyên suốt chuỗi cung ứng.",
    },
    {
        "id": "EXAM-2022-04",
        "source": "Đề thi thật UIT",
        "examRef": "IS336 Mã 132 (2021-2022) – Câu 4",
        "isPastExam": True,
        "topic": 2,
        "question": "Mô tả nào là ĐÚNG về khái niệm của transaction data?",
        "options": [
            "Dữ liệu được phát sinh sau khi người dùng hoàn tất 1 xử lý hay thao tác",
            "Dữ liệu được phát sinh sau khi người dùng tạo thành công cấu trúc tổ chức",
            "Dữ liệu được phát sinh sau khi người dùng tạo thành công dữ liệu về material",
            "Dữ liệu được phát sinh sau khi người dùng tạo thành công dữ liệu về vendor và customer",
        ],
        "answer": 0,
        "explanation": "Transaction Data là dữ liệu động sinh ra khi người dùng thực hiện một giao dịch/nghiệp vụ (PO, SO, GR, GI, Invoice...).",
    },
    {
        "id": "EXAM-2022-05",
        "source": "Đề thi thật UIT",
        "examRef": "IS336 Mã 132 (2021-2022) – Câu 5",
        "isPastExam": True,
        "topic": 3,
        "question": "Khái niệm 'MRP run' nghĩa là:",
        "options": [
            "Tính toán thời gian lead time cho sản xuất",
            "Tạo các đề xuất mua/sản xuất (Manufacturing Order hoặc Purchase Order/PR) với số lượng cần thiết",
            "Là một phương thức chỉ được gọi bằng tay",
            "Chỉ tính toán số lượng thành phẩm tồn kho an toàn",
        ],
        "answer": 1,
        "explanation": "MRP run bùng nổ BOM so với tồn kho hiện tại để tạo Planned Order / Manufacturing Order hoặc Purchase Requisition/Order cần thiết.",
    },
    {
        "id": "EXAM-2022-06",
        "source": "Đề thi thật UIT",
        "examRef": "IS336 Mã 132 (2021-2022) – Câu 6",
        "isPastExam": True,
        "topic": 3,
        "question": "Bước cuối cùng của quy trình mua hàng (Procure-to-Pay) là gì?",
        "options": ["Invoice", "Purchase Requisition", "Payment", "Purchase Order"],
        "answer": 2,
        "explanation": "Chuỗi P2P chuẩn: PR → RFQ/PO → GR (Nhập kho) → Invoice Verification → Payment (Thanh toán cho NCC).",
    },
    {
        "id": "EXAM-2022-07",
        "source": "Đề thi thật UIT",
        "examRef": "IS336 Mã 132 (2021-2022) – Câu 7",
        "isPastExam": True,
        "topic": 3,
        "question": "Sử dụng đối tượng nào sau đây để nhà quản lý kho ghi nhận việc nhập hàng?",
        "options": [
            "Supplier Invoice",
            "Delivery",
            "Purchase Order",
            "Incoming Shipment / Inbound Delivery",
        ],
        "answer": 3,
        "explanation": "Incoming Shipment / Inbound Delivery (hay Goods Receipt) là chứng từ kho ghi nhận hàng nhập vào kho từ NCC.",
    },
    {
        "id": "EXAM-2022-11",
        "source": "Đề thi thật UIT",
        "examRef": "IS336 Mã 132 (2021-2022) – Câu 11",
        "isPastExam": True,
        "topic": 3,
        "question": "Khi khách hàng nhận hàng và muốn biết chuyến hàng này thuộc lệnh mua hàng (PO) nào của khách, công ty hỗ trợ bằng cách nào?",
        "options": [
            "Không có cách nào",
            "Không cần kiểm tra, cứ giao hàng",
            "Cùng với khách hàng rà soát lại tất cả các PO cũ",
            "Sử dụng reference code trong phiếu xuất kho (Delivery Order) để lưu mã PO của khách hàng",
        ],
        "answer": 3,
        "explanation": "Hệ thống ERP liên kết chứng từ qua mã tham chiếu (Reference / PO Number) từ SO sang Delivery Order giúp truy xuất tức thì.",
    },
    {
        "id": "EXAM-2022-13",
        "source": "Đề thi thật UIT",
        "examRef": "IS336 Mã 132 (2021-2022) – Câu 13",
        "isPastExam": True,
        "topic": 3,
        "question": "Quy trình nào liên quan trực tiếp đến việc tạo ra sản phẩm?",
        "options": [
            "Material Planning",
            "Procurement Process",
            "Production Process",
            "Lifecycle Data Management",
        ],
        "answer": 2,
        "explanation": "Production Process (Quy trình sản xuất) chuyển hóa nguyên vật liệu thành thành phẩm.",
    },
    {
        "id": "EXAM-2022-15",
        "source": "Đề thi thật UIT",
        "examRef": "IS336 Mã 132 (2021-2022) – Câu 15",
        "isPastExam": True,
        "topic": 3,
        "question": "Hoạch định chương trình sản xuất (Planning of Production Program) là:",
        "options": [
            "Ám chỉ chiến lược sản xuất như MTO & MTS",
            "Quyết định số lượng nguyên vật liệu cần sản xuất",
            "Quyết định số lượng nguyên vật liệu cần mua",
            "Các đáp án khác đều SAI",
        ],
        "answer": 0,
        "explanation": "Planning of Production Program xác định chiến lược đáp ứng sản xuất (MTS – Make-to-Stock, MTO – Make-to-Order, ATO, ETO).",
    },
    {
        "id": "EXAM-2022-16",
        "source": "Đề thi thật UIT",
        "examRef": "IS336 Mã 132 (2021-2022) – Câu 16",
        "isPastExam": True,
        "topic": 1,
        "question": "Hệ thống nào kết nối ERP với khách hàng, hỗ trợ quản lý marketing, bán hàng và dịch vụ chăm sóc khách hàng?",
        "options": [
            "Product Lifecycle Management",
            "Customer Relationship Management",
            "Supply Chain Management",
            "Supplier Relationship Management",
        ],
        "answer": 1,
        "explanation": "CRM (Customer Relationship Management) quản lý toàn bộ vòng đời tương tác khách hàng (marketing, sales, CSKH).",
    },
    {
        "id": "EXAM-2022-17",
        "source": "Đề thi thật UIT",
        "examRef": "IS336 Mã 132 (2021-2022) – Câu 17",
        "isPastExam": True,
        "topic": 3,
        "question": "Trong quy trình mua hàng ERP, một yêu cầu báo giá (RFQ) có thể liên quan đến:",
        "options": [
            "Duy nhất 1 lệnh mua hàng tương ứng",
            "Nhiều hơn một Quotation (từ nhiều NCC gửi về)",
            "Duy nhất một nhà cung cấp",
            "Duy nhất một Quotation tương ứng",
        ],
        "answer": 1,
        "explanation": "Một RFQ có thể gửi đến nhiều nhà cung cấp để nhận nhiều báo giá (Quotations) nhằm so sánh giá, thời gian giao và chất lượng.",
    },
    {
        "id": "EXAM-2022-19",
        "source": "Đề thi thật UIT",
        "examRef": "IS336 Mã 132 (2021-2022) – Câu 19",
        "isPastExam": True,
        "topic": 1,
        "question": "Mô tả nào là SAI về Enterprise Resource Planning (ERP)?",
        "options": [
            "ERP hỗ trợ cho các hoạt động nghiệp vụ bên trong của tổ chức",
            "ERP chỉ phù hợp cho các doanh nghiệp có quy mô nhỏ và vừa",
            "ERP tích hợp quy trình nghiệp vụ theo chức năng và xuyên chức năng",
            "ERP bao gồm Production, HR, Finance & Accounting, Sales & Distribution, Procurement",
        ],
        "answer": 1,
        "explanation": "ERP phù hợp với MỌI quy mô doanh nghiệp (cả tập đoàn lớn lẫn SME), không chỉ giới hạn ở doanh nghiệp nhỏ và vừa.",
    },
    {
        "id": "EXAM-2022-25",
        "source": "Đề thi thật UIT",
        "examRef": "IS336 Mã 132 (2021-2022) – Câu 25",
        "isPastExam": True,
        "topic": 2,
        "question": "Khái niệm 'Account' trong phân hệ CRM được hiểu là đối tượng nào?",
        "options": [
            "Doanh nghiệp khách hàng, đối tác hoặc kể cả đối thủ",
            "Tài khoản kế toán",
            "Tài khoản ngân hàng",
            "Tài khoản người dùng",
        ],
        "answer": 0,
        "explanation": "Trong CRM (khác với FI), 'Account' đại diện cho một tổ chức/doanh nghiệp có quan hệ kinh doanh (KH, đối tác, đối thủ).",
    },
    {
        "id": "EXAM-2022-26",
        "source": "Đề thi thật UIT",
        "examRef": "IS336 Mã 132 (2021-2022) – Câu 26",
        "isPastExam": True,
        "topic": 3,
        "question": "Khái niệm 'Lead' trong phân hệ CRM trên ERP ám chỉ điều gì?",
        "options": [
            "Đầu mối liên hệ bán hàng (khách hàng tiềm năng ban đầu)",
            "Người dẫn đầu doanh nghiệp khách hàng",
            "Cơ hội bán hàng đã xác nhận",
            "Thời gian giao hàng dự kiến",
        ],
        "answer": 0,
        "explanation": "Lead là đầu mối liên hệ bán hàng ban đầu; khi đủ tiềm năng, Lead sẽ được chuyển đổi thành Opportunity (Cơ hội).",
    },
    {
        "id": "EXAM-2022-28",
        "source": "Đề thi thật UIT",
        "examRef": "IS336 Mã 132 (2021-2022) – Câu 28",
        "isPastExam": True,
        "topic": 1,
        "question": "Quan điểm nào sau đây về mối liên hệ giữa phân hệ CRM và ERP là đúng?",
        "options": [
            "Cơ sở dữ liệu khách hàng của CRM nên tách riêng ra so với ERP",
            "CRM là nền tảng tốt nhất để phát triển ERP",
            "ERP có thể vận hành mà không cần có phân hệ CRM",
            "CRM không nên tách riêng biệt so với ERP",
        ],
        "answer": 3,
        "explanation": "CRM nên tích hợp chung CSDL với ERP để tránh tạo ra 'Ốc đảo thông tin' giữa thông tin khách hàng và đơn hàng/công nợ/tồn kho.",
    },
    {
        "id": "EXAM-2022-30",
        "source": "Đề thi thật UIT",
        "examRef": "IS336 Mã 132 (2021-2022) – Câu 30",
        "isPastExam": True,
        "topic": 2,
        "question": "Giá bán mặc định của sản phẩm trong hệ thống ERP thường được cấu hình tại đâu?",
        "options": [
            "Trường Sale Price trong Product Master Data",
            "Trong Purchase Order Header",
            "Trường Cost Price trong Product Master Data",
            "Trong Vendor Master Data",
        ],
        "answer": 0,
        "explanation": "Giá bán tiêu chuẩn nằm ở trường Sale Price trong Product Master Data (còn chính sách chiết khấu/giá theo nhóm KH có thể cấu hình thêm ở Price List).",
    },
    {
        "id": "EXAM-2022-32",
        "source": "Đề thi thật UIT",
        "examRef": "IS336 Mã 132 (2021-2022) – Câu 32",
        "isPastExam": True,
        "topic": 3,
        "question": "Quy trình order-to-cash có thể bắt đầu với bước nào?",
        "options": [
            "Nhập customer inquiry vào hệ thống",
            "Tạo quotation",
            "Tạo Sales Order",
            "Tất cả các câu đều đúng",
        ],
        "answer": 3,
        "explanation": "Tùy doanh nghiệp và khách hàng quen/mới, O2C có thể bắt đầu từ Inquiry, nhảy thẳng Quotation hoặc tạo luôn Sales Order.",
    },
    {
        "id": "EXAM-2022-35",
        "source": "Đề thi thật UIT",
        "examRef": "IS336 Mã 132 (2021-2022) – Câu 35",
        "isPastExam": True,
        "topic": 3,
        "question": "Nhóm chứng từ nào sau đây là các transaction data tạo ra từ quy trình mua hàng Procure-to-Pay?",
        "options": [
            "Purchase requisition, RFQ, Quotation, Purchase order, Goods receipt, Packing list, Invoice, Confirmation of payment",
            "Customer inquiry, Quotation, Sales order, Outbound delivery document, Packing list, Goods issue, Invoice, Confirmation of payment",
            "Không có nhóm nào đúng",
            "Purchase requisition, planned order, production order, goods receipt, goods issue",
        ],
        "answer": 0,
        "explanation": "Chuỗi P2P (Mua hàng) bắt đầu từ PR → RFQ → Quotation → PO → GR → Packing list → Invoice → Payment; còn chuỗi có Customer inquiry / Sales order / Outbound delivery là O2C (Bán hàng), chuỗi có Planned order / Production order là Production (Sản xuất).",
    },
]

# ---------------------------------------------------------------------------
# 2. VERIFIED QUESTIONS FROM STUDENT QUIZZES (IS336.O11 / O12.HTCL)
# ---------------------------------------------------------------------------
VERIFIED_SV_QUESTIONS = [
    {
        "id": "SV-01",
        "source": "Quiz tham khảo UIT",
        "topic": 3,
        "question": "Trong quy trình bán hàng, khi một hóa đơn (invoice) chưa được khách hàng thanh toán thì được gọi là gì?",
        "options": ["Cleared item", "Open item", "Billing document", "Credit note"],
        "answer": 1,
        "explanation": "Open item là khoản mục công nợ còn mở (chưa tất toán); khi khách thanh toán xong sẽ thành Cleared item.",
    },
    {
        "id": "SV-02",
        "source": "Quiz tham khảo UIT",
        "topic": 3,
        "question": "Trong quy trình bán hàng SAP, thông tin về giá bán, chiết khấu, thuế và phụ phí của từng dòng mặt hàng trên Sales Order nằm ở đâu?",
        "options": ["Header Data", "Schedule Lines", "Item Conditions", "Outbound Delivery"],
        "answer": 2,
        "explanation": "Item Conditions chứa các điều kiện định giá (giá cơ bản, chiết khấu, thuế, phí vận chuyển) cho từng dòng hàng.",
    },
    {
        "id": "SV-03",
        "source": "Quiz tham khảo UIT",
        "topic": 3,
        "question": "Trong công thức tính tồn kho khả dụng (ATP): Available = Stock − Commit + Ordered. Khi lập hóa đơn A/R Invoice (đã giao hàng xong trước đó), yếu tố nào thay đổi?",
        "options": ["Stock tăng", "Commit tăng", "Ordered tăng", "Không ảnh hưởng đến số lượng tồn kho"],
        "answer": 3,
        "explanation": "Lập A/R Invoice ghi nhận doanh thu và công nợ khách hàng; số lượng vật lý đã bị trừ ở bước Delivery / Goods Issue.",
    },
    {
        "id": "SV-04",
        "source": "Quiz tham khảo UIT",
        "topic": 2,
        "question": "Phát biểu nào sau đây là SAI về bảng báo giá (Sales Quotation)?",
        "options": [
            "Bảng báo giá chỉ được lập khi khách hàng đã đồng ý mua hàng",
            "Bảng báo giá thường được lập khi khách hàng yêu cầu",
            "Bảng báo giá có thời hạn hiệu lực nhất định",
            "Bảng báo giá có thể khác nhau theo từng khách hàng/chiết khấu",
        ],
        "answer": 0,
        "explanation": "Báo giá (Quotation) được gửi TRƯỚC để khách xem xét đồng ý mua; khi khách đồng ý mới chuyển thành Sales Order.",
    },
    {
        "id": "SV-05",
        "source": "Quiz tham khảo UIT",
        "topic": 3,
        "question": "Ưu điểm nổi bật nhất của phương thức sản xuất MTS (Make-to-Stock) là gì?",
        "options": [
            "Không tốn chi phí lưu kho",
            "Đáp ứng nhu cầu khách hàng nhanh chóng (giao ngay từ kho)",
            "Tùy chỉnh hoàn toàn theo từng yêu cầu riêng của khách",
            "Không cần dự báo nhu cầu thị trường",
        ],
        "answer": 1,
        "explanation": "MTS sản xuất sẵn theo dự báo để giao ngay cho khách (Customer Lead Time rất ngắn), nhưng chấp nhận chi phí lưu kho.",
    },
    {
        "id": "SV-06",
        "source": "Quiz tham khảo UIT",
        "topic": 3,
        "question": "Phương thức sản xuất ATO (Assemble-to-Order) được hiểu đúng nhất là:",
        "options": [
            "Sản xuất toàn bộ thành phẩm sẵn để lưu kho chờ bán",
            "Thiết kế lại sản phẩm từ đầu sau khi nhận đơn hàng",
            "Sản xuất sẵn các bán thành phẩm/cụm linh kiện, chỉ lắp ráp thành phẩm khi có đơn đặt hàng",
            "Chỉ mua nguyên vật liệu khi khách đã thanh toán đủ 100%",
        ],
        "answer": 2,
        "explanation": "ATO dự trữ mô-đun/bán thành phẩm chuẩn để cân bằng giữa tốc độ giao hàng nhanh và khả năng tùy biến cấu hình.",
    },
    {
        "id": "SV-07",
        "source": "Quiz tham khảo UIT",
        "topic": 3,
        "question": "Nhược điểm chính của phương thức sản xuất ETO (Engineer-to-Order) là gì?",
        "options": [
            "Không thể đáp ứng yêu cầu kỹ thuật riêng của khách",
            "Quy trình phức tạp, thời gian chờ lâu và đòi hỏi sự tham gia sâu của khách hàng",
            "Gây tồn kho thành phẩm dư thừa lớn",
            "Chỉ áp dụng cho hàng tiêu dùng nhanh (FMCG)",
        ],
        "answer": 1,
        "explanation": "ETO phải thiết kế và chế tạo mới theo từng đơn (VD: tàu thủy, máy móc đặc thù) nên lead time dài và chi phí cao.",
    },
    {
        "id": "SV-08",
        "source": "Quiz tham khảo UIT",
        "topic": 3,
        "question": "Chứng từ nào được tạo ra để đáp ứng các ngày giao dự kiến (Schedule Lines) của một Sales Order?",
        "options": ["Outbound Delivery Document", "Goods Receipt", "Purchase Requisition", "Quotation"],
        "answer": 0,
        "explanation": "Outbound Delivery Document được sinh ra từ Schedule Lines của Sales Order để kho tiến hành nhặt hàng và giao.",
    },
    {
        "id": "SV-09",
        "source": "Quiz tham khảo UIT",
        "topic": 3,
        "question": "Trong quy trình mua hàng, cơ chế kiểm tra 3 bước (3-way matching) đối chiếu 3 chứng từ nào?",
        "options": [
            "Đơn mua hàng (PO), Phiếu nhập kho (GR) và Hóa đơn nhà cung cấp (Vendor Invoice)",
            "Yêu cầu mua (PR), Hợp đồng và Phiếu chi",
            "Báo giá (Quotation), Phiếu xuất kho và Hóa đơn bán",
            "Đơn mua hàng (PO), Đơn bán hàng (SO) và Hóa đơn",
        ],
        "answer": 0,
        "explanation": "3-way match đảm bảo số lượng và đơn giá khớp giữa PO (đặt mua), GR (thực nhận) và Invoice (NCC tính tiền).",
    },
    {
        "id": "SV-10",
        "source": "Quiz tham khảo UIT",
        "topic": 3,
        "question": "Trong quy trình sản xuất, bước Purchase Order (PO) có tác động trực tiếp nào đến quản lý hàng tồn kho ngay khi vừa tạo?",
        "options": [
            "Tăng ngay số lượng tồn kho thực tế (On-hand)",
            "Giảm ngay số lượng tồn kho thực tế",
            "Ghi nhận ngay bút toán nợ phải trả TK 331",
            "Chỉ cho phép xem số lượng 'đang đặt hàng' (Ordered/Incoming) trên báo cáo dự báo, chưa tăng tồn thực tế",
        ],
        "answer": 3,
        "explanation": "PO chưa nhập kho nên không tăng tồn thực tế và không sinh bút toán FI; nó chỉ hiển thị hàng đang về.",
    },
]

# ---------------------------------------------------------------------------
# 3. 35 NEW CURATED SYLLABUS QUESTIONS (DC-31..DC-65): AI, BPMN 3-GATE, ODOO 20
# ---------------------------------------------------------------------------
NEW_CURATED_QUESTIONS = [
    # --- AI & Big Data in ERP (15 câu) ---
    {
        "id": "DC-31",
        "source": "Trọng tâm AI & Đề cương mới",
        "topic": 5,
        "question": "Theo tài liệu 'Artificial Intelligence in ERP', hầu hết các ứng dụng AI trong hệ thống ERP hiện đại thuộc loại AI nào?",
        "options": ["Reactive Machine", "Limited Memory AI", "Theory of Mind AI", "Self-Aware AI"],
        "answer": 1,
        "explanation": "Limited Memory AI học từ dữ liệu lịch sử lưu trong bộ nhớ (sales, tồn kho, giao dịch) để dự đoán và hỗ trợ ra quyết định.",
    },
    {
        "id": "DC-32",
        "source": "Trọng tâm AI & Đề cương mới",
        "topic": 5,
        "question": "Đặc điểm của Học máy có giám sát (Supervised Machine Learning) khi ứng dụng trong ERP là gì?",
        "options": [
            "Học từ dữ liệu đã gán nhãn (Input + Output mẫu) để dự báo hoặc phát hiện gian lận",
            "Tự tìm cụm ẩn từ dữ liệu hoàn toàn không có nhãn",
            "Chỉ học qua thử – sai và phần thưởng mà không cần dữ liệu lịch sử",
            "Không thể áp dụng cho bài toán dự báo doanh số",
        ],
        "answer": 0,
        "explanation": "Supervised ML dùng dữ liệu lịch sử có nhãn (VD: hóa đơn gian lận/bình thường, doanh số thực theo tháng) để huấn luyện dự báo.",
    },
    {
        "id": "DC-33",
        "source": "Trọng tâm AI & Đề cương mới",
        "topic": 5,
        "question": "Bài toán nào sau đây trong ERP phù hợp nhất với Học máy không giám sát (Unsupervised Learning)?",
        "options": [
            "Tìm cụm phân khúc khách hàng ẩn và phát hiện bất thường từ dữ liệu chưa gán nhãn",
            "Nhập dữ liệu đơn mua hàng thủ công",
            "Khóa sổ kế toán cuối tháng theo luật cứng",
            "Đặt lịch họp cố định hàng tuần",
        ],
        "answer": 0,
        "explanation": "Unsupervised ML phát hiện mẫu ẩn, gom cụm khách hàng và hành vi bất thường mà không cần dữ liệu gán nhãn sẵn.",
    },
    {
        "id": "DC-34",
        "source": "Trọng tâm AI & Đề cương mới",
        "topic": 5,
        "question": "Loại học máy nào học thông qua cơ chế 'thử – sai và phản hồi' (trial, error, and feedback), thường dùng trong định giá động (dynamic pricing) và robot kho?",
        "options": [
            "Supervised Learning",
            "Unsupervised Learning",
            "Reinforcement Learning",
            "Static Rule Engine",
        ],
        "answer": 2,
        "explanation": "Reinforcement Learning tối ưu hành động dần dần nhờ phản hồi thưởng/phạt từ môi trường (VD: định giá động, xe/robot tự hành).",
    },
    {
        "id": "DC-35",
        "source": "Trọng tâm AI & Đề cương mới",
        "topic": 5,
        "question": "Lợi ích quan trọng nhất khi tích hợp Chatbot ứng dụng NLP (Natural Language Processing) vào hệ thống ERP đối với người dùng nội bộ là gì?",
        "options": [
            "Loại bỏ hoàn toàn nhu cầu có cơ sở dữ liệu tập trung",
            "Cho phép tương tác bằng ngôn ngữ tự nhiên, giảm đường cong học tập (learning curve) khi dùng ERP phức tạp",
            "Thay thế hoàn toàn vai trò lãnh đạo cấp cao",
            "Tự động tạo phần cứng máy chủ mới",
        ],
        "answer": 1,
        "explanation": "Chatbot NLP giúp nhân viên hỏi/tra cứu dữ liệu ERP tự nhiên, bớt bị rối bởi hàng trăm menu khác nhau giữa SAP/Oracle/Odoo.",
    },
    {
        "id": "DC-36",
        "source": "Trọng tâm AI & Đề cương mới",
        "topic": 5,
        "question": "Trong cấu trúc mạng nơ-ron học sâu (Deep Learning Neural Network), các phép tính toán phức tạp từ dữ liệu đầu vào được thực hiện chủ yếu ở lớp nào?",
        "options": ["Input Layer", "Hidden Layers (các lớp ẩn)", "Output Layer", "Presentation Tier"],
        "answer": 1,
        "explanation": "Deep Learning có nhiều Hidden Layers ẩn nằm giữa Input và Output để trích xuất đặc trưng và thực hiện tính toán phức tạp.",
    },
    {
        "id": "DC-37",
        "source": "Trọng tâm AI & Đề cương mới",
        "topic": 5,
        "question": "Ứng dụng 'Lead Scoring' bằng AI trong phân hệ Sales/CRM của ERP giúp ích gì cho đội bán hàng B2B?",
        "options": [
            "Chấm điểm và xếp hạng cơ hội bán hàng dựa trên dữ liệu lịch sử thay vì cảm tính",
            "Tự động hủy toàn bộ đơn hàng của khách cũ",
            "Ghi nhận khấu hao tài sản cố định",
            "Tính định mức nguyên vật liệu BOM",
        ],
        "answer": 0,
        "explanation": "AI Lead Scoring tổng hợp dữ liệu khách hàng, email, lịch sử tương tác để ưu tiên các cơ hội có xác suất chốt cao nhất.",
    },
    {
        "id": "DC-38",
        "source": "Trọng tâm AI & Đề cương mới",
        "topic": 5,
        "question": "Thứ tự đúng của quy trình Phân tích dự đoán (Predictive Analytics Pipeline) trên nền tảng ERP là gì?",
        "options": [
            "Ra quyết định → Tìm dữ liệu → Xóa CSDL → Huấn luyện mô hình",
            "Xác định bài toán & nguồn dữ liệu ERP/CRM → Tổng hợp lưu CSDL → Phân tích/huấn luyện & báo cáo nâng cao → Ra quyết định",
            "Viết hóa đơn → Thanh toán → Đóng kỳ kế toán → Dự báo",
            "Mua máy chủ → Tuyển thêm kế toán → Nhập Excel thủ công",
        ],
        "answer": 1,
        "explanation": "Theo Artificial_Intelligence_in_ERP.pdf: Xác định use case & data → Aggregating/Save DB → Analyze & Report → Decisions.",
    },
    {
        "id": "DC-39",
        "source": "Trọng tâm AI & Đề cương mới",
        "topic": 5,
        "question": "Trong ví dụ minh họa dự báo doanh số nhựa bằng SAP Analytics Cloud (SAC – Smart Predict) của tài liệu AI in ERP, hai biến bắt buộc cho mô hình chuỗi thời gian (Time-series) là gì?",
        "options": [
            "Tên nhân viên và địa chỉ giao hàng",
            "Biến mục tiêu (Sales/doanh số) và biến thời gian (Date/tháng)",
            "Màu sắc bao bì và mã thuế VAT",
            "Số điện thoại khách hàng và tên ngân hàng",
        ],
        "answer": 1,
        "explanation": "Time-series prediction bắt buộc có 2 biến: tín hiệu cần dự báo (Sales) và trục thời gian (Date); ví dụ SAC đạt MAPE = 1.94%.",
    },
    {
        "id": "DC-40",
        "source": "Trọng tâm AI & Đề cương mới",
        "topic": 5,
        "question": "Trong quản trị tồn kho doanh nghiệp, AI đặc biệt có giá trị tài chính cao vì hàng tồn kho thường chiếm khoảng bao nhiêu phần trăm tổng tài sản ngắn hạn?",
        "options": ["1% – 5%", "10% – 15%", "50% – 80%", "95% – 100%"],
        "answer": 2,
        "explanation": "Tài liệu Artificial_Intelligence_in_ERP.pdf nêu tồn kho chiếm 50–80% tổng tài sản ngắn hạn nên giảm sai số dự báo giúp giải phóng vốn rất lớn.",
    },
    {
        "id": "DC-41",
        "source": "Trọng tâm AI & Đề cương mới",
        "topic": 5,
        "question": "Hệ thống 'AI Demand Forecasting & Dynamic Safety Stock' khai thác trực tiếp nguồn dữ liệu nào sẵn có trong ERP?",
        "options": [
            "Lịch sử đơn bán hàng (SD), tồn kho thực (Inventory) và yếu tố mùa vụ",
            "Mật khẩu đăng nhập của nhân viên IT",
            "Chỉ duy nhất sơ đồ phòng ban",
            "Danh sách tài sản cố định văn phòng",
        ],
        "answer": 0,
        "explanation": "Dữ liệu Sales Order + tồn kho + khuyến mãi/mùa vụ là đầu vào cốt lõi để AI dự báo nhu cầu và tự chỉnh Safety Stock.",
    },
    {
        "id": "DC-42",
        "source": "Trọng tâm AI & Đề cương mới",
        "topic": 5,
        "question": "Trong chuỗi cung ứng, ý tưởng 'AI Supplier Risk Scoring' nên lấy dữ liệu đầu vào từ những chứng từ ERP nào?",
        "options": [
            "PO (Đơn mua), GR (Thời gian giao thực tế), QM (Tỷ lệ lỗi) và AP Invoice (Biến động giá)",
            "Chỉ cần danh sách khách hàng CRM",
            "Chỉ cần bảng chấm công nhân sự",
            "Chỉ cần biểu đồ BPMN",
        ],
        "answer": 0,
        "explanation": "Chấm điểm rủi ro NCC dựa trên dữ liệu mua hàng, độ đúng hạn thực tế lúc nhập kho (GR), chất lượng (QM) và giá hóa đơn.",
    },
    {
        "id": "DC-43",
        "source": "Trọng tâm AI & Đề cương mới",
        "topic": 5,
        "question": "Nếu dữ liệu gốc (Master Data) trong ERP chưa được làm sạch (Data Cleaning) trước khi huấn luyện mô hình AI thì sẽ dẫn đến hậu quả gì?",
        "options": [
            "AI tự động sửa sạch 100% nghiệp vụ thực tế mà không cần con người",
            "Vi phạm nguyên tắc GIGO (Garbage In, Garbage Out) — dự báo và khuyến nghị AI sai lệch nghiêm trọng",
            "Hệ thống chạy nhanh hơn gấp đôi",
            "Không ảnh hưởng gì đến kế hoạch mua hàng MRP",
        ],
        "answer": 1,
        "explanation": "Dữ liệu rác tạo ra mô hình AI sai lệch, kéo theo đặt sai hàng, tính sai giá và làm người dùng mất niềm tin vào ERP.",
    },
    {
        "id": "DC-44",
        "source": "Trọng tâm AI & Đề cương mới",
        "topic": 5,
        "question": "Chỉ số MAPE = 1.94% trong kết quả dự báo chuỗi thời gian trên SAP Analytics Cloud có ý nghĩa gì?",
        "options": [
            "Mô hình dự báo sai tới 98.06%",
            "Sai số phần trăm tuyệt đối trung bình của dự báo chỉ là 1.94% (độ chính xác rất cao)",
            "Doanh số giảm đúng 1.94% mỗi tháng",
            "Tỷ lệ khách hàng hủy đơn là 1.94%",
        ],
        "answer": 1,
        "explanation": "MAPE (Mean Absolute Percentage Error) càng nhỏ thì dự báo càng sát thực tế.",
    },
    {
        "id": "DC-45",
        "source": "Trọng tâm AI & Đề cương mới",
        "topic": 5,
        "question": "Trong Case Study chuỗi bán lẻ đa chi nhánh RetailMart (20 cửa hàng + 1 kênh online), ứng dụng AI nào giải quyết trực tiếp nỗi đau 'nơi thừa, nơi thiếu' và 'tồn kho ảo'?",
        "options": [
            "AI tự động đổi màu logo công ty",
            "AI Demand Forecasting gợi ý điều chuyển kho liên chi nhánh + Anomaly Detection cảnh báo lệch tồn kho",
            "AI soạn thảo hợp đồng thuê mặt bằng",
            "AI tạo nhạc nền tại cửa hàng",
        ],
        "answer": 1,
        "explanation": "Dự báo theo chi nhánh giúp điều chuyển chủ động, còn Anomaly Detection phát hiện sớm chênh lệch tồn thực so với hệ thống.",
    },

    # --- BPMN 3 Gateways, Cloud, Barcode vs RFID (8 câu) ---
    {
        "id": "DC-46",
        "source": "Trọng tâm AI & Đề cương mới",
        "topic": 5,
        "question": "Trong sơ đồ BPMN, ký hiệu hình thoi có vòng tròn ở giữa (Inclusive Gateway – OR) dùng để biểu diễn điều gì?",
        "options": [
            "Chỉ được chọn duy nhất 1 nhánh loại trừ",
            "Có thể đi 1, nhiều hoặc tất cả các nhánh thỏa mãn điều kiện",
            "Bắt buộc tách song song tất cả các nhánh vô điều kiện",
            "Kết thúc toàn bộ quy trình nghiệp vụ",
        ],
        "answer": 1,
        "explanation": "Phân biệt 3 cổng BPMN: XOR (X) = đúng 1 nhánh; OR (O) = 1 hoặc nhiều nhánh thỏa điều kiện; AND (+) = tất cả song song.",
    },
    {
        "id": "DC-47",
        "source": "Trọng tâm AI & Đề cương mới",
        "topic": 5,
        "question": "Trong BPMN, loại mũi tên nào dùng để thể hiện sự trao đổi thông điệp/chứng từ giữa HAI Pool (tổ chức) khác nhau, ví dụ Khách hàng và Doanh nghiệp?",
        "options": [
            "Sequence Flow (nét liền)",
            "Message Flow (nét đứt có đầu tròn/mũi tên rỗng)",
            "Association (nét chấm không mũi tên)",
            "Swimlane divider",
        ],
        "answer": 1,
        "explanation": "Sequence Flow (nét liền) chỉ dùng trong nội bộ 1 Pool; Message Flow (nét đứt) dùng để giao tiếp giữa 2 Pool khác nhau.",
    },
    {
        "id": "DC-48",
        "source": "Trọng tâm AI & Đề cương mới",
        "topic": 5,
        "question": "Trong BPMN, hình tròn có VIỀN ĐẬM (thick border) thể hiện ký hiệu nào?",
        "options": ["Start Event", "Intermediate Event", "End Event", "Activity / Task"],
        "answer": 2,
        "explanation": "Vòng tròn viền mảnh = Start Event; viền đôi = Intermediate Event; viền đậm = End Event.",
    },
    {
        "id": "DC-49",
        "source": "Trọng tâm AI & Đề cương mới",
        "topic": 5,
        "question": "Tại cổng gộp Parallel Gateway (AND – dấu +) trong BPMN, quy trình chỉ tiếp tục bước kế tiếp khi nào?",
        "options": [
            "Ngay khi nhánh đầu tiên hoàn thành",
            "Khi TẤT CẢ các nhánh song song đầu vào đều đã hoàn thành",
            "Khi người quản lý hủy một nửa số nhánh",
            "Không bao giờ cần đợi nhánh khác",
        ],
        "answer": 1,
        "explanation": "Cổng gộp AND đóng vai trò đồng bộ hóa (synchronization): phải đợi đủ mọi token từ các nhánh song song về tới.",
    },
    {
        "id": "DC-50",
        "source": "Trọng tâm AI & Đề cương mới",
        "topic": 5,
        "question": "So với Barcode truyền thống, ưu điểm vượt trội nhất của công nghệ RFID trong quản lý kho ERP là gì?",
        "options": [
            "Giá thẻ luôn rẻ hơn giấy in mã vạch",
            "Đọc được nhiều thẻ cùng lúc từ xa bằng sóng vô tuyến, không cần đường nhìn thẳng và có thể đọc/ghi cập nhật",
            "Chỉ đọc được khi đặt sát máy quét laser từng cái một",
            "Không lưu được thông tin gì ngoài số thứ tự",
        ],
        "answer": 1,
        "explanation": "RFID tăng tốc kiểm kê và tự động hóa kho lớn vượt trội so với Barcode dù chi phí thẻ/đầu đọc cao hơn.",
    },
    {
        "id": "DC-51",
        "source": "Trọng tâm AI & Đề cương mới",
        "topic": 5,
        "question": "Phát biểu nào là ĐÚNG khi so sánh Cloud ERP (SaaS) với On-Premise ERP đối với doanh nghiệp vừa và nhỏ (SME)?",
        "options": [
            "Cloud ERP đòi hỏi chi phí đầu tư máy chủ ban đầu (CAPEX) cao hơn On-Premise",
            "Cloud ERP chuyển chi phí sang OPEX thuê bao, triển khai nhanh và nhà cung cấp tự bảo trì nâng cấp",
            "On-Premise không cho phép tùy biến mã nguồn",
            "Cloud ERP không thể truy cập qua Internet",
        ],
        "answer": 1,
        "explanation": "Cloud ERP tối ưu cho SME nhờ vốn ban đầu thấp, triển khai nhanh và không cần đội IT vận hành hạ tầng.",
    },
    {
        "id": "DC-52",
        "source": "Trọng tâm AI & Đề cương mới",
        "topic": 5,
        "question": "Trong kiến trúc SAP S/4HANA (theo Global Bike v4.2), khái niệm nào hợp nhất việc quản lý Khách hàng và Nhà cung cấp vào một đầu mối duy nhất?",
        "options": ["Business Partner (BP)", "Client 000", "Chart of Accounts", "Routing Header"],
        "answer": 0,
        "explanation": "Trong S/4HANA, Business Partner (BP) là single point of entry thay thế các mã giao dịch cũ riêng lẻ cho Customer và Vendor.",
    },
    {
        "id": "DC-53",
        "source": "Trọng tâm AI & Đề cương mới",
        "topic": 5,
        "question": "Theo Đề cương và thực tiễn triển khai ERP, chiến lược nào giúp giảm thiểu rủi ro thất bại khi cấu hình phần mềm?",
        "options": [
            "Tùy biến (customize) lại toàn bộ mã nguồn ERP để giống 100% thói quen cũ trên Excel",
            "Hạn chế tùy biến quá mức và điều chỉnh quy trình theo chuẩn thực hành tốt nhất (Best Practices) của ERP",
            "Bỏ qua giai đoạn đào tạo người dùng để tiết kiệm ngân sách",
            "Đưa dữ liệu cũ chưa làm sạch thẳng lên hệ thống thật (Go-live)",
        ],
        "answer": 1,
        "explanation": "Minimal Customization + BPR theo Best Practices giúp giảm lỗi, dễ nâng cấp và đảm bảo thành công lâu dài.",
    },

    # --- Odoo 20 & Accounting Journal Entries (12 câu) ---
    {
        "id": "DC-54",
        "source": "Trọng tâm Odoo 20 & Đề cương mới",
        "topic": 4,
        "question": "Trên Odoo 20, khi bật chế độ định giá tồn kho 'Perpetual (at invoicing)', bút toán Giá vốn hàng bán (COGS) được hệ thống tự động ghi nhận tại thời điểm nào?",
        "options": [
            "Khi tạo báo giá (Quotation)",
            "Khi xác nhận hóa đơn bán hàng (Customer Invoice)",
            "Khi tạo lệnh sản xuất nháp",
            "Khi gửi email cảm ơn khách hàng",
        ],
        "answer": 1,
        "explanation": "Theo tài liệu Đồ án Odoo 20 (mục A6): với Perpetual (at invoicing), giá trị tồn kho cập nhật và COGS được ghi khi xác nhận hóa đơn bán.",
    },
    {
        "id": "DC-55",
        "source": "Trọng tâm Odoo 20 & Đề cương mới",
        "topic": 4,
        "question": "Khi giá nguyên vật liệu trên thị trường biến động mạnh, phương pháp định giá tồn kho nào trên Odoo phản ánh giá trị hàng tồn kho cuối kỳ sát thực tế thị trường nhất?",
        "options": ["Standard Price", "Average Cost (AVCO)", "FIFO (First-In, First-Out)", "Không phương pháp nào"],
        "answer": 2,
        "explanation": "FIFO xuất các lô cũ trước nên hàng còn tồn cuối kỳ mang giá các lô mới nhập gần nhất → sát giá thị trường hiện tại nhất.",
    },
    {
        "id": "DC-56",
        "source": "Trọng tâm Odoo 20 & Đề cương mới",
        "topic": 4,
        "question": "Thiết lập 'Bill Control = Received quantities' trên Odoo nhằm thực thi nguyên tắc kiểm soát nào trong quy trình Mua hàng?",
        "options": [
            "Cho phép thanh toán trước khi nhận hàng không cần kiểm tra",
            "Đối chiếu 3 bên (3-Way Match) — chỉ lập hóa đơn NCC theo số lượng hàng đã thực nhận",
            "Tự động hủy đơn mua sau 1 ngày",
            "Bỏ qua việc tạo phiếu nhập kho",
        ],
        "answer": 1,
        "explanation": "On received quantities ngăn thanh toán cho hàng chưa giao hoặc giao thiếu (phần thiếu sẽ nằm ở phiếu Backorder).",
    },
    {
        "id": "DC-57",
        "source": "Trọng tâm Odoo 20 & Đề cương mới",
        "topic": 3,
        "question": "Trên Odoo, khi đơn mua đặt 30 NVL nhưng thực tế chỉ nhận 20 NVL và chọn 'Create Backorder', hệ thống sẽ làm gì?",
        "options": [
            "Xóa 10 NVL còn thiếu khỏi lịch sử",
            "Hoàn tất nhập 20 NVL và tự tạo 1 phiếu nhập chờ (Backorder) cho 10 NVL còn lại",
            "Tự động tính hóa đơn cho cả 30 NVL dù chưa nhận đủ",
            "Chuyển đơn mua sang đơn bán hàng",
        ],
        "answer": 1,
        "explanation": "Backorder giúp theo dõi chính xác phần hàng chưa giao/nhận để tiếp nhận và kiểm soát ở đợt giao sau.",
    },
    {
        "id": "DC-58",
        "source": "Trọng tâm Odoo 20 & Đề cương mới",
        "topic": 3,
        "question": "Khi khách hàng trả lại 1 thành phẩm lỗi sau khi đã giao hàng và xuất hóa đơn, hai nghiệp vụ chuẩn cần thực hiện trên Odoo là gì?",
        "options": [
            "Tạo phiếu Return (nhập lại kho) và lập Credit Note (giảm trừ công nợ khách hàng)",
            "Xóa vĩnh viễn đơn bán hàng cũ",
            "Tạo thêm một đơn mua mới gửi cho chính khách hàng",
            "Đổi giá bán sản phẩm về 0 đồng",
        ],
        "answer": 0,
        "explanation": "Return khôi phục/xử lý hàng tồn kho vật lý, còn Credit Note đảo ngược bút toán doanh thu và TK 131 (giảm trừ công nợ).",
    },
    {
        "id": "DC-59",
        "source": "Trọng tâm Odoo 20 & Đề cương mới",
        "topic": 3,
        "question": "Để một thành phẩm trên Odoo TỰ ĐỘNG sinh ra Lệnh sản xuất (MO) ngay khi xác nhận Đơn bán hàng (SO), cần gắn cặp Route nào cho sản phẩm đó?",
        "options": [
            "Buy + Drop-ship",
            "Manufacture + Replenish on Order (MTO)",
            "Resell + Archive",
            "Cross-dock + Scrap",
        ],
        "answer": 1,
        "explanation": "Route MTO nối trực tiếp nhu cầu từ SO sang tạo MO tự động (với trường Source là số đơn bán).",
    },
    {
        "id": "DC-60",
        "source": "Trọng tâm Odoo 20 & Đề cương mới",
        "topic": 3,
        "question": "Cấu hình 'Reordering Rule (Min = 20, Max = 40)' cho một nguyên vật liệu trên Odoo có tác dụng gì khi tồn kho dự báo giảm xuống còn 13?",
        "options": [
            "Tự động chặn không cho bán hàng",
            "Tự động đề xuất/tạo yêu cầu báo giá (RFQ) mua thêm 27 đơn vị để đưa tồn về mức Max 40",
            "Xóa nguyên vật liệu khỏi BoM",
            "Tự động chuyển sang thành phẩm",
        ],
        "answer": 1,
        "explanation": "Khi tồn dự báo < Min (13 < 20), Reordering Rule kích hoạt bổ sung = Max − Dự báo = 40 − 13 = 27.",
    },
    {
        "id": "DC-61",
        "source": "Trọng tâm Odoo 20 & Đề cương mới",
        "topic": 3,
        "question": "Thao tác 'Scrap' trong một Lệnh sản xuất (Manufacturing Order) trên Odoo dùng để làm gì?",
        "options": [
            "Ghi nhận hao hụt/nguyên vật liệu hỏng để trừ tồn kho chính xác và cập nhật chi phí sản xuất",
            "Tạo đơn hàng khuyến mãi cho khách VIP",
            "Sao chép toàn bộ cơ sở dữ liệu",
            "Duyệt thanh toán hóa đơn nhà cung cấp",
        ],
        "answer": 0,
        "explanation": "Scrap đưa NVL/SP lỗi sang vị trí phế liệu ảo (Virtual Location/Scrap), giữ cho số liệu tồn kho khớp thực tế.",
    },
    {
        "id": "DC-62",
        "source": "Trọng tâm Odoo 20 & Đề cương mới",
        "topic": 5,
        "question": "Chuẩn API chính thức mới trên Odoo 20 Online (thay thế XML-RPC/JSON-RPC cũ) dùng để tích hợp với hệ thống ngoài như n8n, Postman hay dịch vụ AI là gì?",
        "options": [
            "FTP Batch File Upload",
            "JSON-2 API (POST /json/2/<model>/<method> kèm header Authorization: bearer <API key>)",
            "SOAP XML 1.0",
            "Telnet Terminal",
        ],
        "answer": 1,
        "explanation": "Đồ án IS336.R12 yêu cầu dùng chuẩn JSON-2 API của Odoo 20 với Bearer Token API Key.",
    },
    {
        "id": "DC-63",
        "source": "Trọng tâm Odoo 20 & Đề cương mới",
        "topic": 4,
        "question": "Theo hệ thống tài khoản kế toán Việt Nam, khi ghi nhận bút toán doanh thu bán hàng chưa thu tiền (đã xuất hóa đơn), định khoản nào là ĐÚNG?",
        "options": [
            "Nợ TK 131 (Phải thu KH) / Có TK 511 (Doanh thu) & Có TK 3331 (Thuế GTGT phải nộp)",
            "Nợ TK 511 / Có TK 131",
            "Nợ TK 331 / Có TK 111",
            "Nợ TK 152 / Có TK 632",
        ],
        "answer": 0,
        "explanation": "Tài sản 131 tăng ghi Nợ; Doanh thu 511 và Thuế phải nộp 3331 tăng ghi Có.",
    },
    {
        "id": "DC-64",
        "source": "Trọng tâm Odoo 20 & Đề cương mới",
        "topic": 4,
        "question": "Theo hệ thống tài khoản Việt Nam, bút toán ghi nhận Giá vốn hàng bán (COGS) khi xuất kho giao thành phẩm tự sản xuất cho khách hàng là gì?",
        "options": [
            "Nợ TK 155 / Có TK 632",
            "Nợ TK 632 (Giá vốn hàng bán) / Có TK 155 (Thành phẩm)",
            "Nợ TK 112 / Có TK 131",
            "Nợ TK 152 / Có TK 331",
        ],
        "answer": 1,
        "explanation": "Chi phí giá vốn (632) tăng ghi Nợ; Tài sản thành phẩm trong kho (155) giảm ghi Có.",
    },
    {
        "id": "DC-65",
        "source": "Trọng tâm Odoo 20 & Đề cương mới",
        "topic": 4,
        "question": "Khi thanh toán công nợ cho nhà cung cấp bằng chuyển khoản ngân hàng, định khoản chuẩn trên hệ thống là gì?",
        "options": [
            "Nợ TK 112 / Có TK 331",
            "Nợ TK 331 (Phải trả NCC) / Có TK 112 (Tiền gửi ngân hàng)",
            "Nợ TK 632 / Có TK 156",
            "Nợ TK 131 / Có TK 511",
        ],
        "answer": 1,
        "explanation": "Giảm nợ phải trả NCC (331 – nguồn vốn giảm) ghi Nợ; giảm tiền gửi ngân hàng (112 – tài sản giảm) ghi Có.",
    },
]


def main():
    with open(BASE_JSON, encoding="utf-8") as f:
        base_data = json.load(f)

    # Keep only clean base BANK-* and original DC-01..DC-30 so script is idempotent!
    base_questions = []
    for q in base_data["questions"]:
        qt_low = q["question"].lower().strip()
        # Drop broken unembedded-diagram items scraped from PDF bank
        if qt_low.startswith("0.2 ") or qt_low == "sơ đồ qui trình nghiệp vụ sau đây là qui trình":
            continue
        if q["id"].startswith("BANK-") or (q["id"].startswith("DC-") and int(q["id"].split("-")[1]) <= 30):
            base_questions.append(q)

    # Index by normalized stem
    stem_to_idx = {}
    merged = []
    for q in base_questions:
        ns = norm_stem(q["question"])
        if ns in stem_to_idx:
            continue
        stem_to_idx[ns] = len(merged)
        merged.append(q)

    upgraded_past = 0
    added_past = 0
    for pq in PAST_EXAM_QUESTIONS:
        pq = dict(pq)
        pq["topicName"] = TOPIC_NAMES[pq["topic"]]
        ns = norm_stem(pq["question"])
        if ns in stem_to_idx:
            # Upgrade existing BANK question with official past exam metadata + explanation
            idx = stem_to_idx[ns]
            existing = merged[idx]
            existing["source"] = "Đề thi thật UIT"
            existing["isPastExam"] = True
            existing["examRef"] = pq["examRef"]
            existing["explanation"] = pq["explanation"]
            # Ensure accurate answer/options from verified past exam version
            existing["options"] = pq["options"]
            existing["answer"] = pq["answer"]
            existing["topic"] = pq["topic"]
            existing["topicName"] = pq["topicName"]
            upgraded_past += 1
        else:
            stem_to_idx[ns] = len(merged)
            merged.append(pq)
            added_past += 1

    added_sv = 0
    skipped_sv = 0
    for sq in VERIFIED_SV_QUESTIONS:
        sq = dict(sq)
        sq["topicName"] = TOPIC_NAMES[sq["topic"]]
        ns = norm_stem(sq["question"])
        if ns in stem_to_idx:
            skipped_sv += 1
            continue
        stem_to_idx[ns] = len(merged)
        merged.append(sq)
        added_sv += 1

    added_dc = 0
    skipped_dc = 0
    for dq in NEW_CURATED_QUESTIONS:
        dq = dict(dq)
        dq["topicName"] = TOPIC_NAMES[dq["topic"]]
        ns = norm_stem(dq["question"])
        if ns in stem_to_idx:
            skipped_dc += 1
            continue
        stem_to_idx[ns] = len(merged)
        merged.append(dq)
        added_dc += 1

    # Strict invariants check
    seen_ids = set()
    seen_stems = set()
    for q in merged:
        assert q["id"] not in seen_ids, f"Duplicate ID: {q['id']}"
        seen_ids.add(q["id"])
        ns = norm_stem(q["question"])
        assert ns not in seen_stems, f"Duplicate stem: {q['id']} -> {q['question']}"
        seen_stems.add(ns)
        assert isinstance(q["options"], list) and len(q["options"]) == 4, f"Bad options len: {q['id']}"
        assert all(isinstance(o, str) and o.strip() for o in q["options"]), f"Empty option: {q['id']}"
        assert isinstance(q["answer"], int) and 0 <= q["answer"] <= 3, f"Bad answer idx: {q['id']}"
        assert q["topic"] in TOPIC_NAMES, f"Bad topic: {q['id']}"
        q["topicName"] = TOPIC_NAMES[q["topic"]]

    counts_by_topic = {str(t): sum(1 for q in merged if q["topic"] == t) for t in sorted(TOPIC_NAMES)}
    past_exam_count = sum(1 for q in merged if q.get("isPastExam"))
    curated_count = sum(1 for q in merged if q["id"].startswith("DC-"))
    sv_count = sum(1 for q in merged if q["id"].startswith("SV-"))
    bank_count = sum(1 for q in merged if q["id"].startswith("BANK-") and not q.get("isPastExam"))

    meta = {
        "course": "IS336.R12 - Hoạch định nguồn lực doanh nghiệp (ERP - UIT)",
        "instructor": "Văn Đức Sơn Hà",
        "examFormat": "35 câu Trắc nghiệm (7đ) + Tự luận & Case Study (3đ) | 75 phút đóng tài liệu",
        "updatedAt": "2026-12-30",
        "totalQuestions": len(merged),
        "pastExamCount": past_exam_count,
        "curatedCount": curated_count,
        "svQuizCount": sv_count,
        "bankCount": bank_count,
        "topics": {str(k): v for k, v in TOPIC_NAMES.items()},
        "countsByTopic": counts_by_topic,
    }

    out = {"meta": meta, "questions": merged}
    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)

    with open(OUT_JS, "w", encoding="utf-8") as f:
        f.write("window.ERP_QUIZ_DATA = ")
        json.dump(out, f, ensure_ascii=False)
        f.write(";\n")

    print("=== BUILD SUMMARY ===")
    print(f"Total questions: {len(merged)}")
    print(f"Past Exam (total tagged): {past_exam_count} (upgraded={upgraded_past}, added={added_past})")
    print(f"Curated DC-*: {curated_count} (new added={added_dc}, skipped={skipped_dc})")
    print(f"SV Quiz verified: {sv_count} (added={added_sv}, skipped={skipped_sv})")
    print(f"Bank (non-past-exam): {bank_count}")
    print("By topic:", counts_by_topic)
    print("By source:", dict(Counter(q["source"] for q in merged)))


if __name__ == "__main__":
    main()
