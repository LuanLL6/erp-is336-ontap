# -*- coding: utf-8 -*-
"""
Build the cohesive 1-volume print-ready A4 study book:
  d:\ERP\Ôn tập\04_TAI_LIEU_IN_AN_PDF\IS336_Cuon_OnThi_InAn_1Tap.pdf

Design DNA modeled directly after PH002_Cuon_OnThi_InAn_1Tap.pdf:
- Left navy sidebar cover page + teal vertical title accent + 3 colored summary cards + overview SVG + 2-column footer
- Exact 2-pass Table of Contents (page numbers computed from rendered Pass-1 PDF via pypdf)
- Consistent Navy (#0f2d47) / Teal (#0f766e) / Amber (#b45309) visual hierarchy
- Running header & footer across interior pages (hidden on Cover via @page :first)
- Part opener dark-navy rounded banners (PHẦN 1, PHẦN 2, PHẦN 3)
- 2-page tear-out Cheat Sheet (MẶT 1 navy + MẶT 2 teal, 2-column numbered colored cards)
- Card-formatted 20 teacher essays & Case Studies with crisp vector BPMN Swimlane SVGs
- Practice exams with dot-grid scratch/answer boxes + Navy answer-key strip & detailed explanations per exam
"""

import html
import json
import os
import re
import subprocess
import sys
import tempfile

BASE_DIR = r"d:\ERP\Ôn tập"
RAW_DIR = os.path.join(BASE_DIR, "raw")
OUT_DIR = os.path.join(BASE_DIR, "04_TAI_LIEU_IN_AN_PDF")
OUT_PDF = os.path.join(OUT_DIR, "IS336_Cuon_OnThi_InAn_1Tap.pdf")

sys.path.insert(0, RAW_DIR)
import build_print_pdfs as bp  # reuse SVGS, md_to_html, format_inline, read_md, CHROME


