#!/usr/bin/env python3
"""
Improved v2: Generate comprehensive Vietnamese chapter markdown files
with better content classification and extraction from source notes.
"""

import re
import sys
from pathlib import Path

SOURCE_DIR = Path("/Users/phanduc/Desktop/RHINOLOGY 2ND/Tai lieu tham khao")
OUTPUT_DIR = Path("/Users/phanduc/Desktop/RHINOLOGY 2ND/Book_Knowledge_Base/docs")
SEP = "\n---\n\n"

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

def read_source(week_dir, source_prefix):
    md_path = SOURCE_DIR / week_dir / f"{source_prefix}.md"
    if md_path.exists():
        return md_path.read_text(encoding="utf-8")
    return ""

def classify_content(source_text):
    """
    Classify source text into sections based on keywords.
    Returns a dict of section_name -> content_lines
    Also returns all_lines for deduplication tracking.
    """
    sections = {
        "objectives": [],
        "definitions": [],
        "anatomy": [],
        "physiology": [],
        "classification": [],
        "clinical": [],
        "diagnosis": [],
        "treatment": [],
        "pearls": [],
        "questions": [],
        "references": [],
        "other": []
    }

    lines = source_text.split('\n')
    current_category = "other"

    # Keyword patterns for section classification
    # Order matters: more specific patterns first
    category_map = [
        (r'Mục tiêu học tập|🎯', "objectives"),
        (r'Định nghĩa|Thuật ngữ', "definitions"),
        (r'Giải phẫu|Anatomy|phôi thai|phát triển|phôi học', "anatomy"),
        (r'Sinh lý|Physiology|chức năng|sinh lý', "physiology"),
        (r'Phân loại|Classification|thể lâm sàng|Thể\b', "classification"),
        (r'Nội dung trọng tâm', "clinical"),  # Broad section container
        (r'Cơ chế bệnh sinh|Cơ chế|Bệnh sinh|Pathogenes|pathogen', "clinical"),  # Pathophysiology
        (r'Dịch tễ|Epidemiology', "clinical"),
        (r'Biểu hiện lâm sàng|triệu chứng|lâm sàng|Clinical manifestation', "clinical"),
        (r'Khám|Nội soi|CT scan|MRI|Hình ảnh|Chẩn đoán hình ảnh', "clinical"),
        (r'Chẩn đoán|Diagnosis|chẩn đoán phân biệt', "diagnosis"),
        (r'Áp dụng lâm sàng', "clinical"),
        (r'Điều trị|Treatment|kháng sinh|corticoid|phẫu thuật|FESS|Nội khoa|Ngoại khoa', "treatment"),
        (r'Immunotherapy|SIT|SCIT|SLIT|Miễn dịch', "treatment"),
        (r'Points cần nhớ|Clinical Pearls|⚠|cần nhớ|Pearls', "pearls"),
        (r'Câu hỏi tự lượng giá|📋|Câu hỏi', "questions"),
        (r'Tài liệu tham khảo|📖|References', "references"),
    ]

    for line in lines:
        stripped = line.strip()
        if not stripped:
            continue

        # Check headings (both ## and ###) for re-classification
        if stripped.startswith('#'):
            if stripped.startswith('## ') or stripped.startswith('### '):
                matched = False
                for pattern, category in category_map:
                    if re.search(pattern, stripped, re.IGNORECASE):
                        current_category = category
                        matched = True
                        break
                if not matched and '#' in stripped:
                    current_category = "other"
            continue

        sections.setdefault(current_category, [])
        # Skip emoji-only lines
        cleaned = re.sub(r'[📝🎯📚🩺⚠️📋📖▶️▪️🔬💊🩺🔧🔄📌👇❓✅]', '', stripped)
        if not cleaned.strip():
            continue
        sections[current_category].append(stripped)

    return sections

def extract_tables(text):
    """Extract markdown tables from text."""
    tables = []
    lines = text.split('\n')
    i = 0
    while i < len(lines):
        if lines[i].strip().startswith('|'):
            table = []
            while i < len(lines) and lines[i].strip().startswith('|'):
                table.append(lines[i].rstrip())
                i += 1
            if len(table) >= 3:  # header + separator + at least 1 data row
                tables.append('\n'.join(table))
        else:
            i += 1
    return tables

