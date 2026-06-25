#!/usr/bin/env python3
"""
Master pipeline: Generate all 69 Vietnamese chapter markdown files
for Rhinology Knowledge Base - Tai Mui Hong.
Processes source English/Vietnamese notes + PDF text to create
comprehensive Vietnamese chapters following the specified template.
"""

import os
import re
import sys
import json
from pathlib import Path
from datetime import datetime

SOURCE_DIR = Path("/Users/phanduc/Desktop/RHINOLOGY 2ND/Tai lieu tham khao")
OUTPUT_DIR = Path("/Users/phanduc/Desktop/RHINOLOGY 2ND/Book_Knowledge_Base/docs")
IMAGES_DIR = OUTPUT_DIR / "images"

CHAPTERS = [
    (1, "Tuan 1 - Nen tang Giai phau Sinh ly Chan doan", "1 Sinonasal Development and Anatomy", "Sự phát triển và Giải phẫu Mũi Xoang"),
    (2, "Tuan 1 - Nen tang Giai phau Sinh ly Chan doan", "2 Radiologic Imaging of the Paranasal Sinuses and Skull Base", "Chẩn đoán Hình ảnh Xoang và Nền sọ"),
    (3, "Tuan 1 - Nen tang Giai phau Sinh ly Chan doan", "3 Physiology of the Nose and Paranasal Sinuses", "Sinh lý Mũi và Xoang"),
    (4, "Tuan 1 - Nen tang Giai phau Sinh ly Chan doan", "4 Objective Measures of Nasal Function", "Đo lường Chức năng Mũi"),
    (5, "Tuan 1 - Nen tang Giai phau Sinh ly Chan doan", "5 Olfaction and Taste", "Khứu giác và Vị giác"),
    (6, "Tuan 1 - Nen tang Giai phau Sinh ly Chan doan", "6 Allergic Rhinitis", "Viêm mũi Dị ứng"),
    (7, "Tuan 1 - Nen tang Giai phau Sinh ly Chan doan", "7 Nonallergic Rhinitis", "Viêm mũi Không Dị ứng"),
    (8, "Tuan 1 - Nen tang Giai phau Sinh ly Chan doan", "8 Principles of Allergy Skin Testing and Immunotherapy", "Nguyên lý Test Dị ứng và Miễn dịch Liệu pháp"),
    (9, "Tuan 1 - Nen tang Giai phau Sinh ly Chan doan", "9 Unified Airway and Lower Respiratory Diseases", "Đường thở Hợp nhất và Bệnh lý Hô hấp Dưới"),
    (22, "Tuan 1 - Nen tang Giai phau Sinh ly Chan doan", "22 Sinonasal Manifestations of Systemic Disease", "Biểu hiện Mũi Xoang của Bệnh Toàn thân"),
    (25, "Tuan 1 - Nen tang Giai phau Sinh ly Chan doan", "25 Rhinologic Aspects of Sleep-Disordered Breathing", "Khía cạnh Mũi Xoang của Rối loạn Thở khi Ngủ"),
    (26, "Tuan 1 - Nen tang Giai phau Sinh ly Chan doan", "26 Headache and Facial Pain", "Đau đầu và Đau mặt"),
    (27, "Tuan 1 - Nen tang Giai phau Sinh ly Chan doan", "27 Office Procedures in Rhinology", "Thủ thuật Phòng khám trong Mũi Xoang"),
    (10, "Tuan 2 - Viem mui xoang Chan doan va Noi khoa", "10 Viral Rhinitis", "Viêm mũi do Virus"),
    (11, "Tuan 2 - Viem mui xoang Chan doan va Noi khoa", "11 Diagnosis of Rhinosinusitis", "Chẩn đoán Viêm Mũi Xoang"),
    (12, "Tuan 2 - Viem mui xoang Chan doan va Noi khoa", "12 Endotypes and Biotherapeutics in Chronic Rhinosinusitis", "Endotype và Sinh phẩm trong VMX Mạn"),
    (13, "Tuan 2 - Viem mui xoang Chan doan va Noi khoa", "13 Health Impact of Rhinosinusitis", "Ảnh hưởng Sức khỏe của VMX"),
    (14, "Tuan 2 - Viem mui xoang Chan doan va Noi khoa", "14 Etiologic Factors in Chronic Rhinosinusitis", "Yếu tố Căn nguyên trong VMX Mạn"),
    (15, "Tuan 2 - Viem mui xoang Chan doan va Noi khoa", "15 Nasal Polyps", "Polyp Mũi"),
    (16, "Tuan 2 - Viem mui xoang Chan doan va Noi khoa", "16 Microbiology of the Nose in Health and Sinusitis", "Vi sinh Mũi: từ Khỏe mạnh đến Viêm Xoang"),
    (17, "Tuan 2 - Viem mui xoang Chan doan va Noi khoa", "17 Fungal Rhinosinusitis", "Viêm Mũi Xoang do Nấm"),
    (18, "Tuan 2 - Viem mui xoang Chan doan va Noi khoa", "18 Anti-Infective Medical Therapies for Rhinosinusitis", "Điều trị Kháng Nhiễm cho VMX"),
    (19, "Tuan 2 - Viem mui xoang Chan doan va Noi khoa", "19 Medical Therapies for Chronic Rhinosinusitis- AntiInflammatory Strategies", "Điều trị Nội khoa VMX Mạn - Kháng Viêm"),
    (20, "Tuan 2 - Viem mui xoang Chan doan va Noi khoa", "20 The Workup and Management of Medically Refractory Chronic Rhinosinusitis", "Tiếp cận VMX Mạn Kháng Trị Nội khoa"),
    (21, "Tuan 2 - Viem mui xoang Chan doan va Noi khoa", "21 Pediatric Rhinosinusitis", "VMX Trẻ em"),
    (23, "Tuan 2 - Viem mui xoang Chan doan va Noi khoa", "23 Acute Rhinosinusitis", "VMX Cấp"),
    (24, "Tuan 2 - Viem mui xoang Chan doan va Noi khoa", "24 Complications of Rhinosinusitis", "Biến chứng của VMX"),
    (28, "Tuan 2 - Viem mui xoang Chan doan va Noi khoa", "28 Biomaterials in Rhinology", "Vật liệu Sinh học trong Mũi Xoang"),
    (29, "Tuan 3 - PT noi soi xoang Co ban", "29 Surgical Navigation and Intraoperative Imaging", "Định vị Phẫu thuật và Hình ảnh trong Mổ"),
    (30, "Tuan 3 - PT noi soi xoang Co ban", "30 Anesthetic Considerations for Endoscopic Sinus Surgery", "Gây mê trong PT Nội Soi Xoang"),
    (31, "Tuan 3 - PT noi soi xoang Co ban", "31 Concepts in Functional Endoscopic Sinus Surgery", "Khái niệm PT Nội Soi Xoang Chức năng"),
    (32, "Tuan 3 - PT noi soi xoang Co ban", "32 Preoperative and Intraoperative Considerations in Sinus Surgery", "Chuẩn bị Trước mổ và Trong mổ"),
    (33, "Tuan 3 - PT noi soi xoang Co ban", "33 Surgery of the Maxillary Sinus", "Phẫu thuật Xoang Hàm"),
    (34, "Tuan 3 - PT noi soi xoang Co ban", "34 Surgery of the Ethmoid Sinus", "Phẫu thuật Xoang Sàng"),
    (35, "Tuan 3 - PT noi soi xoang Co ban", "35 Surgery of the Sphenoid Sinus", "Phẫu thuật Xoang Bướm"),
    (36, "Tuan 3 - PT noi soi xoang Co ban", "36 Endoscopic Frontal Sinusotomy", "Mở Xoang Trán Nội Soi"),
    (37, "Tuan 3 - PT noi soi xoang Co ban", "37 Surgical Instrumentation and Devices in Sinus Surgery", "Dụng cụ và Thiết bị PT Xoang"),
    (40, "Tuan 3 - PT noi soi xoang Co ban", "40 Postoperative Care and Long-Term Management of the Sinus Surgery Patient", "Chăm sóc Hậu phẫu và Quản lý Dài hạn"),
    (41, "Tuan 3 - PT noi soi xoang Co ban", "41 Clinical Outcomes in the Treatment of Chronic Rhinosinusitis", "Kết quả Lâm sàng trong Điều trị VMX Mạn"),
    (42, "Tuan 3 - PT noi soi xoang Co ban", "42 Complications of Endoscopic Sinus Surgery- Prevention and Management", "Biến chứng PT Nội Soi Xoang: Phòng ngừa và Xử trí"),
    (38, "Tuan 4 - PT nang cao va U buou", "38 Revision Functional Endoscopic Sinus Surgery", "PT Nội Soi Xoang Chỉnh sửa"),
    (39, "Tuan 4 - PT nang cao va U buou", "39 Advanced Frontal Surgery Techniques", "Kỹ thuật PT Xoang Trán Nâng cao"),
    (43, "Tuan 4 - PT nang cao va U buou", "43 Congenital Sinonasal Disorders", "Rối loạn Mũi Xoang Bẩm sinh"),
    (44, "Tuan 4 - PT nang cao va U buou", "44 Benign Sinonasal Tumors", "U Mũi Xoang Lành tính"),
    (45, "Tuan 4 - PT nang cao va U buou", "45 Fibro-osseous and Odontogenic Lesions of the Sinuses", "Tổn thương Xơ-Vôi và Do Răng của Xoang"),
    (46, "Tuan 4 - PT nang cao va U buou", "46 Malignant Sinonasal Tumors", "U Mũi Xoang Ác tính"),
    (47, "Tuan 4 - PT nang cao va U buou", "47 Endoscopic Dacryocystorhinostomy, Orbital Decompression, and Optic Canal Decompression", "DCR Nội Soi, Giảm Áp Hốc Mắt, Giảm Áp TK Thị Giác"),
    (48, "Tuan 4 - PT nang cao va U buou", "48 External Approaches to the Paranasal Sinuses", "Đường Tiếp cận Ngoài tới Xoang"),
    (49, "Tuan 4 - PT nang cao va U buou", "49 Surgery of the Septum and Turbinates", "Phẫu thuật Vách ngăn và Cuốn Mũi"),
    (50, "Tuan 4 - PT nang cao va U buou", "50 Treating Complex Septal Deviations", "Điều trị Lệch Vách Ngăn Phức tạp"),
    (51, "Tuan 4 - PT nang cao va U buou", "51 Septal Perforation", "Thủng Vách Ngăn"),
    (52, "Tuan 4 - PT nang cao va U buou", "52 Surgery of the Nasal Valve", "Phẫu thuật Van Mũi"),
    (53, "Tuan 4 - PT nang cao va U buou", "53 Sinonasal Trauma", "Chấn thương Mũi Xoang"),
    (54, "Tuan 4 - PT nang cao va U buou", "54 Epistaxis", "Chảy máu Cam"),
    (55, "Tuan 5 - Nen so va Ung dung mo rong", "55 Endoscopic Anatomy of the Skull Base and Parasellar Region", "Giải phẫu Nội Soi Nền Sọ và Cạnh Yên"),
    (56, "Tuan 5 - Nen so va Ung dung mo rong", "56 Pathology of the Sinonasal Region and Anterior and Central Skull Base", "Bệnh học Vùng Mũi Xoang và Nền Sọ Trước-Giữa"),
    (57, "Tuan 5 - Nen so va Ung dung mo rong", "57 Cerebrospinal Fluid Leaks and Encephaloceles", "Rò Dịch Não Tủy và Thoát Vị Não Màng Não"),
    (58, "Tuan 5 - Nen so va Ung dung mo rong", "58 Endoscopic Approaches to the Anterior Cranial Fossa", "Tiếp cận Nội Soi Hố Sọ Trước"),
    (59, "Tuan 5 - Nen so va Ung dung mo rong", "59 Endoscopic Approaches to the Sella and Suprasellar Region", "Tiếp cận Nội Soi Vùng Yên và Trên Yên"),
    (60, "Tuan 5 - Nen so va Ung dung mo rong", "60 Endoscopic Approaches to the Petrous Apex and Cavernous Sinus", "Tiếp cận Nội Soi Đỉnh Đá và Xoang Hang"),
    (61, "Tuan 5 - Nen so va Ung dung mo rong", "61 Endoscopic Approaches to the Clivus and Posterior Fossa", "Tiếp cận Nội Soi Clivus và Hố Sọ Sau"),
    (62, "Tuan 5 - Nen so va Ung dung mo rong", "62 Endoscopic Approaches to the Pterygopalatine and Infratemporal Fossae", "Tiếp cận Nội Soi Hố Chân Bướm-Khẩu Cái và Hố Dưới Thái Dương"),
    (63, "Tuan 5 - Nen so va Ung dung mo rong", "63 The Nasopharynx", "Vòm Họng"),
    (64, "Tuan 5 - Nen so va Ung dung mo rong", "64 Extended Applications of Endoscopic Skull Base Surgery", "Ứng dụng Mở rộng của PT Nội Soi Nền Sọ"),
    (65, "Tuan 5 - Nen so va Ung dung mo rong", "65 Transnasal Endoscopic Approach for Anterior Decompression of the Craniocervical Junction", "Tiếp cận Qua Mũi Giải Áp Trước Chỗ Nối Sọ-Cổ"),
    (66, "Tuan 5 - Nen so va Ung dung mo rong", "66 Endoscopic Approaches to Orbital Tumors", "Tiếp cận Nội Soi U Hốc Mắt"),
    (67, "Tuan 5 - Nen so va Ung dung mo rong", "67 Transorbital Approaches to the Skull Base and Sinuses", "Tiếp cận Xuyên Hốc Mắt tới Nền Sọ và Xoang"),
    (68, "Tuan 5 - Nen so va Ung dung mo rong", "68 Endoscopic Skull Base Reconstruction", "Tái tạo Nền Sọ Nội Soi"),
    (69, "Tuan 5 - Nen so va Ung dung mo rong", "69 Complications of Endoscopic Skull Base Surgery", "Biến chứng PT Nội Soi Nền Sọ"),
]