# ---------------------------------------------------------------------------
# 1. CSS — PH002 VISUAL IDENTITY (PRINT-READY A4)
# ---------------------------------------------------------------------------
BOOK_CSS = """
@page {
  size: A4 portrait;
  margin: 15mm 13mm 14mm 13mm;
  @top-left {
    content: "IS336 · Ấn Bản In 1 Cuốn Duy Nhất (Đủ Chỗ Ghi Bài)";
    font-family: "Segoe UI", Arial, sans-serif;
    font-size: 7.4pt;
    color: #475569;
    border-bottom: 0.6pt solid #cbd5e1;
    padding-bottom: 3pt;
    white-space: nowrap;
  }
  @top-center {
    content: "";
    border-bottom: 0.6pt solid #cbd5e1;
    padding-bottom: 3pt;
  }
  @top-right {
    content: "Thầy Văn Đức Sơn Hà · UIT";
    font-family: "Segoe UI", Arial, sans-serif;
    font-size: 7.4pt;
    color: #475569;
    border-bottom: 0.6pt solid #cbd5e1;
    padding-bottom: 3pt;
    white-space: nowrap;
  }
  @bottom-left {
    content: "IS336 — Hoạch định nguồn lực doanh nghiệp (UIT) | Bộ Đề Cương Ôn Thi Cuối Kỳ";
    font-family: "Segoe UI", Arial, sans-serif;
    font-size: 7.3pt;
    color: #475569;
    border-top: 0.6pt solid #cbd5e1;
    padding-top: 3pt;
    white-space: nowrap;
  }
  @bottom-center {
    content: "";
    border-top: 0.6pt solid #cbd5e1;
    padding-top: 3pt;
  }
  @bottom-right {
    content: "Trang " counter(page) " / " counter(pages);
    font-family: "Segoe UI", Arial, sans-serif;
    font-size: 7.4pt;
    font-weight: 700;
    color: #0f2d47;
    border-top: 0.6pt solid #cbd5e1;
    padding-top: 3pt;
    white-space: nowrap;
  }
}

@page cover {
  size: A4 portrait;
  margin: 0;
  @top-left { content: none; border: none; }
  @top-center { content: none; border: none; }
  @top-right { content: none; border: none; }
  @bottom-left { content: none; border: none; }
  @bottom-center { content: none; border: none; }
  @bottom-right { content: none; border: none; }
}

@page cheatsheet {
  size: A4 portrait;
  margin: 11mm 9mm 10mm 9mm;
  @top-left {
    content: "IS336 · Ấn Bản In 1 Cuốn Duy Nhất (Đủ Chỗ Ghi Bài)";
    font-family: "Segoe UI", Arial, sans-serif;
    font-size: 7pt;
    color: #475569;
    border-bottom: 0.6pt solid #cbd5e1;
    padding-bottom: 2pt;
    white-space: nowrap;
  }
  @top-center {
    content: "";
    border-bottom: 0.6pt solid #cbd5e1;
    padding-bottom: 2pt;
  }
  @top-right {
    content: "Thầy Văn Đức Sơn Hà · UIT";
    font-family: "Segoe UI", Arial, sans-serif;
    font-size: 7pt;
    color: #475569;
    border-bottom: 0.6pt solid #cbd5e1;
    padding-bottom: 2pt;
    white-space: nowrap;
  }
  @bottom-left {
    content: "IS336 — Phiếu Kiến Thức Siêu Tốc 1 Tờ A4 (In rời 2 mặt)";
    font-family: "Segoe UI", Arial, sans-serif;
    font-size: 7pt;
    color: #475569;
    border-top: 0.6pt solid #cbd5e1;
    padding-top: 2pt;
    white-space: nowrap;
  }
  @bottom-center {
    content: "";
    border-top: 0.6pt solid #cbd5e1;
    padding-top: 2pt;
  }
  @bottom-right {
    content: "Trang " counter(page) " / " counter(pages);
    font-family: "Segoe UI", Arial, sans-serif;
    font-size: 7pt;
    font-weight: 700;
    color: #0f2d47;
    border-top: 0.6pt solid #cbd5e1;
    padding-top: 2pt;
    white-space: nowrap;
  }
}

* { box-sizing: border-box; }
body {
  font-family: "Segoe UI", Arial, sans-serif;
  font-size: 9.1pt;
  line-height: 1.46;
  color: #1e293b;
  margin: 0;
  padding: 0;
  background: #ffffff;
}

/* ---------------- COVER PAGE ---------------- */
.cover-page {
  page: cover;
  position: relative;
  width: 210mm;
  height: 297mm;
  padding: 0;
  background: #ffffff;
  overflow: hidden;
  page-break-after: always;
  break-after: page;
}
.cover-sidebar {
  position: absolute;
  left: 0; top: 0; bottom: 0;
  width: 7mm;
  background: #0f2d47;
}
.cover-topbar {
  position: absolute;
  left: 7mm; right: 0; top: 0;
  height: 6.5mm;
  background: #0f766e;
}
.cover-inner {
  position: absolute;
  left: 22mm; right: 17mm; top: 24mm; bottom: 14mm;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
}
.cover-kicker {
  font-size: 9.5pt;
  font-weight: 800;
  letter-spacing: 0.8px;
  color: #0f2d47;
  text-transform: uppercase;
  margin-bottom: 4px;
}
.cover-kicker-sub {
  font-size: 10pt;
  color: #334155;
  margin-bottom: 34mm;
}
.cover-pill {
  display: inline-block;
  background: #0f2d47;
  color: #ffffff;
  font-size: 7.8pt;
  font-weight: 800;
  letter-spacing: 0.6px;
  padding: 5px 12px;
  border-radius: 99px;
  margin-bottom: 12px;
}
.cover-title-block {
  border-left: 4px solid #0f766e;
  padding-left: 16px;
}
.cover-title {
  font-size: 27pt;
  font-weight: 900;
  line-height: 1.18;
  color: #0f2d47;
  margin: 0 0 10px;
}
.cover-subtitle {
  font-size: 13pt;
  font-weight: 700;
  color: #0f766e;
  margin: 0 0 14px;
}
.cover-desc {
  font-size: 9.9pt;
  line-height: 1.55;
  color: #334155;
  margin: 0;
  max-width: 150mm;
}
.cover-cards {
  display: grid;
  grid-template-columns: 1fr 1fr 1fr;
  gap: 12px;
  margin: 22px 0 18px;
}
.cover-card {
  border: 1px solid #cbd5e1;
  border-radius: 6px;
  padding: 12px 13px;
  background: #ffffff;
  border-top: 3.5px solid #0f2d47;
}
.cover-card.teal { border-top-color: #0f766e; }
.cover-card.amber { border-top-color: #b45309; }
.cover-card-title {
  font-size: 8.6pt;
  font-weight: 800;
  color: #0f2d47;
  letter-spacing: 0.3px;
  margin-bottom: 5px;
}
.cover-card p {
  font-size: 8.1pt;
  line-height: 1.42;
  color: #475569;
  margin: 0;
}
.cover-svg-panel {
  border: 1px solid #cbd5e1;
  border-radius: 8px;
  background: #f8fafc;
  padding: 14px 16px 10px;
  margin-bottom: 18px;
}
.cover-footer {
  border-top: 1px solid #cbd5e1;
  padding-top: 10px;
  display: flex;
  justify-content: space-between;
  gap: 16px;
  font-size: 8pt;
  color: #334155;
  line-height: 1.48;
}
.cover-footer-right { text-align: right; white-space: nowrap; }
.cover-footer-bar {
  margin-top: 12px;
  padding-top: 8px;
  display: flex;
  justify-content: space-between;
  font-size: 7.4pt;
  color: #64748b;
}

/* ---------------- TABLE OF CONTENTS ---------------- */
.toc-page {
  page-break-after: always;
  break-after: page;
}
.toc-title {
  font-size: 19pt;
  font-weight: 900;
  color: #0f2d47;
  border-bottom: 2.5px solid #0f2d47;
  padding-bottom: 6px;
  margin: 0 0 14px;
}
.toc-row {
  display: flex;
  align-items: baseline;
  margin: 3px 0;
  font-size: 8.85pt;
  color: #1e293b;
}
.toc-row.major {
  font-weight: 800;
  color: #0f2d47;
  font-size: 9.4pt;
  margin-top: 10px;
  margin-bottom: 3px;
}
.toc-row.sub {
  padding-left: 16px;
  font-size: 8.45pt;
  color: #334155;
}
.toc-row.sub2 {
  padding-left: 30px;
  font-size: 8.15pt;
  color: #475569;
}
.toc-dots {
  flex: 1;
  border-bottom: 1px dotted #94a3b8;
  margin: 0 6px;
  min-width: 16px;
  position: relative;
  top: -2px;
}
.toc-pg {
  font-weight: 700;
  color: #0f2d47;
  min-width: 18px;
  text-align: right;
  font-variant-numeric: tabular-nums;
}

/* ---------------- PART BANNERS & HEADINGS ---------------- */
.part-banner {
  background: #0f2d47;
  color: #ffffff;
  border-radius: 7px;
  padding: 13px 18px;
  margin: 0 0 14px;
  break-inside: avoid;
}
.part-banner .kicker {
  font-size: 7.4pt;
  font-weight: 800;
  letter-spacing: 0.9px;
  color: #7dd3fc;
  text-transform: uppercase;
  margin-bottom: 4px;
}
.part-banner h1 {
  font-size: 16pt;
  font-weight: 900;
  color: #ffffff;
  border: none;
  margin: 0 0 4px;
  padding: 0;
  line-height: 1.25;
}
.part-banner p {
  font-size: 8.5pt;
  color: #cbd5e1;
  margin: 0;
}

h1.sec-h1 {
  font-size: 12.6pt;
  font-weight: 800;
  color: #0f2d47;
  border-bottom: 1.8px solid #0f2d47;
  padding-bottom: 3px;
  margin: 13px 0 7px;
  break-after: avoid;
}
h2.sub-bar {
  font-size: 9.8pt;
  font-weight: 800;
  color: #0f2d47;
  border-left: 3.5px solid #0f766e;
  padding: 2px 0 2px 8px;
  margin: 9px 0 5px;
  background: none;
  break-after: avoid;
}
/* Styles for reused md_to_html output inside theory sections */
.md-body h1 {
  font-size: 11.8pt;
  font-weight: 800;
  color: #0f2d47;
  border-bottom: 1.5px solid #0f2d47;
  padding-bottom: 2.5px;
  margin: 11px 0 6px;
  break-after: avoid;
}
.md-body h2 {
  font-size: 9.7pt;
  font-weight: 800;
  color: #0f2d47;
  border-left: 3.5px solid #0f766e;
  background: #f4f7fa;
  padding: 3px 8px;
  margin: 9px 0 5px;
  break-after: avoid;
}
.md-body h3 {
  font-size: 9.1pt;
  font-weight: 700;
  color: #0f3d6e;
  margin: 7px 0 3px;
  break-after: avoid;
}
.md-body h4 {
  font-size: 8.8pt;
  font-weight: 700;
  color: #0f2d47;
  margin: 6px 0 2.5px;
  break-after: avoid;
}
p { margin: 3.5px 0 5px; }
ul, ol { margin: 2.5px 0 5px 17px; padding: 0; }
li { margin-bottom: 2.2px; }
li.sub-li { margin-left: 15px; list-style-type: circle; font-size: 8.75pt; }
hr { border: none; border-top: 1px dashed #cbd5e1; margin: 8px 0; }
code {
  font-family: Consolas, "Courier New", monospace;
  font-size: 8pt;
  background: #f1f5f9;
  border: 0.6pt solid #cbd5e1;
  padding: 0 3px;
  border-radius: 3px;
  color: #0f2d47;
}
.doc-ref { font-weight: 600; color: #0f2d47; }

/* ---------------- CALLOUT BOXES ---------------- */
.callout, .callout-blue {
  background: #f0f9ff;
  border: 1px solid #bae6fd;
  border-left: 3.5px solid #0284c7;
  border-radius: 4px;
  padding: 7px 11px;
  margin: 7px 0 9px;
  font-size: 8.7pt;
  break-inside: avoid;
}
.callout-amber {
  background: #fef8ec;
  border: 1px solid #fde68a;
  border-left: 3.5px solid #b45309;
  border-radius: 5px;
  padding: 8px 12px;
  margin: 8px 0 10px;
  font-size: 8.65pt;
  break-inside: avoid;
}
.callout-teal {
  background: #eefaf7;
  border: 1px solid #99f6e4;
  border-left: 3.5px solid #0f766e;
  border-radius: 5px;
  padding: 8px 12px;
  margin: 8px 0 10px;
  font-size: 8.65pt;
  break-inside: avoid;
}
.callout-red {
  background: #fff5f5;
  border: 1px solid #fecaca;
  border-left: 3.5px solid #b91c1c;
  border-radius: 5px;
  padding: 7px 11px;
  margin: 7px 0 9px;
  font-size: 8.6pt;
  break-inside: avoid;
}
.callout-title {
  font-size: 8.2pt;
  font-weight: 800;
  text-transform: uppercase;
  letter-spacing: 0.4px;
  margin-bottom: 4px;
  color: #0f2d47;
}
.callout-amber .callout-title { color: #92400e; }
.callout-teal .callout-title { color: #0f766e; }
.callout-red .callout-title { color: #991b1b; }

/* ---------------- TABLES ---------------- */
table {
  width: 100%;
  border-collapse: collapse;
  margin: 5px 0 9px;
  font-size: 8.2pt;
  break-inside: auto;
}
thead { display: table-header-group; }
tr { break-inside: avoid; }
th, td {
  border: 0.8pt solid #cbd5e1;
  padding: 4.5px 6.5px;
  vertical-align: top;
}
th {
  background: #0f2d47;
  color: #ffffff;
  font-weight: 700;
  text-align: left;
}
tbody tr:nth-child(even) td { background: #f8fafc; }

/* ---------------- SVG & MATH ---------------- */
.svg-box {
  margin: 7px 0 9px;
  padding: 6px 8px;
  border: 1px solid #cbd5e1;
  border-radius: 6px;
  background: #ffffff;
  break-inside: avoid;
}
.svg-caption {
  font-size: 7.7pt;
  font-style: italic;
  color: #475569;
  text-align: center;
  margin-top: 3px;
}
.math { font-family: "Cambria Math", "Segoe UI", Arial, sans-serif; font-weight: 600; color: #0f172a; }
.math-note { font-size: 7.5pt; font-weight: 400; color: #475569; }
.math-block {
  text-align: center;
  background: #f8fafc;
  border: 1px solid #cbd5e1;
  border-radius: 4px;
  padding: 5px 9px;
  margin: 5px 0 7px;
  font-size: 8.9pt;
  break-inside: avoid;
}
.frac { display: inline-flex; flex-direction: column; vertical-align: middle; text-align: center; font-size: 8pt; margin: 0 2px; }
.frac .num { border-bottom: 1px solid #0f172a; padding: 0 3px 1px; }
.frac .den { padding: 1px 3px 0; }

/* ---------------- CHEAT SHEET (2 EXACT PAGES) ---------------- */
.cs-page {
  page: cheatsheet;
  page-break-before: always;
  break-before: page;
}
.cs-banner {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 12px;
  background: #0f2d47;
  color: #ffffff;
  border-radius: 6px;
  padding: 9px 14px;
  margin-bottom: 8px;
}
.cs-banner.teal { background: #0f766e; }
.cs-banner h2 {
  font-size: 11.4pt;
  font-weight: 900;
  color: #ffffff;
  border: none;
  background: none;
  padding: 0;
  margin: 0;
}
.cs-banner .cs-note {
  font-size: 7.2pt;
  color: #e2e8f0;
  text-align: right;
  max-width: 58mm;
}
.cs-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 7px;
  margin-bottom: 7px;
}
.cs-card {
  border: 1px solid #cbd5e1;
  border-radius: 5px;
  padding: 6px 8px;
  background: #ffffff;
  font-size: 7.45pt;
  line-height: 1.34;
  border-top: 2.8px solid #0f2d47;
  break-inside: avoid;
}
.cs-card.teal { border-top-color: #0f766e; }
.cs-card.amber { border-top-color: #b45309; }
.cs-card.red { border-top-color: #b91c1c; }
.cs-card-h {
  font-size: 7.8pt;
  font-weight: 800;
  color: #0f2d47;
  text-transform: uppercase;
  margin-bottom: 3.5px;
  letter-spacing: 0.2px;
}
.cs-card.teal .cs-card-h { color: #0f766e; }
.cs-card.amber .cs-card-h { color: #b45309; }
.cs-card.red .cs-card-h { color: #b91c1c; }
.cs-card ul { margin: 2px 0 2px 13px; }
.cs-card li { margin-bottom: 1.8px; }
.cs-card table { font-size: 7pt; margin: 3px 0 2px; }
.cs-card th, .cs-card td { padding: 2.2px 4px; }
.cs-full { margin-bottom: 7px; }

/* ---------------- PART 2: ESSAY & CASE CARDS ---------------- */
.qa-card {
  border: 1px solid #cbd5e1;
  border-radius: 6px;
  overflow: hidden;
  margin-bottom: 10px;
  background: #ffffff;
  break-inside: avoid;
}
.qa-card-head {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 8px;
  background: #f1f5f9;
  border-bottom: 1px solid #cbd5e1;
  padding: 5px 10px;
}
.qa-card-title {
  font-size: 9pt;
  font-weight: 800;
  color: #0f2d47;
}
.qa-pill {
  font-size: 7.1pt;
  font-weight: 700;
  color: #0f2d47;
  background: #ffffff;
  border: 0.8pt solid #94a3b8;
  border-radius: 99px;
  padding: 1.5px 7px;
  white-space: nowrap;
}
.qa-card-body { padding: 7px 11px 8px; font-size: 8.65pt; }
.qa-prompt {
  border-left: 3px solid #0f2d47;
  background: #f8fafc;
  padding: 4px 8px;
  margin-bottom: 5px;
  font-size: 8.45pt;
  color: #1e293b;
}
.qa-ans-label {
  font-size: 7.3pt;
  font-weight: 800;
  letter-spacing: 0.4px;
  color: #0f766e;
  text-transform: uppercase;
  margin: 3px 0 3px;
}
.qa-card-body ul { margin: 2px 0 2px 16px; }
.qa-card-body li { margin-bottom: 2px; }

/* ---------------- PART 3: EXAMS & DOT-GRID WORKSPACE ---------------- */
.exam-header-box {
  border: 1.5px solid #0f2d47;
  border-radius: 6px;
  padding: 9px 13px;
  margin-bottom: 9px;
  background: #ffffff;
  break-inside: avoid;
}
.exam-header-top {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 8px;
  margin-bottom: 4px;
}
.exam-title {
  font-size: 12pt;
  font-weight: 900;
  color: #0f2d47;
  text-transform: uppercase;
}
.priority-badge {
  background: #991b1b;
  color: #ffffff;
  font-size: 7pt;
  font-weight: 800;
  padding: 2.5px 8px;
  border-radius: 4px;
  white-space: nowrap;
}
.priority-badge.teal { background: #0f766e; }
.priority-badge.amber { background: #b45309; }
.exam-meta {
  font-size: 8pt;
  color: #334155;
  border-top: 0.8pt solid #e2e8f0;
  padding-top: 4px;
}
.exam-part-bar {
  background: #f1f5f9;
  border-left: 4px solid #0f2d47;
  padding: 4px 10px;
  font-size: 8.8pt;
  font-weight: 800;
  color: #0f2d47;
  text-transform: uppercase;
  margin: 8px 0 6px;
  break-after: avoid;
}
.exam-q {
  border: 0.8pt solid #cbd5e1;
  border-radius: 5px;
  padding: 6px 9px 6px;
  margin-bottom: 6px;
  background: #ffffff;
  break-inside: avoid;
}
.exam-q-head {
  font-size: 8.7pt;
  font-weight: 700;
  color: #0f2d47;
  margin-bottom: 3.5px;
  line-height: 1.38;
}
.pts-tag {
  display: inline-block;
  background: #fef3c7;
  color: #92400e;
  border: 0.6pt solid #f59e0b;
  border-radius: 3px;
  font-size: 7pt;
  font-weight: 800;
  padding: 0 4.5px;
  margin-left: 4px;
  vertical-align: middle;
}
.exam-opts {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 2px 12px;
  font-size: 8.3pt;
  color: #1e293b;
  margin-bottom: 4px;
}
.exam-opts.long { grid-template-columns: 1fr; }
.dot-box {
  border: 0.8pt dashed #94a3b8;
  border-radius: 4px;
  background-color: #fafbfc;
  background-image: radial-gradient(#cbd5e1 0.85px, transparent 0.85px);
  background-size: 4.5mm 4.5mm;
  padding: 3px 6px;
  position: relative;
}
.dot-label {
  font-size: 6.7pt;
  color: #94a3b8;
  font-style: italic;
  background: rgba(250, 251, 252, 0.85);
  display: inline-block;
  padding: 0 3px;
}
.dot-sm { height: 15mm; }
.dot-md { height: 32mm; }
.dot-lg { height: 56mm; }
.dot-xl { height: 74mm; }

/* Compact DC bank questions (to stay concise & save paper!) */
.dc-item {
  border-bottom: 0.7pt dotted #cbd5e1;
  padding: 3.5px 0 4px;
  font-size: 8.25pt;
  line-height: 1.35;
  break-inside: avoid;
}
.dc-item .qline { font-weight: 700; color: #0f2d47; margin-bottom: 1.5px; }
.dc-ref {
  font-size: 6.9pt;
  font-weight: 700;
  color: #0f766e;
  background: #eefaf7;
  border: 0.5pt solid #99f6e4;
  padding: 0 4px;
  border-radius: 3px;
  margin-right: 4px;
}
.dc-opts { display: grid; grid-template-columns: 1fr 1fr; gap: 1px 10px; margin-left: 6px; color: #1e293b; }
.dc-opts.long { grid-template-columns: 1fr; }

/* Solutions */
.sol-title {
  font-size: 12.2pt;
  font-weight: 900;
  color: #0f766e;
  border-bottom: 2px solid #0f766e;
  padding-bottom: 3px;
  margin: 0 0 8px;
  break-after: avoid;
}
.ans-table { width: 100%; border-collapse: collapse; margin: 5px 0 9px; break-inside: avoid; }
.ans-table th {
  background: #0f2d47;
  color: #ffffff;
  font-size: 7.8pt;
  text-align: center;
  padding: 3px 4px;
  border: 0.7pt solid #0f2d47;
}
.ans-table td {
  background: #eefaf7;
  color: #0f2d47;
  font-weight: 800;
  font-size: 8.2pt;
  text-align: center;
  padding: 3px 4px;
  border: 0.7pt solid #94a3b8;
}
.sol-item {
  border-left: 2.8px solid #0f2d47;
  background: #f8fafc;
  padding: 2.6px 7.5px;
  margin-bottom: 3px;
  font-size: 7.75pt;
  line-height: 1.32;
  break-inside: avoid;
}
.sol-item strong.sh { color: #0f2d47; }
.sol-tip { color: #92400e; font-weight: 700; }

/* Score table blank row height for pen writing */
.write-table td { height: 7.8mm; }
.check-box-cell { text-align: center; font-size: 11pt; }

.page-break { page-break-before: always; break-before: page; }
.step-badge {
  display: inline-block;
  background: #0f2d47;
  color: #fff;
  font-size: 7.4pt;
  font-weight: 800;
  padding: 1px 6px;
  border-radius: 3px;
  margin-right: 4px;
}
/* Hidden anchor markers used ONLY for exact Pass-1 page detection */
.toc-marker {
  font-size: 0.1pt;
  color: transparent;
  line-height: 0;
  height: 0;
  overflow: hidden;
  display: block;
}
"""