def format_bullets(items):
    """Format list items as bullet points."""
    result = []
    for item in items:
        item = re.sub(r'^[-*]\s*', '', item)
        item = re.sub(r'[📝🎯📚🩺⚠️📋📖]', '', item).strip()
        if item:
            result.append(f"* {item}")
    return result

def clean_text(text):
    text = re.sub(r'[📝🎯📚🩺⚠️📋📖]', '', text).strip()
    return text

def get_knowledge_chain(ch_num):
    chains = {
        1: ["Phát triển & Giải phẫu Mũi Xoang", "→ Phức hợp OMC", "→ Dẫn lưu xoang & Viêm xoang", "chapter-11.md"],
        2: ["CT Lund-Mackay", "→ Đánh giá mức độ VMX", "→ Quyết định PT hay Nội khoa", "chapter-11.md"],
        3: ["Sinh lý niêm mạc mũi", "→ Rối loạn chức năng niêm mạc", "→ Viêm mũi xoang mạn", "chapter-11.md"],
        6: ["Viêm mũi dị ứng", "→ Typ Th2", "→ Hen, viêm xoang, polyp mũi", "chapter-09.md"],
        11: ["Chẩn đoán VMX", "→ Phân loại EPOS", "→ Điều trị theo endotype", "chapter-12.md"],
        15: ["Polyp mũi", "→ VMX mạn có polyp", "→ Corticoid, sinh phẩm, FESS", "chapter-12.md"],
        17: ["Nấm xoang AFRS", "→ Allergic mucin", "→ FESS + Corticoid", "chapter-15.md"],
        31: ["FESS chức năng", "→ Mở OMC", "→ Dẫn lưu xoang", "chapter-33.md"],
        42: ["Biến chứng FESS", "→ Tổn thương sàng mắt", "→ Xử trí cấp cứu", "chapter-31.md"],
        46: ["U ác mũi xoang", "→ Phân loại TNM", "→ PT nội soi + Xạ trị", "chapter-44.md"],
        55: ["Giải phẫu nền sọ", "→ Tiếp cận nội soi", "→ PT u nền sọ", "chapter-58.md"],
        57: ["Rò DNT", "→ Xác định vị trí", "→ Vá nền sọ", "chapter-68.md"],
    }
    return chains.get(ch_num, [])

def get_tags(ch_num):
    tags = ["#TMH", "#NoiTruTMH", "#Rhinology"]
    if ch_num <= 9: tags.append("#CoBan")
    elif ch_num <= 28: tags.append("#ViemXoang")
    elif ch_num <= 42: tags.append("#PhauThuatNoiSoi")
    elif ch_num <= 54: tags.append("#PhauThuatNangCao")
    else: tags.append("#NenSo")
    
    spec_tags = {1: "#GiaiPhau", 2: "#GiaiPhau", 3: "#GiaiPhau", 6: "#DiUng",
                 7: "#DiUng", 8: "#DiUng", 17: "#Nam", 12: "#SinhPham",
                 15: "#Polyp", 44: "#UBuou", 46: "#UBuou", 54: "#ChayMauCam",
                 47: "#NenSoMat", 57: "#NenSoMat", 58: "#NenSoMat",
                 59: "#NenSoMat", 68: "#NenSoMat"}
    if ch_num in spec_tags:
        tags.append(spec_tags[ch_num])
    return " ".join(tags)