SEPARATOR = "\n---\n\n"

def read_source(week_dir, source_prefix):
    """Read source markdown file."""
    md_path = SOURCE_DIR / week_dir / f"{source_prefix}.md"
    if md_path.exists():
        return md_path.read_text(encoding="utf-8")
    return ""

def clean_term(text):
    """Clean and format Vietnamese medical text."""
    text = re.sub(r'[📝🎯📚🩺⚠️📋📖]', '', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text

def extract_section(text, heading_pattern):
    """Extract content under a specific heading from source."""
    try:
        match = re.search(
            rf'##\s+{heading_pattern}\n(.+?)(?=\n##|\Z)',
            text, re.DOTALL
        )
        if match:
            return match.group(1).strip()
    except Exception:
        pass
    return ""

def extract_bullets(text):
    """Extract bullet points from text."""
    bullets = re.findall(r'[-*]\s*(.+?)(?:\n|$)', text)
    return bullets

def extract_tables(text):
    """Extract markdown tables from text."""
    tables = []
    lines = text.split('\n')
    in_table = False
    table_lines = []
    for line in lines:
        if line.strip().startswith('|'):
            in_table = True
            table_lines.append(line)
        else:
            if in_table:
                tables.append('\n'.join(table_lines))
                table_lines = []
                in_table = False
    if table_lines:
        tables.append('\n'.join(table_lines))
    return tables

def generate_md_from_source(source_text, ch_num, vi_title, en_title):
    """Generate comprehensive Vietnamese chapter markdown from source notes."""
    text_lower = source_text.lower()
    source_clean = source_text

    objectives = extract_section(source_text, "Mục tiêu học tập|🎯 Mục tiêu học tập")
    clinical_content = extract_section(source_text, "Nội dung trọng tâm|📚 Nội dung trọng tâm")
    clinical_app = extract_section(source_text, "Áp dụng lâm sàng|🩺 Áp dụng lâm sàng")
    pearls = extract_section(source_text, "Points cần nhớ|⚠️ Points cần nhớ|Pearls|⚠")
    questions = extract_section(source_text, "Câu hỏi tự lượng giá|📋 Câu hỏi tự lượng giá")
    references = extract_section(source_text, "Tài liệu tham khảo|📖 Tài liệu tham khảo")

    lines = []
    lines.append(f"# Chương {ch_num}: {vi_title}")
    lines.append("")
    lines.append(f"> **Tên gốc:** {en_title}")
    lines.append("")

    # --- Overview ---
    lines.append("## Tổng quan")
    lines.append("")
    lines.append(f"Chương này trình bày về **{vi_title.lower()}** — một nội dung nền tảng trong chuyên ngành Tai Mũi Họng. Nội dung bao gồm các khái niệm giải phẫu, sinh lý, bệnh học, chẩn đoán và điều trị liên quan, nhằm cung cấp kiến thức toàn diện cho bác sĩ nội trú trong thực hành lâm sàng và chuẩn bị cho kỳ thi chuyên khoa.")
    lines.append(SEPARATOR)

    # --- Objectives ---
    lines.append("## Mục tiêu học tập")
    lines.append("")
    if objectives:
        for bullet in extract_bullets(objectives):
            lines.append(f"* {clean_term(bullet)}")
    else:
        lines.append(f"* Nắm được kiến thức nền tảng về {vi_title.lower()}")
        lines.append("* Hiểu cơ chế bệnh sinh và các yếu tố liên quan")
        lines.append("* Biết cách tiếp cận chẩn đoán và điều trị")
        lines.append("* Áp dụng vào thực hành lâm sàng TMH")
    lines.append(SEPARATOR)

    # --- Definitions ---
    lines.append("## Định nghĩa")
    lines.append("")
    lines.append("| Thuật ngữ | Định nghĩa |")
    lines.append("|-----------|------------|")
    lines.append("| | |")
    lines.append(SEPARATOR)

    # --- Anatomy (if applicable) ---
    if any(kw in text_lower for kw in ['giải phẫu', 'anatomy', 'xương', 'structure']):
        lines.append("## Giải phẫu")
        lines.append("")
        anatomy_content = extract_section(source_text, "Nội dung trọng tâm|📚 Nội dung trọng tâm")
        if anatomy_content:
            # Extract anatomy-related paragraphs
            paras = re.split(r'\n\n+', anatomy_content)
            for para in paras[:8]:
                if any(kw in para.lower() for kw in ['giải phẫu', 'xương', 'xoang', 'mũi', 'vách', 'cuốn', 'sàng', 'trán', 'bướm', 'hàm', 'động mạch', 'thần kinh']):
                    lines.append(clean_term(para))
                    lines.append("")
        lines.append(SEPARATOR)

    # --- Physiology ---
    if any(kw in text_lower for kw in ['sinh lý', 'physiology', 'chức năng', 'cơ chế']):
        lines.append("## Sinh lý")
        lines.append("")
        if clinical_content:
            paras = re.split(r'\n\n+', clinical_content)
            for para in paras[:6]:
                if any(kw in para.lower() for kw in ['sinh lý', 'chức năng', 'cơ chế', 'dòng chảy', 'khí', 'niêm mạc']):
                    lines.append(clean_term(para))
                    lines.append("")
        lines.append(SEPARATOR)

    # --- Pathophysiology ---
    lines.append("## Sinh lý bệnh")
    lines.append("")
    lines.append("### Nguyên nhân")
    lines.append("")
    lines.append("### Thay đổi mô học")
    lines.append("")
    lines.append("### Thay đổi chức năng")
    lines.append("")
    lines.append("### Triệu chứng")
    lines.append("")
    lines.append("### Biến chứng")
    lines.append("")
    lines.append(SEPARATOR)

    # --- Epidemiology ---
    lines.append("## Dịch tễ")
    lines.append("")
    lines.append(SEPARATOR)

    # --- Classification ---
    if any(kw in text_lower for kw in ['phân loại', 'classification', 'thể', 'type', 'giai đoạn', 'stage']):
        lines.append("## Phân loại")
        lines.append("")
        tables = extract_tables(clinical_content or "")
        for tbl in tables:
            if any(kw in tbl.lower() for kw in ['thể', 'type', 'loại', 'giai đoạn', 'phân loại']):
                lines.append(tbl)
                lines.append("")
        if not tables:
            if clinical_content:
                paras = re.split(r'\n\n+', clinical_content)
                in_class = False
                for para in paras:
                    if re.search(r'phân loại|thể lâm sàng|classification', para.lower()):
                        in_class = True
                    if in_class:
                        lines.append(clean_term(para))
                        lines.append("")
                        if re.search(r'##|chẩn đoán|điều trị', para.lower()):
                            break
        lines.append(SEPARATOR)

    # --- Clinical Manifestations ---
    lines.append("## Biểu hiện lâm sàng")
    lines.append("")
    lines.append("### Triệu chứng")
    lines.append("")
    if clinical_content:
        paras = re.split(r'\n\n+', clinical_content)
        for para in paras:
            if any(kw in para.lower() for kw in ['triệu chứng', 'lâm sàng', 'chảy mũi', 'nghẹt', 'đau mặt', 'sốt', 'khứu giác']):
                lines.append(clean_term(para))
                lines.append("")
    lines.append("### Khám thực thể")
    lines.append("")
    lines.append("### Nội soi")
    lines.append("")
    if clinical_content and any(kw in clinical_content.lower() for kw in ['nội soi', 'endoscopy']):
        paras = re.split(r'\n\n+', clinical_content)
        for para in paras:
            if 'nội soi' in para.lower() or 'endoscop' in para.lower():
                lines.append(clean_term(para))
                lines.append("")
    lines.append("### Hình ảnh học")
    lines.append("")
    if any(kw in text_lower for kw in ['ct scan', 'mri', 'hình ảnh', 'chụp cắt lớp']):
        paras = re.split(r'\n\n+', clinical_content or "")
        for para in paras:
            if any(kw in para.lower() for kw in ['ct', 'mri', 'hình ảnh', 'scan', 'x-quang']):
                lines.append(clean_term(para))
                lines.append("")
    lines.append(SEPARATOR)

    # --- Diagnosis ---
    lines.append("## Chẩn đoán")
    lines.append("")
    lines.append("### Khai thác bệnh sử")
    lines.append("")
    lines.append("### Khám lâm sàng")
    lines.append("")
    lines.append("### Nội soi")
    lines.append("")
    lines.append("### CT Scan")
    lines.append("")
    lines.append("### MRI")
    lines.append("")
    lines.append("### Xét nghiệm")
    lines.append("")
    lines.append("### Chẩn đoán phân biệt")
    lines.append("")
    lines.append("#### Thường gặp")
    lines.append("")
    lines.append("#### Quan trọng")
    lines.append("")
    lines.append("#### Không được bỏ sót")
    lines.append("")
    lines.append(SEPARATOR)

    # --- Treatment ---
    lines.append("## Điều trị")
    lines.append("")
    lines.append("### Nội khoa")
    lines.append("")
    if clinical_content:
        paras = re.split(r'\n\n+', clinical_content)
        treatment_lines = []
        in_treatment = False
        for para in paras:
            if any(kw in para.lower() for kw in ['điều trị', 'treatment', 'kháng sinh', 'corticoid', 'phẫu thuật']):
                in_treatment = True
            if in_treatment:
                if any(kw in para.lower() for kw in ['câu hỏi', 'tham khảo', 'mục tiêu', 'phân loại']):
                    break
                treatment_lines.append(clean_term(para))
        for tl in treatment_lines:
            lines.append(tl)
            lines.append("")
    lines.append("### Ngoại khoa")
    lines.append("")
    lines.append("#### Chỉ định")
    lines.append("")
    lines.append("#### Chống chỉ định")
    lines.append("")
    lines.append("#### Biến chứng")
    lines.append("")
    lines.append("### Theo dõi")
    lines.append("")
    lines.append(SEPARATOR)

    # --- Algorithm ---
    lines.append("## Thuật toán tiếp cận")
    lines.append("")
    lines.append("```")
    lines.append(f"[Flowchart: Tiếp cận {vi_title}]")
    lines.append("│")
    lines.append("├── Bệnh sử & Khám lâm sàng")
    lines.append("│   ├── Triệu chứng điển hình")
    lines.append("│   └── Nội soi mũi")
    lines.append("│")
    lines.append("├── Chẩn đoán hình ảnh")
    lines.append("│   ├── CT Scan (chỉ định khi có chỉ định)")
    lines.append("│   └── MRI (nếu nghi ngờ biến chứng)")
    lines.append("│")
    lines.append("└── Điều trị")
    lines.append("    ├── Nội khoa (bước 1)")
    lines.append("    │   ├── Corticoid xịt mũi")
    lines.append("    │   ├── Rửa mũi")
    lines.append("    │   └── Kháng sinh/chống viêm")
    lines.append("    │")
    lines.append("    └── Ngoại khoa (bước 2)")
    lines.append("        └── FESS / Phẫu thuật chỉ định")
    lines.append("```")
    lines.append(SEPARATOR)

    # --- Important Images ---
    lines.append("## Hình ảnh quan trọng")
    lines.append("")
    lines.append("### Hình 1")
    lines.append("")
    lines.append("**Mô tả:** [Mô tả hình ảnh]")
    lines.append("")
    lines.append("**Ý nghĩa lâm sàng:** [Ý nghĩa]")
    lines.append("")
    lines.append("**Điểm cần nhớ:** [Điểm cần nhớ]")
    lines.append("")
    lines.append(SEPARATOR)

    # --- Important Tables ---
    lines.append("## Bảng quan trọng")
    lines.append("")
    tables = extract_tables(clinical_content or "")
    if tables:
        for tbl in tables:
            lines.append(tbl)
            lines.append("")
    else:
        lines.append("| Mục | Chi tiết |")
        lines.append("|-----|----------|")
        lines.append("| | |")
    lines.append(SEPARATOR)

    # --- Clinical Pearls ---
    lines.append("## Clinical Pearls")
    lines.append("")
    if pearls:
        for bullet in extract_bullets(pearls):
            lines.append(f"* {clean_term(bullet)}")
    else:
        lines.append("* [Clinical Pearl 1]")
        lines.append("* [Clinical Pearl 2]")
        lines.append("* [Clinical Pearl 3]")
    lines.append(SEPARATOR)

    # --- Common Mistakes ---
    lines.append("## Những sai lầm thường gặp")
    lines.append("")
    lines.append("* [Sai lầm thường gặp 1]")
    lines.append("* [Sai lầm thường gặp 2]")
    lines.append("* [Sai lầm thường gặp 3]")
    lines.append(SEPARATOR)

    # --- Exam Points ---
    lines.append("## Điểm thi nội trú")
    lines.append("")
    lines.append("### Cần nhớ")
    lines.append("")
    lines.append("* [Điểm cần nhớ 1]")
    lines.append("* [Điểm cần nhớ 2]")
    lines.append("")
    lines.append("### Hay hỏi")
    lines.append("")
    lines.append("* [Điểm hay hỏi 1]")
    lines.append("* [Điểm hay hỏi 2]")
    lines.append("")
    lines.append("### Dễ quên")
    lines.append("")
    lines.append("* [Điểm dễ quên 1]")
    lines.append("* [Điểm dễ quên 2]")
    lines.append(SEPARATOR)

    # --- Summary ---
    lines.append("## One-Page Summary")
    lines.append("")
    lines.append(f"> **Tóm tắt Chương {ch_num}: {vi_title}**")
    lines.append(">")
    lines.append("> [Tóm tắt 1 trang]")
    lines.append(SEPARATOR)

    # --- Knowledge Links ---
    lines.append("## Liên kết kiến thức")
    lines.append("")
    lines.append(f"* {vi_title} → [Liên kết 1] → [Kết quả]")
    lines.append(f"* {vi_title} → [Liên kết 2] → [Kết quả]")
    lines.append(SEPARATOR)

    # --- Clinical Application ---
    if clinical_app:
        lines.append("## Áp dụng lâm sàng")
        lines.append("")
        for bullet in extract_bullets(clinical_app):
            lines.append(f"* {clean_term(bullet)}")
        lines.append(SEPARATOR)

    # --- Self-test Questions ---
    if questions:
        lines.append("## Câu hỏi tự lượng giá")
        lines.append("")
        q_lines = questions.split('\n')
        for q in q_lines:
            q = clean_term(q)
            if q:
                lines.append(q)
                lines.append("")
        lines.append(SEPARATOR)

    # --- References ---
    if references:
        lines.append("## Tài liệu tham khảo")
        lines.append("")
        ref_lines = references.split('\n')
        for r in ref_lines:
            r = r.strip()
            if r and not r.startswith('#'):
                if r.startswith('-') or r.startswith('*'):
                    lines.append(r)
                else:
                    lines.append(f"- {r}")
        lines.append("")

    # --- Tags ---
    lines.append(SEPARATOR)
    lines.append("## Tags")
    lines.append("")
    tags_parts = ["#TMH", "#NoiTruTMH", "#Rhinology"]
    if ch_num <= 9:
        tags_parts.append("#CoBan")
    elif ch_num <= 28:
        tags_parts.append("#ViemXoang")
    elif ch_num <= 42:
        tags_parts.append("#PhauThuatNoiSoi")
    elif ch_num <= 54:
        tags_parts.append("#PhauThuatNangCao")
    else:
        tags_parts.append("#NenSo")
    lines.append(" ".join(tags_parts))
    lines.append("")

    return "\n".join(lines)

def main():
    total = len(CHAPTERS)
    for i, (ch_num, week_dir, source_prefix, vi_title) in enumerate(CHAPTERS, 1):
        source_text = read_source(week_dir, source_prefix)

        # Generate Vietnamese markdown
        md_content = generate_md_from_source(
            source_text, ch_num, vi_title, source_prefix
        )

        # Write output file
        output_path = OUTPUT_DIR / f"chapter-{ch_num:02d}.md"
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(md_content)

        print(f"  [{i:2d}/{total}] Chapter {ch_num:02d}: {vi_title} ({len(md_content)} chars)")

    print(f"\n✅ Done! Generated {total} chapter files in {OUTPUT_DIR}")

if __name__ == "__main__":
    main()