# ---------------------------------------------------------------------------
# 2. COVER PAGE OVERVIEW SVG (PH002 STYLE)
# ---------------------------------------------------------------------------
def build_cover_svg():
    return """
<svg viewBox="0 0 680 128" width="100%" xmlns="http://www.w3.org/2000/svg" style="font-family:Segoe UI,Arial,sans-serif;">
  <defs>
    <marker id="cvArr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#0f766e"/>
    </marker>
  </defs>
  <!-- Left block: Silos -> Centralized DB -->
  <rect x="14" y="16" width="128" height="84" rx="7" fill="#ffffff" stroke="#cbd5e1" stroke-width="1"/>
  <text x="78" y="34" text-anchor="middle" font-size="8.2" font-weight="800" fill="#0f2d47">1. DỮ LIỆU LÕI</text>
  <rect x="30" y="42" width="96" height="14" rx="3" fill="#e0f2fe" stroke="#0284c7" stroke-width="0.9"/>
  <text x="78" y="52" text-anchor="middle" font-size="7.4" font-weight="700" fill="#0f2d47">Org Data (SAP)</text>
  <rect x="30" y="60" width="96" height="14" rx="3" fill="#dcfce7" stroke="#166534" stroke-width="0.9"/>
  <text x="78" y="70" text-anchor="middle" font-size="7.4" font-weight="700" fill="#166534">Master Data / BOM</text>
  <rect x="30" y="78" width="96" height="14" rx="3" fill="#fef3c7" stroke="#b45309" stroke-width="0.9"/>
  <text x="78" y="88" text-anchor="middle" font-size="7.4" font-weight="700" fill="#92400e">Transaction Data</text>

  <line x1="142" y1="58" x2="176" y2="58" stroke="#0f766e" stroke-width="1.8" marker-end="url(#cvArr)"/>

  <!-- Middle 1: Core Processes -->
  <rect x="180" y="16" width="144" height="84" rx="7" fill="#ffffff" stroke="#0f2d47" stroke-width="1.8"/>
  <text x="252" y="36" text-anchor="middle" font-size="10.2" font-weight="900" fill="#0f2d47">P2P · O2C · PP</text>
  <text x="252" y="52" text-anchor="middle" font-size="8" font-weight="600" fill="#334155">Quy trình tích hợp</text>
  <text x="252" y="67" text-anchor="middle" font-size="7.6" fill="#475569">3-Way Match · ATP · MTO</text>
  <text x="252" y="86" text-anchor="middle" font-size="7.6" font-weight="700" fill="#0f766e">FI/CO · FIFO · AVCO</text>

  <line x1="324" y1="58" x2="358" y2="58" stroke="#0f766e" stroke-width="1.8" marker-end="url(#cvArr)"/>

  <!-- Middle 2: BPMN & Odoo 20 -->
  <rect x="362" y="16" width="142" height="84" rx="7" fill="#ffffff" stroke="#0f766e" stroke-width="1.6"/>
  <text x="433" y="36" text-anchor="middle" font-size="9.8" font-weight="900" fill="#0f2d47">BPMN · ODOO 20</text>
  <text x="433" y="52" text-anchor="middle" font-size="7.8" font-weight="600" fill="#334155">XOR × · OR O · AND +</text>
  <text x="433" y="67" text-anchor="middle" font-size="7.6" fill="#475569">Perpetual at invoicing</text>
  <text x="433" y="86" text-anchor="middle" font-size="7.6" font-weight="700" fill="#b45309">JSON-2 API · Webhook</text>

  <line x1="504" y1="58" x2="538" y2="58" stroke="#0f766e" stroke-width="1.8" marker-end="url(#cvArr)"/>

  <!-- Right block: AI / Big Data -->
  <rect x="542" y="16" width="124" height="84" rx="7" fill="#ffffff" stroke="#b45309" stroke-width="1.5"/>
  <text x="604" y="36" text-anchor="middle" font-size="9.8" font-weight="900" fill="#0f2d47">AI &amp; BI</text>
  <circle cx="578" cy="59" r="9" fill="#0f2d47"/>
  <circle cx="604" cy="59" r="9" fill="#0f766e"/>
  <circle cx="630" cy="59" r="9" fill="#b45309"/>
  <text x="604" y="81" text-anchor="middle" font-size="7.4" font-weight="700" fill="#334155">Demand Forecasting</text>
  <text x="604" y="92" text-anchor="middle" font-size="6.9" fill="#0f766e">MAPE 1.94% · Anomaly</text>

  <text x="340" y="118" text-anchor="middle" font-size="7.8" fill="#64748b">
    Cấu trúc tổ chức SAP · Material Master · Định khoản VN · Case Study RetailMart · Predictive Analytics Pipeline
  </text>
</svg>
"""


def marker(mid: str) -> str:
    return ""


# ---------------------------------------------------------------------------
# 3. SECTION BUILDERS
# ---------------------------------------------------------------------------
def build_cover():
    return f"""
<div class="cover-page">
  <div class="cover-sidebar"></div>
  <div class="cover-topbar"></div>
  <div class="cover-inner">
    <div>
      <div class="cover-kicker">IS336.R12 · HOẠCH ĐỊNH NGUỒN LỰC DOANH NGHIỆP · ĐẠI HỌC CÔNG NGHỆ THÔNG TIN (UIT)</div>
      <div class="cover-kicker-sub">Ấn bản in ấn gọn 1 cuốn duy nhất — Đầy đủ kiến thức, sát đề thi, tiết kiệm giấy</div>
    </div>

    <div>
      <div class="cover-pill">BẢN IN 1 CUỐN · TIẾT KIỆM &amp; ĐỦ CHỖ GHI BÀI</div>
      <div class="cover-title-block">
        <div class="cover-title">Đề Cương Ôn Thi Cuối Kỳ<br/>ERP (IS336.R12)</div>
        <div class="cover-subtitle">Lý thuyết &amp; Cheat Sheet · 20 Tự luận &amp; BPMN · Đề thật &amp; Dự đoán AI</div>
        <p class="cover-desc">
          Gom trọn trong 1 cuốn: <strong>Phần 1</strong> hệ thống đủ 5 mảng kiến thức + Định khoản VN + Bảng bẫy kinh điển + Phiếu Cheat Sheet 1 tờ A4 (2 mặt);
          <strong>Phần 2</strong> giải chi tiết 20 câu tự luận thầy giao &amp; Case Study BPMN;
          <strong>Phần 3</strong> gồm Lộ trình 6 ngày, Đề thi thật UIT (2020–2022), 65 câu trọng tâm AI/Odoo 20 &amp; Phụ lục 6 đề dự đoán cuối kỳ kèm khung chấm bi ghi bài.
        </p>
      </div>

      <div class="cover-cards">
        <div class="cover-card">
          <div class="cover-card-title">PHẦN 1 · LÝ THUYẾT</div>
          <p>Đầy đủ 5 mảng đề cương, 7 sơ đồ vector, định khoản COGS, bảng bẫy kinh điển &amp; Cheat Sheet 2 mặt.</p>
        </div>
        <div class="cover-card teal">
          <div class="cover-card-title">PHẦN 2 · 20 TỰ LUẬN</div>
          <p>Card giải chi tiết 20 câu tự luận thầy giao (cập nhật cổng OR &amp; AI/ML) + Case Study BPMN chuẩn.</p>
        </div>
        <div class="cover-card amber">
          <div class="cover-card-title">PHẦN 3 · ĐỀ &amp; DỰ ĐOÁN</div>
          <p>2 Đề thi thật UIT + 65 câu Trọng tâm + 6 Đề dự đoán AI/RetailMart kèm khung chấm bi đủ chỗ viết.</p>
        </div>
      </div>

      <div class="cover-svg-panel">
        {build_cover_svg()}
      </div>
    </div>

    <div>
      <div class="cover-footer">
        <div>
          <strong>Nguồn đối chiếu:</strong> Đề cương ôn tập cuối kỳ · 186 tài liệu Moodle &amp; Drive <em>TÀI LIỆU ERP</em><br/>
          · Slide ERP 01–08 · <em>Artificial_Intelligence_in_ERP.pdf</em> · Đồ án Odoo 20 · 2 Đề thật UIT
        </div>
        <div class="cover-footer-right">
          <strong>Phiên bản:</strong> Bản in 1 cuốn v1.0 (12/2026)<br/>
          <strong>Giảng viên:</strong> Thầy Văn Đức Sơn Hà · UIT
        </div>
      </div>
      <div class="cover-footer-bar">
        <span>IS336 — Hoạch định nguồn lực doanh nghiệp (UIT) | Bộ Đề Cương Ôn Thi Cuối Kỳ</span>
        <span>Trang 1</span>
      </div>
    </div>
  </div>
</div>
"""


TOC_SPEC = [
    ("major", "P1", "Hệ Thống Kiến Thức Thi IS336 — Từ Gốc Đến Thành Thạo"),
    ("sub", "S10", "1.0. Chiến lược ôn thi & 6 quy tắc ăn trọn điểm của thầy Văn Đức Sơn Hà"),
    ("sub", "S11", "1.1. Mảng 1 — Nền tảng, Kiến trúc 3 lớp & Cấu trúc tổ chức SAP"),
    ("sub", "S12", "1.2. Mảng 2 — Dữ liệu trong ERP & Material Master Views"),
    ("sub", "S13", "1.3. Mảng 3 — 3 Quy trình nghiệp vụ tích hợp (P2P, O2C, Production)"),
    ("sub", "S14", "1.4. Mảng 4 — Tài chính, Kế toán tích hợp, Định giá kho Odoo & 10 Mẫu bút toán"),
    ("sub", "S15", "1.5. Mảng 5 — Triển khai ERP, Cloud, BPMN 3 cổng, Odoo 20 & AI trong ERP"),
    ("sub", "S16", "1.6. Bảng cảnh báo các bẫy kinh điển dễ mất điểm oan trong đề ERP"),
    ("sub", "S17", "1.7. Phiếu Kiến Thức Siêu Tốc 1 Tờ A4 (In rời 2 mặt ôn nhanh)"),
    ("major", "P2", "Bộ 20 Câu Tự Luận Thầy Giao & Case Study BPMN"),
    ("sub", "S21", "2.1. Giải chi tiết 20 câu tự luận trọng tâm (Nhóm 1 → Nhóm 5)"),
    ("sub", "S22", "2.2. Case Study thực chiến & Sơ đồ BPMN chuẩn Swimlanes"),
    ("major", "P3", "Lộ Trình, Bộ Đề Thi Thực Chiến & Dự Đoán Câu Cuối AI"),
    ("sub", "S30", "Lộ trình ôn thi 6 ngày & Bảng theo dõi điểm tự chấm"),
    ("sub", "S31", "Đề 1 — Đề Thi Thật UIT 01 (ERP_de1 · 19 câu TN + MPS + Chứng từ)"),
    ("sub", "S31S", "→ Lời giải chi tiết Đề 1"),
    ("sub", "S32", "Đề 2 — Đề Thi Thật UIT 02 (IS336 Mã 132 · 17 câu TN không trùng)"),
    ("sub", "S32S", "→ Lời giải chi tiết Đề 2"),
    ("sub", "S33", "Đề 3 — Bộ 65 câu Trọng tâm Đề cương mới, AI, BPMN 3 cổng & Odoo 20"),
    ("sub", "S33S", "→ Bảng đáp án nhanh & Giải thích chi tiết Đề 3"),
    ("sub", "S34", "Phụ lục — Dự đoán 6 Đề Tự luận cuối kỳ (AI, RetailMart, Odoo 20, MPS, BPMN)"),
]