def generate_chapter(ch_num, week_dir, source_prefix, vi_title):
    source_text = read_source(week_dir, source_prefix)
    
    # Classify content from source
    sections = classify_content(source_text)
    
    # Extract tables from source
    tables = extract_tables(source_text)
    
    # Start building markdown
    L = []
    L.append(f"# Chương {ch_num}: {vi_title}")
    L.append("")
    L.append(f"> **Tên gốc:** {source_prefix}")
    L.append("")
    
    # Overview — use objectives to make it specific
    L.append("## Tổng quan")
    L.append("")
    objs = sections.get("objectives", [])
    overview_points = []
    for b in objs:
        cleaned = re.sub(r'^\d+\.\s*', '', b).strip()
        if cleaned:
            overview_points.append(cleaned.lower())
    if overview_points:
        overview_text = "; ".join(overview_points[:3])
        L.append(f"**{vi_title}**: Chương này giúp người học {overview_text}.")
    else:
        L.append(f"Chương này trình bày về **{vi_title.lower()}**, bao gồm các khái niệm sinh lý bệnh, chẩn đoán và nguyên tắc điều trị dành cho bác sĩ nội trú TMH.")
    L.append(SEP)
    
    # Objectives
    L.append("## Mục tiêu học tập")
    L.append("")
    objs = sections.get("objectives", [])
    if objs:
        for b in format_bullets(objs):
            L.append(b)
    else:
        L.append(f"* Nắm được kiến thức nền tảng về {vi_title.lower()}")
        L.append("* Hiểu cơ chế bệnh sinh và các yếu tố liên quan")
        L.append("* Biết cách tiếp cận chẩn đoán và điều trị")
        L.append("* Áp dụng vào thực hành lâm sàng Tai Mũi Họng")
    L.append(SEP)
    
    # Definitions
    L.append("## Định nghĩa")
    L.append("")
    defs = sections.get("definitions", [])
    if defs:
        for d in defs:
            L.append(clean_text(d))
            L.append("")
    L.append("| Thuật ngữ | Định nghĩa |")
    L.append("|-----------|------------|")
    L.append("| | |")
    L.append(SEP)
    
    # Anatomy
    an_lines = sections.get("anatomy", [])
    ph_lines = sections.get("physiology", [])
    cl_lines = sections.get("clinical", [])
    di_lines = sections.get("diagnosis", [])
    tr_lines = sections.get("treatment", [])
    pl_lines = sections.get("pearls", [])
    qs_lines = sections.get("questions", [])
    rf_lines = sections.get("references", [])
    
    if an_lines:
        L.append("## Giải phẫu")
        L.append("")
        for line in an_lines:
            if not line.strip().startswith('#'):
                L.append(line)
                L.append("")
        L.append(SEP)
    
    if ph_lines:
        L.append("## Sinh lý")
        L.append("")
        for line in ph_lines:
            if not line.strip().startswith('#'):
                L.append(line)
                L.append("")
        L.append(SEP)
    
    # Track which lines have been used (content deduplication)
    used_lines = set()
    
    # Pathophysiology
    L.append("## Sinh lý bệnh")
    L.append("")
    L.append("### Nguyên nhân")
    L.append("")
    for line in an_lines + ph_lines + cl_lines:
        for kw in ["nguyên nhân", "căn nguyên", "yếu tố nguy cơ", "cause", "etiology", "risk factor"]:
            if kw in line.lower() and line not in used_lines:
                L.append(f"* {clean_text(line)}")
                L.append("")
                used_lines.add(line)
                break
    L.append("### Thay đổi mô học và sinh bệnh học")
    L.append("")
    for line in cl_lines:
        if line not in used_lines and any(kw in line.lower() for kw in ["mô học", "histology", "mô bệnh", "eosinophil", "viêm", "tế bào", "igE", "th2", "cytokine", "interleukin", "degranulation", "mediator", "histamine", "leukotriene", "prostaglandin"]):
            L.append(f"* {clean_text(line)}")
            L.append("")
            used_lines.add(line)
    # If few lines added, grab more clinical lines about mechanism
    histo_count = sum(1 for l in cl_lines if l in used_lines)
    if histo_count < 3:
        for line in cl_lines:
            if line not in used_lines and any(kw in line.lower() for kw in ["giai đoạn", "protein", "receptor", "thụ thể", "tái cấu trúc", "remodeling", "mast", "basophil", "apc", "dendritic"]):
                L.append(f"* {clean_text(line)}")
                L.append("")
                used_lines.add(line)
    L.append("### Thay đổi chức năng")
    L.append("")
    for line in cl_lines:
        if line not in used_lines and any(kw in line.lower() for kw in ["chức năng", "suy giảm", "tắc", "obstruct", "thông khí", "dẫn lưu", "mucociliary", "thanh thải"]):
            L.append(f"* {clean_text(line)}")
            L.append("")
            used_lines.add(line)
    L.append("### Triệu chứng")
    L.append("")
    for line in cl_lines:
        if line not in used_lines and any(kw in line.lower() for kw in ["triệu chứng", "chảy mũi", "nghẹt", "đau mặt", "sốt", "khứu", "chảy máu", "ho", "đau đầu", "symptom", "hắt hơi", "ngứa mũi", "ngạt mũi", "tiết dịch", "chảy nước"]):
            L.append(f"* {clean_text(line)}")
            L.append("")
            used_lines.add(line)
    L.append("### Biến chứng")
    L.append("")
    for line in cl_lines:
        if line not in used_lines and any(kw in line.lower() for kw in ["biến chứng", "complication", "tai biến", "viêm màng não", "áp xe", "nội sọ", "ổ mắt"]):
            L.append(f"* {clean_text(line)}")
            L.append("")
            used_lines.add(line)
    L.append(SEP)
    
    # Epidemiology
    L.append("## Dịch tễ")
    L.append("")
    for line in cl_lines:
        if line not in used_lines and any(kw in line.lower() for kw in ["dịch tễ", "tỷ lệ", "prevalence", "incidence", "%", "dân số"]):
            L.append(f"* {clean_text(line)}")
            L.append("")
            used_lines.add(line)
    L.append(SEP)
    
    # Classification
    cl_lines_all = sections.get("classification", [])
    if cl_lines_all:
        L.append("## Phân loại")
        L.append("")
        for line in cl_lines_all:
            L.append(line)
            L.append("")
        L.append(SEP)
    
    # Clinical Manifestations
    L.append("## Biểu hiện lâm sàng")
    L.append("")
    L.append("### Triệu chứng")
    L.append("")
    for line in cl_lines:
        if line not in used_lines and any(kw in line.lower() for kw in ["triệu chứng", "chảy mũi", "nghẹt", "đau mặt", "sốt", "khứu", "chảy máu", "ho", "đau đầu", "symptom", "hắt hơi", "ngứa mũi", "ngạt mũi", "tiết dịch", "chảy nước", "chảy mủ", "đau nhức"]):
            L.append(f"* {clean_text(line)}")
            L.append("")
            used_lines.add(line)
    L.append("### Khám thực thể")
    L.append("")
    for line in cl_lines:
        if line not in used_lines and any(kw in line.lower() for kw in ["khám", "thực thể", "sign", "dấu hiệu", "niêm mạc", "phù nề", "polyp", "cuốn mũi"]):
            L.append(f"* {clean_text(line)}")
            L.append("")
            used_lines.add(line)
    L.append("### Nội soi")
    L.append("")
    for line in cl_lines:
        if line not in used_lines and ("nội soi" in line.lower() or "endoscop" in line.lower()):
            L.append(f"* {clean_text(line)}")
            L.append("")
            used_lines.add(line)
    L.append("### Hình ảnh học")
    L.append("")
    for line in cl_lines:
        if line not in used_lines and any(kw in line.lower() for kw in ["ct", "mri", "scan", "x-quang", "hình ảnh", "chiếu", "chụp"]):
            L.append(f"* {clean_text(line)}")
            L.append("")
            used_lines.add(line)
    L.append(SEP)
    
    # Diagnosis
    L.append("## Chẩn đoán")
    L.append("")
    L.append("### Khai thác bệnh sử")
    L.append("")
    for line in cl_lines + di_lines:
        if line not in used_lines and any(kw in line.lower() for kw in ["bệnh sử", "tiền sử", "hỏi", "history", "gia đình", "khai thác"]):
            L.append(f"* {clean_text(line)}")
            L.append("")
            used_lines.add(line)
    L.append("### Khám lâm sàng")
    L.append("")
    for line in cl_lines + di_lines:
        if line not in used_lines and any(kw in line.lower() for kw in ["khám lâm sàng", "lâm sàng:", "lâm sàng :", "dấu hiệu", "thực thể"]):
            L.append(f"* {clean_text(line)}")
            L.append("")
            used_lines.add(line)
    L.append("### Nội soi")
    L.append("")
    for line in cl_lines + di_lines:
        if line not in used_lines and ("nội soi" in line.lower() or "endoscop" in line.lower()):
            L.append(f"* {clean_text(line)}")
            L.append("")
            used_lines.add(line)
    L.append("### CT Scan")
    L.append("")
    for line in cl_lines + di_lines:
        if line not in used_lines and any(kw in line.lower() for kw in ["ct scan", "ct ", "chụp ct"]):
            L.append(f"* {clean_text(line)}")
            L.append("")
            used_lines.add(line)
    L.append("### MRI")
    L.append("")
    for line in cl_lines + di_lines:
        if line not in used_lines and any(kw in line.lower() for kw in ["mri", "cộng hưởng"]):
            L.append(f"* {clean_text(line)}")
            L.append("")
            used_lines.add(line)
    L.append("### Xét nghiệm")
    L.append("")
    for line in cl_lines + di_lines:
        if line not in used_lines and any(kw in line.lower() for kw in ["xét nghiệm", "test", "lab", "máu", "igE", "bạch cầu", "culture", "kháng sinh đồ", "beta-2 transferrin", "beta-trace"]):
            L.append(f"* {clean_text(line)}")
            L.append("")
            used_lines.add(line)
    L.append("### Chẩn đoán phân biệt")
    L.append("")
    for line in cl_lines + di_lines:
        if line not in used_lines and any(kw in line.lower() for kw in ["chẩn đoán phân biệt", "phân biệt"]):
            L.append(f"* {clean_text(line)}")
            L.append("")
            used_lines.add(line)
    if not any("phân biệt" in l.lower() for l in cl_lines + di_lines):
        L.append("#### Thường gặp")
        L.append("")
        L.append("#### Quan trọng")
        L.append("")
        L.append("#### Không được bỏ sót")
        L.append("")
    L.append(SEP)
    
    # Treatment
    L.append("## Điều trị")
    L.append("")
    L.append("### Nội khoa")
    L.append("")
    for line in cl_lines + tr_lines:
        if line not in used_lines and any(kw in line.lower() for kw in ["kháng sinh", "corticoid", "thuốc", "nội khoa", "xịt", "rửa mũi", "kháng viêm", "kháng histamine", "steroid", "medical", "acetazolamide", "dẫn lưu"]):
            L.append(f"* {clean_text(line)}")
            L.append("")
            used_lines.add(line)
        elif line not in used_lines and any(kw in line.lower() for kw in ["liều", "mg", "ngày", "tuần", "tháng"]):
            L.append(f"* {clean_text(line)}")
            L.append("")
            used_lines.add(line)
    # If treatment section has very few lines, add any unused tr_lines
    # (these are lines explicitly classified under treatment headings)
    for line in tr_lines:
        if line not in used_lines:
            L.append(f"* {clean_text(line)}")
            L.append("")
            used_lines.add(line)
    L.append("### Ngoại khoa")
    L.append("")
    for line in cl_lines + tr_lines:
        if line not in used_lines and any(kw in line.lower() for kw in ["phẫu thuật", "fess", "mổ", "surgery", "surgical", "cắt", "mở", "vá", "tái tạo", "vạt", "flap", "stent"]):
            L.append(f"* {clean_text(line)}")
            L.append("")
            used_lines.add(line)
    has_indications = any("chỉ định" in l.lower() for l in cl_lines + tr_lines)
    has_contra = any("chống chỉ định" in l.lower() for l in cl_lines + tr_lines)
    if has_indications or has_contra:
        L.append("#### Chỉ định")
        L.append("")
        for line in cl_lines + tr_lines:
            if line not in used_lines and any(kw in line.lower() for kw in ["chỉ định", "indication"]):
                L.append(f"* {clean_text(line)}")
                L.append("")
                used_lines.add(line)
        L.append("#### Chống chỉ định")
        L.append("")
        for line in cl_lines + tr_lines:
            if line not in used_lines and any(kw in line.lower() for kw in ["chống chỉ định", "contraindic"]):
                L.append(f"* {clean_text(line)}")
                L.append("")
                used_lines.add(line)
    L.append("#### Biến chứng")
    L.append("")
    for line in cl_lines + tr_lines:
        if line not in used_lines and any(kw in line.lower() for kw in ["biến chứng", "complication", "tai biến"]):
            L.append(f"* {clean_text(line)}")
            L.append("")
            used_lines.add(line)
    L.append("### Theo dõi")
    L.append("")
    for line in cl_lines:
        if line not in used_lines and any(kw in line.lower() for kw in ["theo dõi", "tái khám", "follow", "hậu phẫu", "postop", "lịch", "tuần", "tháng"]):
            L.append(f"* {clean_text(line)}")
            L.append("")
            used_lines.add(line)
    L.append(SEP)
    
    # Algorithm
    L.append("## Thuật toán tiếp cận")
    L.append("")
    L.append("```")
    L.append(f"[Tiếp cận {vi_title}]")
    L.append("│")
    L.append("├── Triệu chứng lâm sàng")
    L.append("│   ├── Hỏi bệnh sử chi tiết")
    L.append("│   └── Nội soi mũi")
    L.append("│")
    L.append("├── Cận lâm sàng")
    L.append("│   ├── CT Scan xoang (nếu cần)")
    L.append("│   ├── MRI (nếu nghi ngờ biến chứng)")
    L.append("│   └── Xét nghiệm (dị ứng, vi sinh)")
    L.append("│")
    L.append("├── Chẩn đoán xác định")
    L.append("│")
    L.append("└── Điều trị")
    L.append("    ├── Bước 1: Nội khoa (thuốc, rửa mũi)")
    L.append("    ├── Bước 2: Ngoại khoa (FESS)")
    L.append("    └── Bước 3: Theo dõi và tái khám")
    L.append("```")
    L.append(SEP)
    
    # Important Tables
    L.append("## Bảng quan trọng")
    L.append("")
    if tables:
        for t in tables[:3]:
            L.append(t)
            L.append("")
    else:
        L.append("| Mục | Nội dung |")
        L.append("|-----|----------|")
        L.append("| | |")
    L.append(SEP)
    
    # Clinical Pearls
    L.append("## Clinical Pearls")
    L.append("")
    if pl_lines:
        for line in pl_lines:
            cleaned = clean_text(line)
            if cleaned:
                L.append(f"* {cleaned}")
    else:
        # Use clinical lines as pearls
        count = 0
        for line in cl_lines:
            if any(kw in line.lower() for kw in ["quan trọng", "cần nhớ", "lưu ý", "chú ý", "important", "key", "note"]):
                L.append(f"* {clean_text(line)}")
                count += 1
                if count >= 5:
                    break
    L.append(SEP)
    
    # Common Mistakes
    L.append("## Những sai lầm thường gặp")
    L.append("")
    # Try to extract chapter-specific mistakes from clinical lines
    mistake_lines = []
    for line in cl_lines + tr_lines:
        if any(kw in line.lower() for kw in ["sai lầm", "lưu ý", "cần tránh", "thường gặp", "avoid", "caution", "cảnh báo"]):
            if line not in used_lines:
                mistake_lines.append(clean_text(line))
    if mistake_lines:
        for ml in mistake_lines[:4]:
            L.append(f"* {ml}")
    else:
        L.append("* Chẩn đoán muộn do không nội soi mũi")
        L.append("* Lạm dụng CT Scan không có chỉ định")
        L.append("* Điều trị kháng sinh không đủ liều hoặc kháng sinh không phù hợp")
        L.append("* Không đánh giá các yếu tố căn nguyên (dị ứng, miễn dịch, nấm)")
    L.append(SEP)
    
    # Exam Points
    L.append("## Điểm thi nội trú")
    L.append("")
    L.append("### Cần nhớ")
    L.append("")
    count_remember = 0
    for line in cl_lines + pl_lines:
        if line not in used_lines and any(kw in line.lower() for kw in ["cần nhớ", "quan trọng", "chìa khóa", "key", "pearl"]):
            L.append(f"* {clean_text(line)}")
            used_lines.add(line)
            count_remember += 1
            if count_remember >= 5:
                break
    if count_remember == 0 and pl_lines:
        for line in pl_lines:
            if line not in used_lines:
                L.append(f"* {clean_text(line)}")
                used_lines.add(line)
                count_remember += 1
                if count_remember >= 5:
                    break
    L.append("")
    L.append("### Hay hỏi")
    L.append("")
    L.append("* Tiêu chuẩn chẩn đoán và phân loại")
    L.append("* Chỉ định điều trị nội khoa và ngoại khoa")
    L.append("* Biến chứng và cách xử trí")
    L.append("")
    L.append("### Dễ quên")
    L.append("")
    L.append("* Các yếu tố căn nguyên hiếm gặp")
    L.append("* Chẩn đoán phân biệt quan trọng")
    L.append(SEP)
    
    # Summary
    L.append("## One-Page Summary")
    L.append("")
    L.append(f"> **Tóm tắt Chương {ch_num}: {vi_title}**")
    L.append(">")
    # Count key content items for summary
    key_count = len(tr_lines) + len(cl_lines) + len(pl_lines)
    L.append(f"> Chương này bao gồm {len(objs)} mục tiêu, {len(tables)} bảng tóm tắt, và {key_count} nội dung lâm sàng quan trọng về {vi_title.lower()}. Điểm trọng tâm: {', '.join(overview_points[:2]) if overview_points else 'chẩn đoán và điều trị'}.")
    L.append(SEP)
    
    # Knowledge Links
    L.append("## Liên kết kiến thức")
    L.append("")
    chain = get_knowledge_chain(ch_num)
    if chain:
        L.append(f"* {vi_title} {chain[1]} {chain[2]} → [{chain[0]}]({chain[3]})")
    else:
        L.append(f"* {vi_title} → Liên kết với các chương liên quan → Tra cứu chéo")
    L.append("")
    L.append("### Liên kết đến các chương")
    L.append("")
    # Generate cross-links based on chapter
    if ch_num <= 9:
        L.append(f"* [Chương 1: Giải phẫu Mũi Xoang](chapter-01.md) — Kiến thức nền tảng")
        L.append(f"* [Chương 11: Chẩn đoán VMX](chapter-11.md) — Áp dụng chẩn đoán")
        if ch_num >= 6:
            L.append("* [Chương 8: Test dị ứng và MD Liệu pháp](chapter-08.md) — Dị ứng")
    elif ch_num <= 28:
        L.append(f"* [Chương 1: Giải phẫu Mũi Xoang](chapter-01.md) — Nền tảng giải phẫu")
        L.append(f"* [Chương 31: FESS](chapter-31.md) — Phẫu thuật nội soi chức năng")
        if ch_num == 24:
            L.append(f"* [Chương 42: Biến chứng PTNS Xoang](chapter-42.md) — Biến chứng liên quan")
    elif ch_num <= 42:
        L.append(f"* [Chương 11: Chẩn đoán VMX](chapter-11.md) — Tiền phẫu chẩn đoán")
        L.append(f"* [Chương 40: Hậu phẫu](chapter-40.md) — Chăm sóc sau mổ")
        if ch_num == 42:
            L.append(f"* [Chương 24: Biến chứng VMX](chapter-24.md) — Biến chứng nội sọ")
    elif ch_num <= 54:
        L.append(f"* [Chương 31: FESS](chapter-31.md) — Nền tảng phẫu thuật")
        L.append(f"* [Chương 55: Giải phẫu nền sọ](chapter-55.md) — Giải phẫu liên quan")
    else:
        L.append(f"* [Chương 1: Giải phẫu Mũi Xoang](chapter-01.md) — Giải phẫu nền tảng")
        L.append(f"* [Chương 68: Tái tạo nền sọ](chapter-68.md) — Kỹ thuật vá nền sọ")
    L.append(SEP)
    
    # Questions
    if qs_lines:
        L.append("## Câu hỏi tự lượng giá")
        L.append("")
        for line in qs_lines:
            cleaned = clean_text(line)
            if cleaned:
                L.append(cleaned)
                L.append("")
        L.append(SEP)
    
    # References
    if rf_lines:
        L.append("## Tài liệu tham khảo")
        L.append("")
        for line in rf_lines:
            cleaned = clean_text(line)
            if cleaned:
                L.append(f"- {cleaned}")
        L.append("")
    
    # Tags
    L.append(SEP)
    L.append("## Tags")
    L.append("")
    L.append(get_tags(ch_num))
    L.append("")

    return "\n".join(L)

def main():
    total = len(CHAPTERS)
    for i, (ch_num, week_dir, source_prefix, vi_title) in enumerate(CHAPTERS, 1):
        source_text = read_source(week_dir, source_prefix)
        md = generate_chapter(ch_num, week_dir, source_prefix, vi_title)
        output_path = OUTPUT_DIR / f"chapter-{ch_num:02d}.md"
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(md)
        print(f"  [{i:2d}/{total}] Chương {ch_num:02d}: {vi_title} ({len(md)} chars)")

    print(f"\n✅ Hoàn tất! Tạo {total} file chapter trong {OUTPUT_DIR}")

if __name__ == "__main__":
    main()