def build_toc(page_map: dict) -> str:
    rows = []
    for cls, mid, label in TOC_SPEC:
        pg = page_map.get(mid, "—")
        rows.append(
            f'<div class="toc-row {cls}"><span>{html.escape(label)}</span>'
            f'<span class="toc-dots"></span><span class="toc-pg">{pg}</span></div>'
        )
    return f"""
<div class="toc-page">
  <div class="toc-title">Mục Lục Tài Liệu</div>
  {''.join(rows)}
</div>
"""


def build_cheatsheet_2pages() -> str:
    m1 = f"""
<div class="cs-page">
  {marker("S17")}
  <div class="cs-banner">
    <h2>PHIẾU KIẾN THỨC IS336 — MẶT 1: NỀN TẢNG, DỮ LIỆU &amp; QUY TRÌNH</h2>
    <div class="cs-note">Tách rời 1 tờ A4 in 2 mặt · Mang ôn trước giờ thi (đề đóng 75 phút)</div>
  </div>
  <div class="cs-grid">
    <div class="cs-card">
      <div class="cs-card-h">1. Nền Tảng &amp; Cấu Trúc Tổ Chức SAP</div>
      <ul>
        <li><strong>Information Silos:</strong> Phòng ban dùng Excel/PM riêng → trùng, sai, trễ. ERP khắc phục bằng <strong>1 CSDL tập trung (Single Source of Truth)</strong> + <strong>Real-time</strong>.</li>
        <li><strong>Tiến hóa:</strong> <code>1960s IC</code> → <code>1970s MRP</code> (MPS+BOM+Tồn) → <code>1980s MRP II</code> (+Work Center, tài chính SX) → <code>1990s ERP</code> → <code>2000s+ Cloud / AI / BI</code>.</li>
        <li><strong>Kiến trúc 3 lớp:</strong> <code>Presentation</code> (GUI/Fiori/Web) ↔ <code>Application</code> (Logic, phân quyền) ↔ <code>Database</code> (HANA/PostgreSQL).</li>
        <li><strong>Phân cấp SAP:</strong> <code>Client</code> → <code>Company Code</code> (pháp nhân lập BCTC) → <code>Plant</code> (nhà máy/định giá kho) → <code>Storage Location</code> (kho vật lý).</li>
        <li><strong>Luật cứng:</strong> <strong>1 Plant CHỈ thuộc duy nhất 1 Company Code</strong>.</li>
      </ul>
    </div>
    <div class="cs-card teal">
      <div class="cs-card-h">2. 3 Loại Dữ Liệu &amp; Chứng Từ Giao Dịch</div>
      <ul>
        <li><strong>Org Data</strong> <em>(rất ít đổi)</em>: Client, Company Code, Plant, Storage Location.</li>
        <li><strong>Master Data</strong> <em>(dùng chung)</em>: Material, Customer, Vendor, BOM, Routing, Work Center.</li>
        <li><strong>Transaction Data</strong> <em>(hàng ngày)</em>: SO, PO, GR, GI, MO, Invoice.</li>
        <li><strong>Material Master phức tạp nhất</strong> → chia <strong>Views</strong>: Basic (Kỹ thuật), Purchasing (MM), Sales (SD), MRP (PP), Accounting (FI – <em>Valuation Class</em>), Storage (WM).</li>
        <li><strong>Header vs Line Items:</strong> Header (số đơn, ngày, KH, tiền tệ) • Line Items (mã SP, SL, giá, Plant, ngày giao từng dòng).</li>
        <li><strong>Data Cleaning:</strong> Chống nguyên tắc <strong>GIGO</strong> trước khi Go-live.</li>
      </ul>
    </div>
    <div class="cs-card amber">
      <div class="cs-card-h">3. Quy Trình Mua Hàng (P2P) &amp; 3-Way Match</div>
      <ul>
        <li><strong>Chuỗi:</strong> <code>PR</code> → <code>RFQ/PO</code> → <strong><code>GR</code> (+Kho)</strong> → <strong><code>Invoice</code></strong> → <strong><code>Payment</code></strong>.</li>
        <li><strong>PR &amp; PO:</strong> KHÔNG đổi tồn kho thực, KHÔNG sinh bút toán FI.</li>
        <li><strong>3-Way Match:</strong> So khớp <strong>PO = GR = Vendor Invoice</strong> (SL &amp; đơn giá). Odoo: <code>Bill Control = Received quantities</code>.</li>
        <li><strong>Bút toán P2P (VN):</strong> GR/Hóa đơn NCC: <code>Nợ 152/156, 133 / Có 331</code> • Thanh toán: <code>Nợ 331 / Có 111/112</code>.</li>
        <li><strong>Backorder:</strong> Nhận/giao thiếu → tạo phiếu chờ phần còn lại.</li>
      </ul>
    </div>
    <div class="cs-card">
      <div class="cs-card-h">4. Bán Hàng (O2C) &amp; Sản Xuất (PP)</div>
      <ul>
        <li><strong>Chuỗi O2C:</strong> <code>Inquiry/Quotation</code> → <code>SO</code> (ATP &amp; tín dụng) → <code>Picking/Packing</code> → <strong><code>GI</code> (−Kho)</strong> → <strong><code>Billing</code></strong> → <strong><code>Payment</code></strong>.</li>
        <li><strong>Bút toán O2C (VN):</strong> GI (COGS): <code>Nợ 632 / Có 155/156</code> • Hóa đơn: <code>Nợ 131 / Có 511, 3331</code> • Thu tiền: <code>Nợ 111/112 / Có 131</code>.</li>
        <li><strong>Trả hàng (Odoo):</strong> <code>Return</code> (+Kho) + <code>Credit Note</code> (giảm 131/511).</li>
        <li><strong>MTS vs MTO/CTO:</strong> <code>MTS</code> (giao nhanh, tồn cao) vs <code>MTO/CTO</code> (nhận SO mới SX, ít tồn, lead time dài).</li>
        <li><strong>Giá thành SX:</strong> <strong>BOM</strong> (NVL × giá) + <strong>Routing/Work Center</strong> (giờ × đơn giá) = Tổng CP SX.</li>
      </ul>
    </div>
  </div>
  <div class="cs-card cs-full teal">
    <div class="cs-card-h">5. Bảng Đối Lập Chứng Từ Mua Hàng (P2P) ↔ Bán Hàng (O2C)</div>
    <table>
      <thead><tr><th>Bước</th><th>Mua hàng (Procure-to-Pay)</th><th>Bán hàng (Order-to-Cash)</th><th>Tác động Kho / Kế toán (FI)</th></tr></thead>
      <tbody>
        <tr><td>1. Nhu cầu</td><td>Purchase Requisition (PR)</td><td>Customer Inquiry</td><td>Không kho · Không FI</td></tr>
        <tr><td>2. Báo giá</td><td>RFQ / Vendor Quotation</td><td>Sales Quotation</td><td>Không kho · Không FI</td></tr>
        <tr><td>3. Đơn hàng</td><td><strong>Purchase Order (PO)</strong></td><td><strong>Sales Order (SO)</strong></td><td>Không kho · Không FI</td></tr>
        <tr><td>4. Giao nhận</td><td><strong>Goods Receipt (GR)</strong></td><td><strong>Goods Issue (GI) / Delivery</strong></td><td>+Kho (GR) / −Kho &amp; COGS 632 (GI)</td></tr>
        <tr><td>5. Hóa đơn</td><td>Vendor Invoice (AP – TK 331)</td><td>Customer Invoice (AR – TK 131)</td><td>Sinh công nợ, VAT, Doanh thu 511</td></tr>
        <tr><td>6. Thanh toán</td><td>Outgoing Payment (Chi tiền)</td><td>Incoming Payment (Thu tiền)</td><td>Giảm 331 / Giảm 131, đổi 111/112</td></tr>
      </tbody>
    </table>
  </div>
  <div class="cs-grid">
    <div class="cs-card amber">
      <div class="cs-card-h">6. Công Thức Tính Toán MPS / Tổng Hợp</div>
      <ul>
        <li><strong>Nhu cầu thực:</strong> <code>max(Dự báo, Đơn hàng đã có)</code>.</li>
        <li><strong>MPS:</strong> <code>max(0, Nhu cầu thực − Tồn kho đầu kỳ)</code>.</li>
        <li><strong>Tồn kho an toàn (SS):</strong> <code>% × Dự báo</code> (thường 20%).</li>
        <li><strong>Lượng cần SX:</strong> <code>max(0, Dự báo + SS − Tồn đầu kỳ)</code>.</li>
        <li><strong>ATP:</strong> <code>Available = Stock − Commit + Ordered</code>.</li>
      </ul>
    </div>
    <div class="cs-card red">
      <div class="cs-card-h">7. 4 Bẫy Trắc Nghiệm Kinh Điển (Mặt 1)</div>
      <ul>
        <li><strong>PO / SO không sinh bút toán FI</strong> và chưa tăng/giảm tồn thực tế!</li>
        <li><strong>3-Way Match</strong> = <code>PO + GR + Vendor Invoice</code> (KHÔNG phải PR!).</li>
        <li><strong>Open item</strong> = hóa đơn chưa trả; <strong>Cleared item</strong> = đã thanh toán.</li>
        <li><strong>1 Plant</strong> chỉ thuộc <strong>1 Company Code</strong> (nhưng 1 CC có nhiều Plant).</li>
      </ul>
    </div>
  </div>
  <div class="cs-card cs-full">
    <div class="cs-card-h">8. Quy Tắc Nợ / Có Siêu Tốc (16 Tài Khoản Vàng VN)</div>
    <p style="margin:2px 0;">
      <strong>Tài sản (1, 2) &amp; Chi phí (6, 8):</strong> <span style="color:#0f766e;font-weight:700;">Tăng NỢ · Giảm CÓ</span> &nbsp;|&nbsp;
      <strong>Nguồn vốn (3, 4) &amp; Doanh thu (5, 7):</strong> <span style="color:#b45309;font-weight:700;">Tăng CÓ · Giảm NỢ</span> &nbsp;<em>(riêng 214 Hao mòn TSCĐ ghi ngược)</em>.<br/>
      <code>111</code> Tiền mặt · <code>112</code> TGNH · <code>131</code> Phải thu KH (AR) · <code>133</code> VAT đầu vào · <code>152</code> NVL · <code>154</code> WIP · <code>155</code> Thành phẩm · <code>156</code> Hàng hóa · <code>331</code> Phải trả NCC (AP) · <code>3331</code> VAT đầu ra · <code>511</code> Doanh thu · <code>621/622/627</code> CP SX · <code>632</code> Giá vốn COGS.
    </p>
  </div>
</div>
"""

    m2 = f"""
<div class="cs-page">
  <div class="cs-banner teal">
    <h2>PHIẾU KIẾN THỨC IS336 — MẶT 2: KẾ TOÁN, ODOO 20, BPMN &amp; AI</h2>
    <div class="cs-note">In mặt sau tờ A4 Cheat Sheet · Đọc 10 phút trước khi vào phòng thi</div>
  </div>
  <div class="cs-grid">
    <div class="cs-card teal">
      <div class="cs-card-h">1. Định Giá Kho Odoo &amp; Tích Hợp FI</div>
      <ul>
        <li><strong>Sub-ledger ↔ GL:</strong> Sổ phụ KH/NCC đồng bộ tự động lên <strong>Reconciliation Account</strong> (<code>131 AR</code> / <code>331 AP</code>) trên Sổ cái GL.</li>
        <li><strong>BCTC:</strong> <strong>Bảng CĐKT</strong> (tại 1 thời điểm: TS = Nợ + VCSH) • <strong>Báo cáo KQHĐKD</strong> (trong 1 kỳ: DT − CP = LN).</li>
        <li><strong>3 Phương pháp Odoo Costing:</strong>
          <ul>
            <li><code>Standard Price</code>: Cố định cài tay (lệch thị trường).</li>
            <li><code>Average Price (AVCO)</code>: Bình quân liên hoàn (bị trễ giá).</li>
            <li><strong><code>FIFO</code>: Sát giá thị trường nhất khi giá biến động mạnh!</strong></li>
          </ul>
        </li>
        <li><strong>Odoo 20 <code>Perpetual (at invoicing)</code>:</strong> Tự ghi COGS khi xác nhận hóa đơn bán.</li>
      </ul>
    </div>
    <div class="cs-card">
      <div class="cs-card-h">2. Triển Khai ERP, Cloud vs On-Premise &amp; CSFs</div>
      <ul>
        <li><strong>CSF #1 (Quan trọng nhất):</strong> <strong>Sự ủng hộ của Ban Lãnh đạo cấp cao</strong> (ngân sách, phân xử xung đột, dẫn dắt Change Management).</li>
        <li><strong>CSFs khác:</strong> Quản trị thay đổi, Đào tạo người dùng, Data Cleaning, BPR &amp; hạn chế tùy biến quá mức.</li>
        <li><strong>Cloud ERP (Odoo Online) cho SME:</strong> Vốn đầu tư ban đầu thấp (<strong>OPEX</strong>), triển khai nhanh, không cần đội IT quản server, tự nâng cấp → <strong>tối ưu cho SME</strong>.</li>
        <li><em>Nhược điểm Cloud:</em> Hạn chế tùy biến sâu, phụ thuộc Internet/NCC.</li>
        <li><strong>SAP S/4HANA:</strong> <code>Business Partner (BP)</code> hợp nhất KH &amp; NCC.</li>
      </ul>
    </div>
    <div class="cs-card amber">
      <div class="cs-card-h">3. Odoo 20 Thực Chiến &amp; Barcode vs RFID</div>
      <ul>
        <li><strong>MTO:</strong> Route <code>Manufacture + Replenish on Order</code> (SO tự sinh MO).</li>
        <li><strong>Reordering Rule (Min/Max):</strong> Dự báo &lt; Min → tự tạo RFQ bù tới Max.</li>
        <li><strong>Scrap:</strong> Ghi nhận NVL hỏng trong MO để tồn kho khớp thực tế.</li>
        <li><strong>Automation:</strong> <code>Automation Rules</code> + <code>Webhook</code> → <code>n8n</code> → Telegram/AI.</li>
        <li><strong>Odoo 20 <code>JSON-2 API</code>:</strong> <code>POST /json/2/&lt;model&gt;/&lt;method&gt;</code>, header <code>Authorization: bearer &lt;API key&gt;</code>.</li>
        <li><strong>Barcode vs RFID:</strong> <em>Barcode</em> (rẻ, quét từng mã cần nhìn thẳng) vs <strong><em>RFID</em></strong> (đọc nhiều thẻ từ xa bằng sóng vô tuyến, đọc/ghi cập nhật, giá cao hơn).</li>
      </ul>
    </div>
    <div class="cs-card">
      <div class="cs-card-h">4. Ký Hiệu Vẽ Tay BPMN Chuẩn Ăn Điểm</div>
      <ul>
        <li><strong>Hình tròn (Event):</strong> Mảnh = <code>Start</code> · Đôi = <code>Intermediate</code> · Đậm = <code>End</code>.</li>
        <li><strong>Hình chữ nhật bo góc (Task):</strong> Đặt tên <strong>[Động từ + Danh từ]</strong>.</li>
        <li><strong>Hình thoi (3 Cổng Gateway BẮT BUỘC):</strong>
          <ul>
            <li><strong><code>XOR (×)</code></strong>: Loại trừ — đi <strong>đúng 1 nhánh</strong>.</li>
            <li><strong><code>OR (O)</code></strong>: Bao gồm — đi <strong>1, nhiều hoặc tất cả</strong> nhánh.</li>
            <li><strong><code>AND (+)</code></strong>: Song song — làm <strong>đồng thời &amp; gộp chờ đủ</strong>.</li>
          </ul>
        </li>
        <li><strong>Pool / Swimlanes:</strong> Chia làn phòng ban (KH, Sales, Kho, FI).</li>
        <li><strong>Mũi tên:</strong> Nét liền (nội bộ) · <strong>Nét đứt</strong> (giữa 2 Pool).</li>
      </ul>
    </div>
  </div>
  <div class="cs-card cs-full teal">
    <div class="cs-card-h">5. Vũ Khí Tối Thượng Câu Cuối Về AI / Big Data (Artificial_Intelligence_in_ERP.pdf)</div>
    <table>
      <thead><tr><th style="width:27%">Phân loại AI &amp; Machine Learning</th><th style="width:41%">Khung 5 Bước Viết Mọi Câu Tự Luận AI</th><th style="width:32%">Số liệu &amp; Ý tưởng tủ nhớ ngay</th></tr></thead>
      <tbody>
        <tr>
          <td>
            <strong>4 loại AI:</strong> Reactive · <strong>Limited Memory (ERP dùng loại này)</strong> · Theory of Mind · Self-Aware.<br/>
            <strong>3 nhánh ML:</strong><br/>
            • <em>Supervised:</em> có nhãn (dự báo, Lead Scoring).<br/>
            • <em>Unsupervised:</em> không nhãn (gom cụm, Anomaly).<br/>
            • <em>Reinforcement:</em> thử–sai–thưởng (giá động, robot).
          </td>
          <td>
            <strong>(1) Pain point:</strong> Silo, tồn ảo, nơi thừa nơi thiếu, dự báo cảm tính.<br/>
            <strong>(2) Dữ liệu đầu vào ERP:</strong> Chỉ đích danh <code>SO</code>, <code>PO/GR</code>, <code>Inventory</code>, <code>QM</code>, <code>Invoice</code>, <code>CRM 360°</code>, <code>Work Center</code>.<br/>
            <strong>(3) Kỹ thuật AI/ML:</strong> Time-series / Anomaly Detection / NLP Chatbot / Lead Scoring.<br/>
            <strong>(4) Đầu ra &amp; KPI:</strong> Giảm tồn dư, giảm đứt hàng, nhanh báo cáo.<br/>
            <strong>(5) Điều kiện &amp; rủi ro:</strong> <strong>Data Cleaning (chống GIGO)</strong>, bảo mật API/phân quyền, ROI &amp; Change Management.
          </td>
          <td>
            • <strong>Tồn kho = 50–80% TS ngắn hạn</strong>.<br/>
            • <strong>HBR (AI Sales):</strong> +&gt;50% lead, −40–60% chi phí, −60–70% giờ gọi.<br/>
            • <strong>SAP Analytics Cloud:</strong> Time-series đạt <strong>MAPE = 1.94%</strong>.<br/>
            • <strong>Chatbot NLP:</strong> Giảm <em>learning curve</em>.<br/>
            • <strong>RetailMart:</strong> Điều chuyển kho + Chatbot CRM + Anomaly Detection.<br/>
            • <strong>SCM:</strong> Demand Forecasting + Supplier Risk Scoring + Predictive Maintenance.
          </td>
        </tr>
      </tbody>
    </table>
  </div>
  <div class="cs-card cs-full amber">
    <div class="cs-card-h">6. Quy Trình Phân Tích Dự Đoán (Predictive Analytics Pipeline — 5 Bước)</div>
    <p style="margin:2px 0;">
      <strong>B1:</strong> Xác định bài toán &amp; nguồn dữ liệu ERP/CRM (thêm dữ liệu ngoài nếu thiếu) →
      <strong>B2:</strong> Thu thập &amp; làm sạch dữ liệu (xóa trùng, xử lý thiếu) →
      <strong>B3:</strong> Tổng hợp &amp; lưu CSDL tập trung →
      <strong>B4:</strong> Huấn luyện mô hình ML (VD: Time-series <em>Date + Sales</em>) &amp; xuất báo cáo nâng cao →
      <strong>B5:</strong> Ra quyết định kinh doanh &amp; liên tục cập nhật mô hình.
    </p>
  </div>
  <div class="cs-card cs-full red">
    <div class="cs-card-h">7. Top 6 Bẫy Đề Thi Mất Điểm Oan (Đọc Lại 2 Phút Cuối Giờ!)</div>
    <p style="margin:2px 0;">
      <strong>1.</strong> Đề hỏi <em>"Nợ phải trả"</em> ≠ <em>"Chi phí (Expenses)"</em>! &nbsp;|&nbsp;
      <strong>2.</strong> Quên vẽ mũi tên <strong>nét đứt</strong> khi giao tiếp Khách hàng/NCC trong BPMN! &nbsp;|&nbsp;
      <strong>3.</strong> Nhầm <strong><code>OR (O)</code></strong> với <strong><code>XOR (×)</code></strong> hoặc quên cổng gộp <code>AND (+)</code>! &nbsp;|&nbsp;
      <strong>4.</strong> Chốt <code>Standard Price</code> hoặc <code>AVCO</code> khi đề hỏi <em>"sát thực tế nhất lúc giá biến động mạnh"</em> → PHẢI LÀ <strong><code>FIFO</code></strong>! &nbsp;|&nbsp;
      <strong>5.</strong> Quên chốt <strong>Data Cleaning (chống GIGO)</strong> ở cuối câu AI! &nbsp;|&nbsp;
      <strong>6.</strong> Không đọc chữ <strong>KHÔNG / SAI / NGOẠI LỆ</strong> trong câu trắc nghiệm!
    </p>
  </div>
  <div class="cs-card cs-full" style="background:#f8fafc;">
    <div class="cs-card-h">8. Phân Bổ Thời Gian Phòng Thi 75 Phút (Đề Đóng)</div>
    <p style="margin:2px 0;">
      ☐ <strong>00–35':</strong> Giải nhanh ~35 câu Trắc nghiệm (<strong>7,0đ</strong>) — câu khó đánh dấu sao bỏ qua làm sau. &nbsp;•&nbsp;
      ☐ <strong>35–68':</strong> Tự luận &amp; Case Study (<strong>3,0đ</strong>) — gạch ý rõ ràng + vẽ BPMN chuẩn Pool/Lane/3 cổng + Khung 5 bước câu AI. &nbsp;•&nbsp;
      ☐ <strong>68–75':</strong> Rà câu đánh dấu sao, kiểm tra TK <code>131/331</code>, <code>632/511</code>, <code>FIFO</code> và nhãn nhánh BPMN trước khi nộp!
    </p>
  </div>
</div>
"""
    return m1 + m2


def build_part1() -> str:
    # Extract clean markdown sections
    m1_html = bp.md_to_html(bp.read_md(r"01_TONG_HOP_5_MANG_DE_CUONG\01_Nen_tang_va_Kien_truc_ERP.md"), "01_Nen_tang_va_Kien_truc_ERP.md")
    m2_html = bp.md_to_html(bp.read_md(r"01_TONG_HOP_5_MANG_DE_CUONG\02_Du_lieu_trong_ERP.md"), "02_Du_lieu_trong_ERP.md")
    m3_html = bp.md_to_html(bp.read_md(r"01_TONG_HOP_5_MANG_DE_CUONG\03_Quy_trinh_Nghiep_vu_Tich_hop.md"), "03_Quy_trinh_Nghiep_vu_Tich_hop.md")
    m4_html = bp.md_to_html(bp.read_md(r"01_TONG_HOP_5_MANG_DE_CUONG\04_Tai_chinh_Ke_toan_va_Kho_Odoo.md"), "04_Tai_chinh_Ke_toan_va_Kho_Odoo.md")
    dk_html = bp.md_to_html(bp.read_md(r"02_CHUYEN_SAU_TU_LUAN_VA_DINH_KHOAN\02_Cam_nang_Dinh_khoan_va_COGS.md"), "02_Cam_nang_Dinh_khoan_va_COGS.md")
    m5_html = bp.md_to_html(bp.read_md(r"01_TONG_HOP_5_MANG_DE_CUONG\05_Trien_khai_BPMN_va_CaseStudy_AI.md"), "05_Trien_khai_BPMN_va_CaseStudy_AI.md")

    return f"""
<div class="part-banner">
  {marker("P1")}
  <div class="kicker">PHẦN 1 · KIẾN THỨC TRỌNG TÂM CUỐI KỲ</div>
  <h1>Hệ Thống Kiến Thức Thi IS336 — Từ Gốc Đến Thành Thạo</h1>
  <p>Chiến lược &amp; quy ước chấm điểm · 5 Mảng Đề cương · Định khoản VN &amp; COGS · Bảng bẫy kinh điển · Phiếu Cheat Sheet 1 tờ A4 (2 mặt)</p>
</div>

{marker("S10")}
<h1 class="sec-h1">1.0. Chiến lược ôn thi &amp; quy ước chấm điểm (Thầy Văn Đức Sơn Hà)</h1>
<p>Tổng hợp từ Đề cương ôn tập cuối kỳ, 17 bài tập Moodle IS336.R12, Đồ án Odoo 20, tài liệu <em>Artificial_Intelligence_in_ERP.pdf</em> và 2 đề thi thật UIT (2020–2022).</p>
<table>
  <thead><tr><th style="width:24%">Phần / Tài liệu</th><th style="width:20%">Trắc nghiệm</th><th style="width:20%">Tự luận &amp; Thực hành</th><th style="width:36%">Ghi chú cấu trúc &amp; Trọng tâm</th></tr></thead>
  <tbody>
    <tr><td><strong>Đề cuối kỳ chính thức</strong></td><td>~35 câu (<strong>7,0đ</strong>)</td><td>Case / TL (<strong>3,0đ</strong>)</td><td>75 phút, <strong>không sử dụng tài liệu</strong>, bám 5 mảng đề cương.</td></tr>
    <tr><td><strong>Đề thật 01 (ERP_de1)</strong></td><td>20 câu (1 câu hình)</td><td>MPS + Bảng đối lập</td><td>Kiểm tra lõi ERP, Master/Transaction, AR/AP, tính MPS kem &amp; ĐT.</td></tr>
    <tr><td><strong>Đề thật 02 (IS336 Mã 132)</strong></td><td>40 câu (lọc 17 mới)</td><td>Tự luận mở</td><td>Tập trung SCM/CRM, MRP run, P2P/O2C, công nghệ mới.</td></tr>
    <tr><td><strong>Tín hiệu Moodle 2026</strong></td><td>Odoo 20 &amp; AI/BPMN</td><td>RetailMart + Câu AI</td><td>Bài tập BPMN 1 (3 cổng), BPMN 2 (RetailMart), Barcode, API, AI PDF.</td></tr>
  </tbody>
</table>

<div class="callout-amber">
  <div class="callout-title">6 QUY TẮC ĂN TRỌN ĐIỂM PHÒNG THI ĐỀ ĐÓNG (BẮT BUỘC GHI NHỚ)</div>
  <ol>
    <li><strong>Học theo sơ đồ luồng + từ khóa tiếng Anh:</strong> Đề thi hay xen thuật ngữ (<em>Master Data, 3-Way Match, ATP, Reconciliation Account, BOM, Routing, FIFO</em>) — nhớ song ngữ để đọc phát trúng ngay.</li>
    <li><strong>Phân biệt rạch ròi chứng từ nào tác động Kho / FI:</strong> PR, PO, Inquiry, Quotation, SO <em>chưa đổi tồn thực &amp; chưa sinh bút toán</em>; chỉ <strong>GR, GI, Billing/Invoice, Payment</strong> mới chạm Kho/FI.</li>
    <li><strong>Định khoản nhớ 1 trục duy nhất:</strong> Tài sản (1,2) &amp; Chi phí (6,8) tăng Nợ; Nguồn vốn (3,4) &amp; Doanh thu (5,7) tăng Có. Bán hàng luôn tách <strong>2 bút toán đôi</strong> (Giá vốn <code>632/155</code> + Doanh thu <code>131/511,3331</code>).</li>
    <li><strong>Vẽ BPMN luôn đủ Pool/Swimlanes + 3 cổng + mũi tên nét đứt:</strong> Đặt tên Task dạng <em>[Động từ + Danh từ]</em>, ghi rõ nhãn trên nhánh rẽ <code>XOR (×)</code>, <code>OR (O)</code>, <code>AND (+)</code>.</li>
    <li><strong>Câu tự luận AI luôn áp Khung 5 bước:</strong> <em>Pain point → Dữ liệu đầu vào ERP → Kỹ thuật AI/ML → Đầu ra &amp; KPI → Data Cleaning (chống GIGO) &amp; Rủi ro</em>.</li>
    <li><strong>Tự kiểm bằng phép bảo toàn số học:</strong> Với định giá kho AVCO/FIFO: <em>Tồn đầu + Nhập = COGS + Tồn cuối</em>; với MPS: <em>Tồn cuối = Tồn đầu + SX − Nhu cầu</em>.</li>
  </ol>
</div>

<div class="page-break"></div>
{marker("S11")}
<div class="md-body">{m1_html}</div>

<div class="page-break"></div>
{marker("S12")}
<div class="md-body">{m2_html}</div>

<div class="page-break"></div>
{marker("S13")}
<div class="md-body">{m3_html}</div>

<div class="page-break"></div>
{marker("S14")}
<div class="md-body">{m4_html}</div>
<hr/>
<div class="md-body">{dk_html}</div>

<div class="page-break"></div>
{marker("S15")}
<div class="md-body">{m5_html}</div>

{marker("S16")}
<h1 class="sec-h1">1.6. Bảng cảnh báo các lỗi sai &amp; bẫy kinh điển trong đề ERP</h1>
<p>Các mục dưới đây đã được đối chiếu chéo từ 2 đề thi thật UIT, slide bài giảng, quiz sinh viên và đồ án Odoo 20 — <strong>TUYỆT ĐỐI KHÔNG chọn theo thói quen cảm tính:</strong></p>
<table>
  <thead><tr><th style="width:24%">Chủ đề / Nguồn bẫy</th><th style="width:36%">Cách nghĩ sai rất dễ mắc</th><th style="width:40%">Kết quả ĐÚNG sau đối chiếu</th></tr></thead>
  <tbody>
    <tr><td><strong>Tác động PO / SO</strong></td><td>Nghĩ tạo PO tăng tồn kho, tạo SO ghi doanh thu.</td><td>PO/SO chỉ là cam kết. Phải tới <strong>GR / GI / Invoice</strong> mới tác động Kho &amp; FI.</td></tr>
    <tr><td><strong>Thành phần 3-Way Match</strong></td><td>Nhầm thành <code>PR + PO + Invoice</code>.</td><td>Đúng là <strong><code>PO + GR + Vendor Invoice</code></strong> (Đặt – Thực nhận – Đòi tiền).</td></tr>
    <tr><td><strong>Đề 01 (2020-2021) – C19</strong></td><td>Nhầm <em>"khoản nợ người khác"</em> là Chi phí.</td><td>Đó là <strong>Nợ phải trả (Liabilities)</strong>, không phải Chi phí (Expenses).</td></tr>
    <tr><td><strong>Quiz SV – Câu Quotation</strong></td><td>Tài liệu SV ghi <em>"báo giá lập khi KH đã đồng ý mua"</em>.</td><td><strong>SAI!</strong> Báo giá gửi TRƯỚC; KH đồng ý mới tạo Sales Order.</td></tr>
    <tr><td><strong>Quiz SV – Câu ATP &amp; Invoice</strong></td><td>Nhầm lập A/R Invoice làm giảm tồn kho vật lý.</td><td>Tồn vật lý đã trừ ở bước <strong>Delivery / Goods Issue</strong> trước đó.</td></tr>
    <tr><td><strong>Odoo Costing biến động mạnh</strong></td><td>Chọn <code>AVCO</code> hoặc <code>Standard Price</code>.</td><td><strong><code>FIFO</code></strong> phản ánh giá trị tồn kho cuối kỳ sát giá thị trường hiện tại nhất!</td></tr>
    <tr><td><strong>Giải thích bị cố định chữ A/B/D</strong></td><td>Học vẹt chữ cái đáp án khi thi đảo đề.</td><td>Luôn nhớ theo <strong>nội dung chuỗi chứng từ</strong> (PR→PO→GR→Inv→Pay là P2P).</td></tr>
    <tr><td><strong>Cổng BPMN OR vs XOR</strong></td><td>Dùng hình thoi dấu <code>X</code> cho tùy chọn <em>"SMS và/hoặc Email"</em>.</td><td>Chọn nhiều nhánh phải dùng <strong>Inclusive <code>OR (O)</code></strong>; chỉ 1 nhánh mới dùng <code>XOR (×)</code>.</td></tr>
    <tr><td><strong>Câu tự luận AI chung chung</strong></td><td>Chỉ viết <em>"dùng AI để tăng doanh thu cho công ty"</em>.</td><td>Bắt buộc nêu <strong>dữ liệu ERP cụ thể + kỹ thuật ML + KPI + Data Cleaning/GIGO</strong>.</td></tr>
    <tr><td><strong>Phân cấp Plant – Company Code</strong></td><td>Nghĩ 1 nhà máy (Plant) có thể thuộc 2 Company Code.</td><td><strong>LUẬT CỨNG SAP:</strong> 1 Plant CHỈ thuộc <strong>duy nhất 1 Company Code</strong>.</td></tr>
  </tbody>
</table>

{build_cheatsheet_2pages()}
"""


def render_essay_cards_from_md() -> str:
    txt = bp.read_md(r"02_CHUYEN_SAU_TU_LUAN_VA_DINH_KHOAN\01_Giai_Chi_Tiet_20_Cau_Tu_Luan_Thay.md")
    # Split by ### Câu X: ...
    sections = re.split(r"(?=^### Câu \d+:)", txt, flags=re.M)
    cards = []
    cur_group = "Nhóm 1"
    group_map = [
        (1, 4, "Nhóm 1 · Tổng quan"),
        (5, 8, "Nhóm 2 · Dữ liệu ERP"),
        (9, 13, "Nhóm 3 · Quy trình"),
        (14, 16, "Nhóm 4 · Tài chính & Kho"),
        (17, 20, "Nhóm 5 · BPMN & AI"),
    ]
    for sec in sections:
        m = re.match(r"^### Câu (\d+):\s*(.+?)\n(.*)", sec, flags=re.S)
        if not m:
            continue
        qnum = int(m.group(1))
        qtitle = m.group(2).strip()
        body_md = m.group(3).strip()
        # Strip trailing group headings or "Bước tiếp theo" callout attached at end of Câu 4/8/13/16/20
        body_md = re.split(r"\n---\s*\n|\n## NHÓM ", body_md)[0].strip()
        grp_label = next((lbl for a, b, lbl in group_map if a <= qnum <= b), "Đề cương")
        body_html = bp.md_to_html(body_md, "")
        cards.append(f"""
<div class="qa-card">
  <div class="qa-card-head">
    <div class="qa-card-title">Câu {qnum}/20 — Trọng tâm Đề cương chính thức</div>
    <span class="qa-pill">{html.escape(grp_label)}</span>
  </div>
  <div class="qa-card-body">
    <div class="qa-prompt"><strong>Đề bài:</strong> {bp.format_inline(qtitle)}</div>
    <div class="qa-ans-label">Lời giải chuẩn &amp; Ý chốt điểm</div>
    <div class="md-body">{body_html}</div>
  </div>
</div>
""")
    return "\n".join(cards)


def build_part2() -> str:
    cards_html = render_essay_cards_from_md()
    cs_html = bp.md_to_html(bp.read_md(r"02_CHUYEN_SAU_TU_LUAN_VA_DINH_KHOAN\03_Luyen_Case_Study_va_Ve_BPMN.md"), "03_Luyen_Case_Study_va_Ve_BPMN.md")
    return f"""
<div class="page-break"></div>
<div class="part-banner">
  {marker("P2")}
  <div class="kicker">PHẦN 2 · TỰ LUẬN ĐỀ CƯƠNG &amp; KỸ NĂNG THỰC HÀNH</div>
  <h1>Bộ 20 Câu Tự Luận Thầy Giao &amp; Case Study BPMN</h1>
  <p>Biên soạn đầy đủ 5 nhóm câu tự luận chính thức của thầy (cập nhật cổng OR &amp; AI/ML) · 3 Case Study mẫu kèm sơ đồ Swimlanes SVG chuẩn</p>
</div>

<div class="callout-teal">
  <div class="callout-title">Cách ôn nhanh Phần 2 để ăn trọn 3,0 điểm tự luận</div>
  Che phần <em>Lời giải chuẩn</em> dưới mỗi câu, tự nhẩm 3 ý gạch đầu dòng chính trước khi xem đáp án. Các câu <strong>xác suất ra cao nhất</strong>: <strong>Câu 1</strong> (Silos), <strong>Câu 6–7</strong> (SAP Org &amp; Material Master Views), <strong>Câu 10</strong> (3-Way Match), <strong>Câu 12</strong> (BOM + Routing), <strong>Câu 15</strong> (FIFO Odoo), <strong>Câu 17</strong> (BPMN 3 cổng), <strong>Câu 18</strong> (Cloud vs On-Premise SME), <strong>Câu 19</strong> (AI SCM), <strong>Câu 20</strong> (Data Cleaning).
</div>

{marker("S21")}
<h1 class="sec-h1">2.1. Giải chi tiết 20 câu tự luận trọng tâm của thầy (Nhóm 1 → Nhóm 5)</h1>
{cards_html}

<div class="page-break"></div>
{marker("S22")}
<div class="md-body">{cs_html}</div>
"""


def render_ans_table(items, start_num=1, per_row=7):
    letters = ["A", "B", "C", "D"]
    rows = []
    for i in range(0, len(items), per_row):
        chunk = items[i:i + per_row]
        ths = "".join(f"<th>{start_num + i + k}</th>" for k in range(len(chunk)))
        tds = "".join(f"<td>{letters[q['answer']]}</td>" for q in chunk)
        rows.append(f"<tr>{ths}</tr><tr>{tds}</tr>")
    return f'<table class="ans-table">{"".join(rows)}</table>'


def render_exam_mcq_with_dots(items, start_num=1, pts="0,2đ", dot_class="dot-sm"):
    letters = ["A", "B", "C", "D"]
    out = []
    for i, q in enumerate(items, start=start_num):
        is_long = any(len(o) > 46 for o in q["options"])
        ocls = "exam-opts long" if is_long else "exam-opts"
        opts = "".join(f"<div><strong>{letters[k]}.</strong> {html.escape(o)}</div>" for k, o in enumerate(q["options"]))
        out.append(f"""
<div class="exam-q">
  <div class="exam-q-head">Câu {i}. {html.escape(q["question"])} <span class="pts-tag">{pts}</span></div>
  <div class="{ocls}">{opts}</div>
  <div class="dot-box {dot_class}"><span class="dot-label">Ghi chú / Lý do chọn — Câu {i}</span></div>
</div>
""")
    return "\n".join(out)


def render_solutions_list(items, start_num=1):
    letters = ["A", "B", "C", "D"]
    out = []
    for i, q in enumerate(items, start=start_num):
        ans_letter = letters[q["answer"]]
        ans_text = q["options"][q["answer"]]
        exp = q.get("explanation", "")
        out.append(f"""
<div class="sol-item">
  <strong class="sh">Câu {i} → {ans_letter} ({html.escape(ans_text)})</strong><br/>
  {html.escape(exp)}
</div>
""")
    return "\n".join(out)


def build_part3() -> str:
    data = json.load(open(os.path.join(BASE_DIR, r"03_WEB_QUIZ_ON_TAP\data\questions.json"), encoding="utf-8"))
    qs = data["questions"]

    de1_mcqs = [q for q in qs if q.get("examRef", "").startswith("Đề 01 (2020-2021)")]
    de2_mcqs = [q for q in qs if q.get("examRef", "").startswith("IS336 Mã 132")]
    dc_mcqs = sorted([q for q in qs if q["id"].startswith("DC-")], key=lambda x: int(x["id"].split("-")[1]))

    # Natural sort for exam 1 and 2 by câu number
    def cau_num(q):
        m = re.search(r"Câu\s*(\d+)", q.get("examRef", ""))
        return int(m.group(1)) if m else 999
    de1_mcqs.sort(key=cau_num)
    de2_mcqs.sort(key=cau_num)

    # Compact DC 65 questions
    letters = ["A", "B", "C", "D"]
    dc_rows = []
    for i, q in enumerate(dc_mcqs, start=1):
        is_long = any(len(o) > 48 for o in q["options"])
        ocls = "dc-opts long" if is_long else "dc-opts"
        opts = "".join(f"<div>○ <strong>{letters[k]}.</strong> {html.escape(o)}</div>" for k, o in enumerate(q["options"]))
        dc_rows.append(
            f'<div class="dc-item">'
            f'<div class="qline"><span class="dc-ref">{html.escape(q["id"])}</span>Câu {i}: {html.escape(q["question"])}</div>'
            f'<div class="{ocls}">{opts}</div>'
            f'</div>'
        )
    dc_exp_rows = []
    for i, q in enumerate(dc_mcqs, start=1):
        exp = q.get("explanation", "")
        if exp:
            dc_exp_rows.append(
                f'<div class="sol-item"><strong class="sh">Câu {i} ({html.escape(q["id"])}) → {letters[q["answer"]]}:</strong> {html.escape(exp)}</div>'
            )

    # Appendix: 6 Predicted Final Essays (from 05_Du_Doan_De_Tu_Luan_Cuoi_Ky_Va_Giai_Chi_Tiet_AI.md)
    pred_html = bp.md_to_html(
        bp.read_md(r"02_CHUYEN_SAU_TU_LUAN_VA_DINH_KHOAN\05_Du_Doan_De_Tu_Luan_Cuoi_Ky_Va_Giai_Chi_Tiet_AI.md"),
        "05_Du_Doan_De_Tu_Luan_Cuoi_Ky_Va_Giai_Chi_Tiet_AI.md",
    )

    return f"""
<div class="page-break"></div>
<div class="part-banner">
  {marker("P3")}
  <div class="kicker">PHẦN 3 · BỘ ĐỀ THI THỰC CHIẾN &amp; PHỤ LỤC DỰ ĐOÁN AI</div>
  <h1>Lộ Trình 6 Ngày, Đề Thật UIT &amp; 6 Đề Dự Đoán Cuối Kỳ</h1>
  <p>Ô nháp chấm bi đủ chỗ ghi bài · Bảng đáp án nền navy ngắt trang riêng · Kèm khung vẽ tay BPMN &amp; lời giải mẫu AI 10/10</p>
</div>

{marker("S30")}
<h1 class="sec-h1">Lộ trình ôn thi 6 ngày &amp; Bảng theo dõi điểm tự chấm</h1>
<p>In trang này để đánh dấu tiến độ và ghi điểm từng lần làm bài (không tài liệu, bấm giờ 75 phút). Nếu gấp dưới 4 ngày, gộp Ngày 1+2 và tập trung tuyệt đối vào <strong>Đề 1, Đề 2, 65 câu Trọng tâm &amp; Phụ lục Dự đoán AI</strong>.</p>

<h2 class="sub-bar">1. Lịch ôn thi chuẩn 6 ngày</h2>
<table>
  <thead><tr><th style="width:12%">Ngày</th><th style="width:43%">Nội dung trọng tâm</th><th style="width:37%">Mục tiêu đạt được</th><th style="width:8%;text-align:center;">Xong</th></tr></thead>
  <tbody>
    <tr><td><strong>Ngày 1</strong></td><td>Mảng 1 &amp; 2 (Phần 1.1–1.2) + Tự luận Câu 1–8 (Phần 2.1).</td><td>Thuộc phân cấp SAP, 3 loại dữ liệu, Material Master Views.</td><td class="check-box-cell">☐</td></tr>
    <tr><td><strong>Ngày 2</strong></td><td>Mảng 3 P2P / O2C / PP (Phần 1.3) + Tự luận Câu 9–13.</td><td>Phân biệt đúng chứng từ tác động Kho / FI &amp; 3-Way Match.</td><td class="check-box-cell">☐</td></tr>
    <tr><td><strong>Ngày 3</strong></td><td>Mảng 4 Định khoản &amp; COGS (Phần 1.4) + Tự luận Câu 14–16.</td><td>Tự viết không nhìn 10 mẫu bút toán &amp; bài FIFO/AVCO.</td><td class="check-box-cell">☐</td></tr>
    <tr><td><strong>Ngày 4</strong></td><td>Mảng 5 BPMN 3 cổng, Odoo 20 &amp; AI (Phần 1.5) + Câu 17–20.</td><td>Vẽ tay trơn tru BPMN đủ XOR/OR/AND &amp; thuộc Khung 5 bước AI.</td><td class="check-box-cell">☐</td></tr>
    <tr><td><strong>Ngày 5</strong></td><td>Bấm giờ làm <strong>Đề 1, Đề 2 &amp; Đề 3 (65 câu)</strong> tại Phần 3.</td><td>Đạt ≥ 90% trắc nghiệm &amp; giải chuẩn MPS Kem/Điện thoại.</td><td class="check-box-cell">☐</td></tr>
    <tr><td><strong>Ngày 6</strong></td><td>Tự viết <strong>RetailMart + Câu cuối AI</strong> (Phụ lục) &amp; đọc Cheat Sheet.</td><td>Quét sạch Sổ tay câu sai trên Web Quiz, tự tin 10/10!</td><td class="check-box-cell">☐</td></tr>
  </tbody>
</table>

<h2 class="sub-bar">2. Bảng theo dõi điểm tự chấm</h2>
<table class="write-table">
  <thead><tr><th style="width:28%">Đề / Lần thi thử</th><th style="width:12%">Ngày làm</th><th style="width:11%">TN /7,0</th><th style="width:11%">TL /3,0</th><th style="width:10%">Tổng</th><th style="width:28%">Lỗi sai / Mảng cần ôn lại</th></tr></thead>
  <tbody>
    <tr><td><strong>Đề 1 — Đề thật UIT 01</strong></td><td></td><td></td><td></td><td></td><td></td></tr>
    <tr><td><strong>Đề 2 — IS336 Mã 132</strong></td><td></td><td></td><td></td><td></td><td></td></tr>
    <tr><td><strong>Đề 3 — 65 câu Trọng tâm &amp; AI</strong></td><td></td><td></td><td></td><td></td><td></td></tr>
    <tr><td><strong>Web Quiz 35 câu — Lần #1</strong></td><td></td><td></td><td></td><td></td><td></td></tr>
    <tr><td><strong>Web Quiz 35 câu — Lần #2</strong></td><td></td><td></td><td></td><td></td><td></td></tr>
  </tbody>
</table>

<div class="callout-teal">
  <div class="callout-title">MẸO PHÂN BỔ THỜI GIAN TRONG PHÒNG THI (75 PHÚT — ĐÓNG TÀI LIỆU)</div>
  <strong>(1) 00–35' đầu:</strong> Quét nhanh ~35 câu Trắc nghiệm (7,0đ) — câu chắc khoanh ngay, câu dài/bẫy đánh sao bỏ qua quay lại sau. &nbsp;
  <strong>(2) 35–68':</strong> Giải Tự luận &amp; Case Study (3,0đ) — vẽ khung Swimlanes BPMN rõ ràng (đủ 3 cổng + nét đứt) và dùng Khung 5 bước cho câu AI. &nbsp;
  <strong>(3) 68–75':</strong> Rà lại câu đánh sao, đối chiếu TK <code>131/331</code>, <code>632/511</code>, <code>FIFO</code> và nhãn các nhánh rẽ BPMN.
</div>

<div class="page-break"></div>
{marker("S31")}
<div class="exam-header-box">
  <div class="exam-header-top">
    <div class="exam-title">ĐỀ 1: ĐỀ THI THẬT UIT 01 — ERP_DE1.PDF</div>
    <span class="priority-badge">ƯU TIÊN #1 · ĐỀ THẬT</span>
  </div>
  <div class="exam-meta"><strong>Nguồn:</strong> HK1 2020–2021 (đã bỏ Q15 phụ thuộc ảnh) &nbsp;|&nbsp; <strong>Cấu trúc:</strong> {len(de1_mcqs)} câu TN + 2 bài tính MPS/Tổng hợp + Bảng chứng từ đối lập &nbsp;|&nbsp; <strong>Gợi ý:</strong> 45 phút · Không tài liệu</div>
</div>
<div class="exam-part-bar">PHẦN I — TRẮC NGHIỆM ({len(de1_mcqs)} CÂU)</div>
{render_exam_mcq_with_dots(de1_mcqs, 1, "0,2đ", "dot-sm")}

<div class="exam-part-bar">PHẦN II — BÀI TẬP TỰ LUẬN &amp; TÍNH TOÁN (TRÍCH ERP_DE1.PDF)</div>
<div class="exam-q">
  <div class="exam-q-head">Bài A — Lập Kế hoạch sản xuất kem (MPS) <span class="pts-tag">Tự luận</span></div>
  <p style="margin:2px 0 4px;font-size:8.3pt;">Cho bảng số liệu (đơn vị: thùng). Tồn kho đầu T1 = <strong>10</strong>. Hãy tính tồn kho cuối và kế hoạch sản xuất (MPS) cho T1, T2, T3:</p>
  <table>
    <thead><tr><th>Chỉ tiêu</th><th style="text-align:center;">T1</th><th style="text-align:center;">T2</th><th style="text-align:center;">T3</th></tr></thead>
    <tbody>
      <tr><td>Dự báo (Forecast)</td><td style="text-align:center;">15</td><td style="text-align:center;">10</td><td style="text-align:center;">13</td></tr>
      <tr><td>Đơn hàng đã có (Orders)</td><td style="text-align:center;">5</td><td style="text-align:center;">0</td><td style="text-align:center;">1</td></tr>
      <tr><td>Tồn kho đầu kỳ</td><td style="text-align:center;"><strong>10</strong></td><td></td><td></td></tr>
      <tr><td>Kế hoạch SX (MPS)</td><td></td><td></td><td></td></tr>
    </tbody>
  </table>
  <div class="dot-box dot-md"><span class="dot-label">Trình bày công thức &amp; lời giải — Bài A</span></div>
</div>

<div class="exam-q">
  <div class="exam-q-head">Bài B — Kế hoạch tổng hợp sản xuất điện thoại (Tồn kho an toàn = 20% Dự báo) <span class="pts-tag">Tự luận</span></div>
  <p style="margin:2px 0 4px;font-size:8.3pt;">Tồn kho đầu T1 = <strong>5.000</strong>. Dự báo: T1 = 20.000, T2 = 18.000, T3 = 25.000, T4 = 20.000. Hãy điền đủ bảng kế hoạch:</p>
  <table>
    <thead><tr><th>Chỉ tiêu</th><th style="text-align:center;">T1</th><th style="text-align:center;">T2</th><th style="text-align:center;">T3</th><th style="text-align:center;">T4</th></tr></thead>
    <tbody>
      <tr><td>Tồn kho đầu kỳ</td><td style="text-align:center;"><strong>5.000</strong></td><td></td><td></td><td></td></tr>
      <tr><td>Dự báo</td><td style="text-align:center;">20.000</td><td style="text-align:center;">18.000</td><td style="text-align:center;">25.000</td><td style="text-align:center;">20.000</td></tr>
      <tr><td>Tồn kho an toàn (20%)</td><td></td><td></td><td></td><td></td></tr>
      <tr><td>Lượng cần sản xuất</td><td></td><td></td><td></td><td></td></tr>
      <tr><td>Tồn kho cuối kỳ</td><td></td><td></td><td></td><td></td></tr>
    </tbody>
  </table>
  <div class="dot-box dot-md"><span class="dot-label">Trình bày công thức &amp; kiểm tra — Bài B</span></div>
</div>

<div class="page-break"></div>
{marker("S31S")}
<div class="sol-title">LỜI GIẢI CHI TIẾT — ĐỀ 1 (ERP_DE1.PDF)</div>
{render_ans_table(de1_mcqs, 1, 10)}
{render_solutions_list(de1_mcqs, 1)}
<div class="callout-teal" style="margin-top:8px;">
  <div class="callout-title">Đáp án nhanh Bài A (MPS Kem) &amp; Bài B (Điện thoại)</div>
  <strong>Bài A:</strong> Nhu cầu thực = max(Dự báo, Đơn đã có). <strong>T1:</strong> max(15,5)=15 → MPS = 15 − 10 = <strong>5</strong> (tồn cuối 0) · <strong>T2:</strong> MPS = <strong>10</strong> (tồn cuối 0) · <strong>T3:</strong> MPS = <strong>13</strong> (tồn cuối 0).<br/>
  <strong>Bài B (SS = 20% Dự báo):</strong> <strong>T1:</strong> SS 4.000, SX <strong>19.000</strong>, cuối 4.000 · <strong>T2:</strong> SS 3.600, SX <strong>17.600</strong>, cuối 3.600 · <strong>T3:</strong> SS 5.000, SX <strong>26.400</strong>, cuối 5.000 · <strong>T4:</strong> SS 4.000, SX <strong>19.000</strong>, cuối 4.000. <em>(Xem diễn giải đầy đủ tại Phụ lục Đề Dự Đoán 4).</em>
</div>

<div class="page-break"></div>
{marker("S32")}
<div class="exam-header-box">
  <div class="exam-header-top">
    <div class="exam-title">ĐỀ 2: ĐỀ THI THẬT UIT 02 — IS336 MÃ 132</div>
    <span class="priority-badge teal">ƯU TIÊN #1 · ĐỀ THẬT</span>
  </div>
  <div class="exam-meta"><strong>Nguồn:</strong> Đề thi thật 2021–2022 (đã lọc bỏ câu trùng nội bộ &amp; trùng Đề 1) &nbsp;|&nbsp; <strong>Cấu trúc:</strong> {len(de2_mcqs)} câu TN &nbsp;|&nbsp; <strong>Gợi ý:</strong> 20 phút · Không tài liệu</div>
</div>
{render_exam_mcq_with_dots(de2_mcqs, 1, "0,2đ", "dot-sm")}

<div class="page-break"></div>
{marker("S32S")}
<div class="sol-title">LỜI GIẢI CHI TIẾT — ĐỀ 2 (IS336 MÃ 132)</div>
{render_ans_table(de2_mcqs, 1, 9)}
{render_solutions_list(de2_mcqs, 1)}

<div class="page-break"></div>
{marker("S33")}
<div class="exam-header-box">
  <div class="exam-header-top">
    <div class="exam-title">ĐỀ 3: BỘ 65 CÂU TRỌNG TÂM ĐỀ CƯƠNG MỚI, AI, BPMN 3 CỔNG &amp; ODOO 20</div>
    <span class="priority-badge amber">TRỌNG TÂM 2026</span>
  </div>
  <div class="exam-meta"><strong>Nguồn:</strong> Biên soạn sát Đề cương mới, <em>Artificial_Intelligence_in_ERP.pdf</em>, Odoo 20 &amp; Bài tập Moodle &nbsp;|&nbsp; Khoanh bút bi ô ○ rồi dò bảng đáp án cuối mục!</div>
</div>
{''.join(dc_rows)}

<div class="page-break"></div>
{marker("S33S")}
<div class="sol-title">BẢNG ĐÁP ÁN &amp; GIẢI THÍCH — ĐỀ 3 ({len(dc_mcqs)} CÂU TRỌNG TÂM)</div>
{render_ans_table(dc_mcqs, 1, 13)}
{''.join(dc_exp_rows)}

<div class="page-break"></div>
{marker("S34")}
<div class="exam-header-box">
  <div class="exam-header-top">
    <div class="exam-title">PHỤ LỤC — DỰ ĐOÁN 6 ĐỀ TỰ LUẬN CUỐI KỲ (TRỌNG TÂM AI &amp; RETAILMART)</div>
    <span class="priority-badge">XÁC SUẤT CAO NHẤT</span>
  </div>
  <div class="exam-meta"><strong>Gồm:</strong> 4 bằng chứng câu cuối AI · 6 đề dự đoán &amp; lời giải 10/10 · 2 sơ đồ BPMN SVG chuẩn · Khung 5 bước viết mọi câu AI</div>
</div>

<div class="exam-q">
  <div class="exam-q-head">Khung luyện viết tay trên giấy trước khi xem lời giải mẫu bên dưới (RetailMart BPMN / Câu cuối AI) <span class="pts-tag">3,0đ</span></div>
  <div class="dot-box dot-lg"><span class="dot-label">Khung vẽ tay BPMN (Pool + Swimlanes + Start/End + Task + 3 cổng XOR/OR/AND + nét đứt)</span></div>
  <div style="height:6px;"></div>
  <div class="dot-box dot-md"><span class="dot-label">Nháp Khung 5 bước câu AI: (1) Pain point → (2) Data ERP → (3) ML/AI → (4) KPI → (5) Data Cleaning/GIGO</span></div>
</div>

<div class="md-body">{pred_html}</div>
"""


def build_full_html(page_map: dict) -> str:
    body = (
        build_cover()
        + build_toc(page_map)
        + build_part1()
        + build_part2()
        + build_part3()
    )
    return f"""<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="UTF-8"/>
<title>IS336 — Đề Cương Ôn Thi Cuối Kỳ ERP (Bản In 1 Cuốn)</title>
<style>{BOOK_CSS}</style>
</head>
<body>
{body}
</body>
</html>"""


def detect_toc_pages(pdf_path: str) -> dict:
    # Match exact real heading phrases on each page via pypdf (no hidden text glyphs needed)
    anchors = {
        "P1": "PHẦN 1 · KIẾN THỨC TRỌNG TÂM",
        "S10": "1.0. Chiến lược ôn thi",
        "S11": "Mảng 1: Kiến Thức Nền Tảng",
        "S12": "Mảng 2: Dữ Liệu Trong Hệ Thống ERP",
        "S13": "Mảng 3: Các Quy Trình Nghiệp Vụ Tích Hợp",
        "S14": "Mảng 4: Tài Chính, Kế Toán Tích Hợp",
        "S15": "Mảng 5: Quản Trị Dự Án, Triển Khai ERP",
        "S16": "1.6. Bảng cảnh báo các lỗi sai",
        "S17": "PHIẾU KIẾN THỨC IS336 — MẶT 1",
        "P2": "PHẦN 2 · TỰ LUẬN ĐỀ CƯƠNG",
        "S21": "2.1. Giải chi tiết 20 câu tự luận",
        "S22": "Luyện Thực Chiến Case Study Doanh Nghiệp",
        "P3": "PHẦN 3 · BỘ ĐỀ THI THỰC CHIẾN",
        "S30": "Lộ trình ôn thi 6 ngày & Bảng theo dõi",
        "S31": "ĐỀ 1: ĐỀ THI THẬT UIT 01",
        "S31S": "LỜI GIẢI CHI TIẾT — ĐỀ 1",
        "S32": "ĐỀ 2: ĐỀ THI THẬT UIT 02",
        "S32S": "LỜI GIẢI CHI TIẾT — ĐỀ 2",
        "S33": "ĐỀ 3: BỘ 65 CÂU TRỌNG TÂM",
        "S33S": "BẢNG ĐÁP ÁN & GIẢI THÍCH — ĐỀ 3",
        "S34": "PHỤ LỤC — DỰ ĐOÁN 6 ĐỀ TỰ LUẬN",
    }
    anchors_json = json.dumps(anchors, ensure_ascii=False)
    script = f"""
import json, re, pypdf
anchors = {anchors_json!r}
anchors = json.loads(anchors)
reader = pypdf.PdfReader(r"{pdf_path}")
found = {{}}
def norm(t):
    return re.sub(r"\\s+", " ", t).strip().lower()
for idx, page in enumerate(reader.pages, start=1):
    if idx <= 2:
        continue  # skip cover and TOC itself
    txt = norm(page.extract_text() or "")
    for key, phrase in anchors.items():
        if key not in found and norm(phrase) in txt:
            found[key] = idx
print("TOTAL_PAGES=" + str(len(reader.pages)))
print("MAP_JSON=" + json.dumps(found))
"""
    res = subprocess.run(
        ["uv", "run", "--with", "pypdf", "python", "-c", script],
        capture_output=True, text=True, check=True, encoding="utf-8"
    )
    out = res.stdout
    m_map = re.search(r"MAP_JSON=(\{.*\})", out)
    m_tot = re.search(r"TOTAL_PAGES=(\d+)", out)
    found = json.loads(m_map.group(1)) if m_map else {}
    total = int(m_tot.group(1)) if m_tot else 0
    return found, total


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    # Pass 1: placeholder TOC to measure exact final page numbers
    html_p1 = build_full_html({})
    bp.export_pdf(html_p1, OUT_PDF)
    page_map, total_p1 = detect_toc_pages(OUT_PDF)
    print(f"PASS 1 DONE: {total_p1} pages, detected {len(page_map)}/{len(TOC_SPEC)} markers")

    # Pass 2: inject exact page numbers into TOC and export final PDF
    html_p2 = build_full_html(page_map)
    bp.export_pdf(html_p2, OUT_PDF)
    page_map_2, total_p2 = detect_toc_pages(OUT_PDF)
    print(f"PASS 2 DONE: {total_p2} pages, toc_stable={page_map == page_map_2}")
    if page_map != page_map_2:
        print("Re-running Pass 3 for stability...")
        html_p3 = build_full_html(page_map_2)
        bp.export_pdf(html_p3, OUT_PDF)
        _, total_p2 = detect_toc_pages(OUT_PDF)

    print("TOC PAGE MAP:", page_map_2)
    size_mb = os.path.getsize(OUT_PDF) / (1024 * 1024)
    print(f"FINAL: {OUT_PDF} ({total_p2} pages, {size_mb:.2f} MB)")


if __name__ == "__main__":
    main()
