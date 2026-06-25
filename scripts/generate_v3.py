#!/usr/bin/env python3
"""
generate_v3.py — Improved chapter generator with MkDocs Material admonitions,
collapsible sections, dynamic algorithms, content-aware structure,
and no empty subsections.
"""

import re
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


# ──────────────── HELPERS ────────────────

def read_source(week_dir, source_prefix):
    md_path = SOURCE_DIR / week_dir / f"{source_prefix}.md"
    if md_path.exists():
        return md_path.read_text(encoding="utf-8")
    return ""

def extract_tables(text):
    """Extract markdown tables (header + separator + at least 1 data row)."""
    tables = []
    lines = text.split('\n')
    i = 0
    while i < len(lines):
        if lines[i].strip().startswith('|'):
            table = []
            while i < len(lines) and lines[i].strip().startswith('|'):
                table.append(lines[i].rstrip())
                i += 1
            # Must have at least 1 row with non-empty data beyond headers
            if len(table) >= 3:
                data_rows = [r for r in table[2:] if re.sub(r'\|[\s\-]*\|', '', r).strip()]
                if data_rows:
                    tables.append('\n'.join(table))
        else:
            i += 1
    return tables

def clean_text(text, strip_bullet_marker=True):
    text = re.sub(r'[📝🎯📚🩺⚠️📋📖▶️▪️🔬💊🔧🔄📌👇❓✅]', '', text)
    if strip_bullet_marker:
        text = re.sub(r'^[\s*\-•]+\s*', '', text)
    return text.strip()

def strip_bullet(item):
    """Remove leading bullet markers."""
    return re.sub(r'^[-*]\s*', '', item)

def fmt_bullet(item, prefix="*"):
    """Format a single item as a clean bullet point."""
    item = strip_bullet(item)
    item = clean_text(item)
    if item:
        return f"{prefix} {item}"
    return None

def fmt_bullets(items):
    """Format list of items as bullet points (returns list)."""
    result = []
    for item in items:
        b = fmt_bullet(item)
        if b:
            result.append(b)
    return result

def has_content(lines):
    """Check if a list of non-empty lines exists."""
    return any(l.strip() for l in lines if l.strip())

def fmt_line(text):
    """Format a content line as a bullet, unless it's a table."""
    t = text.strip()
    if t.startswith("|") or t.startswith(":") or t.startswith("---"):
        return t
    return f"* {t}"


# ──────────────── CONTENT CLASSIFICATION ────────────────

EMOJI_RE = re.compile(r'[📝🎯📚🩺⚠️📋📖▶️▪️🔬💊🔄📌👇❓✅]')

def classify_content(source_text):
    """
    Classify source text into sections.
    Returns dict: section_name -> list of (line_text, priority)
    Higher priority = more specific match.
    """

    # Priority levels: 10=exact heading, 5=strong keyword, 1=weak keyword
    lines = source_text.split('\n')

    # We'll store classified content here
    classified = {
        "objectives": [],
        "definitions": [],
        "anatomy": [],
        "physiology": [],
        "pathophysiology": [],
        "epidemiology": [],
        "clinical": [],
        "diagnosis": [],
        "treatment": [],
        "classification": [],
        "pearls": [],
        "questions": [],
        "references": [],
        "misc": [],
    }

    # All content lines (non-headings) for later reuse
    all_lines = []

    # Track current heading-based category
    current_cat = "misc"
    current_priority = 1

    # Heading-based classification rules (applied to ## and ### headings)
    # Order matters: more specific patterns first
    heading_rules = [
        (r'Mục tiêu học tập|🎯', "objectives", 10),
        (r'Định nghĩa|Thuật ngữ', "definitions", 10),
        (r'Giải phẫu|Anatomy|phôi thai|phát triển|phôi học', "anatomy", 10),
        (r'Sinh lý.*bệnh|Bệnh sinh|Cơ chế.*bệnh|Pathogenes|pathogen', "pathophysiology", 10),
        (r'Sinh lý|Physiology|chức năng.*sinh lý', "physiology", 10),
        (r'Dịch tễ|Epidemiology', "epidemiology", 10),
        (r'Phân loại|Classification|thể lâm sàng', "classification", 10),
        (r'Biểu hiện lâm sàng|Clinical manifestation', "clinical", 10),
        (r'Khám|Nội soi|Hình ảnh|CT scan|MRI|Chẩn đoán hình ảnh', "clinical", 10),
        (r'Chẩn đoán|Chẩn đoán phân biệt|Diagnosis', "diagnosis", 10),
        # Treatment sub-headings (specific before general)
        (r'SLIT|SCIT|Immunotherapy|Miễn dịch liệu pháp|Liệu pháp miễn dịch', "treatment", 10),
        (r'Chỉ định phẫu thuật|Chống chỉ định|Chỉ định điều trị|Chỉ định mổ', "treatment", 10),
        (r'Thuốc|Nhóm thuốc|Phác đồ điều trị|Liều|Step.up|Bậc điều trị', "treatment", 10),
        (r'Điều trị|Nội khoa|Ngoại khoa|Phẫu thuật|Phác đồ', "treatment", 10),
        (r'Nội dung chính|Nội dung trọng tâm|Nội dung', "clinical", 10),
        (r'Áp dụng lâm sàng', "clinical", 10),
        (r'Triệu chứng', "clinical", 8),
        (r'Clinical Pearls|⚠️|Cần nhớ|Điểm cần nhớ|Points cần nhớ', "pearls", 10),
        (r'Câu hỏi tự lượng giá|📋|CÂU HỎI|Câu hỏi', "questions", 10),
        (r'Tài liệu tham khảo|📖|References|TÀI LIỆU', "references", 10),
        (r'Nguyên nhân|Căn nguyên|Etiology', "pathophysiology", 8),
        (r'Yếu tố nguy cơ', "pathophysiology", 8),
        (r'Triệu chứng|Dấu hiệu|Signs|Symptoms', "clinical", 8),
        (r'Sai lầm thường gặp|Sai lầm', "misc", 8),
        (r'Điểm thi nội trú', "misc", 8),
    ]

    for line in lines:
        stripped = line.strip()
        if not stripped:
            continue

        # Check headings
        if stripped.startswith('## ') or stripped.startswith('### '):
            matched = False
            for pattern, cat, pri in heading_rules:
                if re.search(pattern, stripped, re.IGNORECASE):
                    current_cat = cat
                    current_priority = pri
                    matched = True
                    break
            if not matched:
                current_cat = "misc"
                current_priority = 1
            continue  # skip the heading line itself

        # Skip pure-emoji lines
        cleaned = EMOJI_RE.sub('', stripped).strip()
        if not cleaned:
            continue

        all_lines.append(stripped)

        # For lines not under a specific heading, try content-based classification
        if current_cat == "misc" or current_priority < 5:
            # Try to classify by content keywords
            content_rules = [
                (r'(nguyên nhân|căn nguyên|yếu tố nguy cơ|etiology|risk factor|cause)', "pathophysiology", 4),
                (r'(dịch tễ|tỷ lệ|prevalence|incidence)', "epidemiology", 4),
                (r'(phân loại|classification|type|thể|loại|giai đoạn|stage|grade)', "classification", 4),
                (r'(chẩn đoán|diagnosis|xét nghiệm|test|ct scan|mri)', "diagnosis", 4),
                (r'(điều trị|treatment|thuốc|liều|kháng sinh|corticoid|phẫu thuật|surgery|fess)', "treatment", 4),
                (r'(triệu chứng|chảy mũi|nghẹt|đau|sốt|khứu|chảy máu|ho|symptom)', "clinical", 3),
                (r'(khám|nội soi|dấu hiệu|sign|endoscop)', "clinical", 3),
                (r'(cần nhớ|quan trọng|pearl|chìa khóa)', "pearls", 4),
                (r'(câu hỏi|tự lượng giá)', "questions", 4),
            ]
            for pattern, cat, pri in content_rules:
                if re.search(pattern, cleaned, re.IGNORECASE):
                    if pri > current_priority:
                        current_cat = cat
                        current_priority = pri
                    break

        # Skip lines that are just table formatting
        if stripped.startswith('|') and re.match(r'\|[\s\-:]+\|', stripped):
            continue

        classified.setdefault(current_cat, []).append(stripped)

    return classified, all_lines


# ──────────────── CONTENT FILTERING ────────────────

def filter_by_keyword(lines, keywords, used_lines=None, exclude_keywords=None):
    """Filter lines matching any keyword, excluding already-used lines."""
    result = []
    for line in lines:
        if used_lines and line in used_lines:
            continue
        if exclude_keywords and any(kw in line.lower() for kw in exclude_keywords):
            continue
        if any((kw.search(line) if hasattr(kw, 'search') else kw in line.lower()) for kw in keywords):
            result.append(line)
    return result

def filter_unused(lines, used_lines):
    """Return lines not yet marked as used."""
    return [l for l in lines if l not in used_lines]


# ──────────────── CHAPTER-SPECIFIC DATA ────────────────

def get_knowledge_chain(ch_num):
    chains = {
        1:  ["Phát triển & Giải phẫu Mũi Xoang → Phức hợp OMC → Dẫn lưu xoang & Viêm xoang", "chapter-11.md"],
        2:  ["CT Lund-Mackay → Đánh giá mức độ VMX → Quyết định PT hay Nội khoa", "chapter-11.md"],
        3:  ["Sinh lý niêm mạc mũi → Rối loạn chức năng niêm mạc → Viêm mũi xoang mạn", "chapter-11.md"],
        6:  ["Viêm mũi dị ứng → Typ Th2 → Hen, viêm xoang, polyp mũi", "chapter-09.md"],
        7:  ["Viêm mũi không dị ứng → Chẩn đoán phân biệt với VMDƯ → Điều trị đặc hiệu", "chapter-06.md"],
        11: ["Chẩn đoán VMX → Phân loại EPOS → Điều trị theo endotype", "chapter-12.md"],
        15: ["Polyp mũi → VMX mạn có polyp → Corticoid, sinh phẩm, FESS", "chapter-12.md"],
        17: ["Nấm xoang AFRS → Allergic mucin → FESS + Corticoid", "chapter-15.md"],
        20: ["VMX kháng trị → Đánh giá nội khoa tối đa → Chỉ định FESS", "chapter-31.md"],
        24: ["Biến chứng VMX → Nội sọ / Ổ mắt → Xử trí cấp cứu", "chapter-42.md"],
        31: ["FESS chức năng → Mở OMC → Dẫn lưu xoang", "chapter-33.md"],
        38: ["FESS chỉnh sửa → Thất bại FESS lần đầu → Kỹ thuật chỉnh sửa", "chapter-31.md"],
        42: ["Biến chứng FESS → Tổn thương sàng mắt → Xử trí cấp cứu", "chapter-31.md"],
        46: ["U ác mũi xoang → Phân loại TNM → PT nội soi + Xạ trị", "chapter-44.md"],
        47: ["DCR nội soi → Giảm áp hốc mắt → Giải áp TK thị giác", "chapter-55.md"],
        49: ["PT vách ngăn + cuốn mũi → Cải thiện thông khí → Phẫu thuật chức năng", "chapter-31.md"],
        54: ["Chảy máu cam → Điểm mạch → Đốt cầm máu / Chèn ép", "chapter-42.md"],
        55: ["Giải phẫu nền sọ → Tiếp cận nội soi → PT u nền sọ", "chapter-58.md"],
        57: ["Rò DNT → Xác định vị trí → Vá nền sọ", "chapter-68.md"],
        68: ["Tái tạo nền sọ → Vạt NSF → Khuyết nền sọ phức tạp", "chapter-57.md"],
        69: ["Biến chứng PTNS nền sọ → DNT, viêm màng não → Xử trí", "chapter-68.md"],
    }
    return chains.get(ch_num, [])

def get_tags(ch_num):
    tags = ["#TMH", "#NoiTruTMH", "#Rhinology"]
    if ch_num <= 9: tags.append("#CoBan")
    elif ch_num <= 28: tags.append("#ViemXoang")
    elif ch_num <= 42: tags.append("#PhauThuatNoiSoi")
    elif ch_num <= 54: tags.append("#PhauThuatNangCao")
    else: tags.append("#NenSo")

    spec_tags = {
        1: "#GiaiPhau", 2: "#GiaiPhau", 3: "#GiaiPhau",
        6: "#DiUng", 7: "#DiUng", 8: "#DiUng",
        12: "#SinhPham", 15: "#Polyp", 17: "#Nam",
        44: "#UBuou", 46: "#UBuou", 54: "#ChayMauCam",
        47: "#NenSoMat", 57: "#NenSoMat", 58: "#NenSoMat",
        59: "#NenSoMat", 68: "#NenSoMat",
    }
    if ch_num in spec_tags:
        tags.append(spec_tags[ch_num])
    return " ".join(tags)

def get_chapter_type(ch_num):
    """Classify chapter type for algorithm generation."""
    if ch_num in (1, 2, 3, 55): return "anatomy"
    if ch_num in (6, 7, 8, 9): return "medical"
    if ch_num in (11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 23, 24): return "diagnosis_medical"
    if ch_num in (29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42): return "surgery"
    if ch_num in (44, 45, 46, 56): return "tumor"
    if ch_num in (47, 48, 49, 50, 51, 52, 53, 54): return "surgery_advanced"
    if ch_num in (57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69): return "skull_base"
    return "general"

def build_algorithm(ch_num, vi_title, sections):
    """Build a chapter-specific clinical algorithm."""
    ch_type = get_chapter_type(ch_num)
    tr_lines = sections.get("treatment", [])
    di_lines = sections.get("diagnosis", [])
    cl_lines = sections.get("clinical", [])

    # Check for specific content keywords
    has_surgery = any("phẫu thuật" in l.lower() or "fess" in l.lower() or "surgery" in l.lower() for l in tr_lines)
    has_imaging = any("ct" in l.lower() or "mri" in l.lower() or "scan" in l.lower() for l in di_lines + cl_lines)
    has_endoscopy = any("nội soi" in l.lower() or "endoscop" in l.lower() for l in cl_lines + di_lines)
    has_medication = any("thuốc" in l.lower() or "kháng sinh" in l.lower() or "corticoid" in l.lower() for l in tr_lines)
    has_biopsy = any("sinh thiết" in l.lower() or "biopsy" in l.lower() for l in di_lines + cl_lines)
    has_labs = any("xét nghiệm" in l.lower() or "máu" in l.lower() or "ige" in l.lower() for l in di_lines)

    if ch_type == "anatomy":
        return [
            "[Sơ đồ tiếp cận]",
            "│",
            "├── Cấu trúc giải phẫu",
            "│   ├── Mốc giải phẫu chính",
            "│   └── Liên quan với các cấu trúc lân cận",
            "│",
            "├── Chức năng sinh lý",
            "│   ├── Cơ chế bình thường",
            "│   └── Rối loạn → Bệnh lý",
            "│",
            "├── Ứng dụng lâm sàng",
            "│   ├── Thăm khám và đánh giá",
            "│   └── Liên hệ với hội chứng lâm sàng",
            "│",
            "└── Hình ảnh học",
            "    ├── Giải phẫu trên CT/MRI",
            "    └── Các biến thể giải phẫu thường gặp",
        ]

    elif ch_type == "medical":
        return [
            f"[Tiếp cận {vi_title}]",
            "│",
            "├── Lâm sàng",
            "│   ├── Hỏi bệnh sử: triệu chứng chính, thời gian, yếu tố khởi phát",
            "│   ├── Nội soi mũi: đánh giá niêm mạc, cuốn mũi, dịch tiết",
            "│   └── Đánh giá dị ứng: test lẩy da, IgE đặc hiệu",
            "│",
            "├── Cận lâm sàng" if has_labs or has_imaging else "├── Chẩn đoán xác định",
            "│   ├── Xét nghiệm: dị ứng, máu" if has_labs else "│   └── Dựa vào lâm sàng + nội soi",
            "│   └── Chẩn đoán hình ảnh (nếu cần)" if has_imaging else "",
            "│" if (has_labs or has_imaging) else "",
            "├── Thang điểm / Phân loại",
            "│   ├── Đánh giá mức độ nặng",
            "│   └── Phân loại giai đoạn",
            "│",
            "├── Điều trị",
            "│   ├── Nội khoa: thuốc, kiểm soát yếu tố nguy cơ",
            "│   ├── Theo dõi và tái khám",
            "│   └── Chuyển ngoại khoa nếu thất bại nội khoa" if has_surgery else "",
            "│" if has_surgery else "",
            "└── Giáo dục bệnh nhân",
            "    └── Dự phòng và kiểm soát bệnh lâu dài",
        ]

    elif ch_type == "diagnosis_medical":
        return [
            f"[Tiếp cận {vi_title}]",
            "│",
            "├── Triệu chứng lâm sàng",
            "│   ├── Triệu chứng cơ năng (mũi, mặt, họng, mắt)",
            "│   ├── Thời gian: cấp (<4 tuần) / bán cấp / mạn (>12 tuần)",
            "│   └── Yếu tố nguy cơ: dị ứng, hen, NSAID, miễn dịch",
            "│",
            "├── Nội soi mũi xoang" if has_endoscopy else "├── Thăm khám",
            "│   ├── Đánh giá niêm mạc, cuốn mũi, khe giữa",
            "│   ├── Polyp: độ 0–4 theo Lildholdt / Davos",
            "│   └── Dịch tiết: nhầy, mủ, máu, nấm",
            "│" if has_endoscopy else "│",
            "├── Cận lâm sàng" if has_imaging or has_labs else "├── Chẩn đoán xác định",
            "│   ├── CT scan xoang (Lund-Mackay)" if has_imaging else "",
            "│   ├── MRI (nếu nghi ngờ biến chứng / u)" if has_imaging else "",
            "│   ├── Xét nghiệm: máu, dị ứng, vi sinh" if has_labs else "",
            "│   └── Nội soi chẩn đoán + sinh thiết" if has_biopsy else "",
            "│" if (has_imaging or has_labs) else "",
            "├── Chẩn đoán phân biệt",
            "│   ├── Nguyên nhân mũi xoang",
            "│   └── Nguyên nhân ngoài mũi xoang (đau đầu, răng hàm mặt, mắt)",
            "│",
            "├── Điều trị nội khoa",
            "│   ├── Thuốc: corticoid xịt/rửa, kháng sinh, kháng viêm" if has_medication else "├── Điều trị",
            "│   ├── Kiểm soát yếu tố nền (dị ứng, hen, môi trường)",
            "│   └── Đánh giá sau 4–12 tuần điều trị",
            "│" if has_medication else "",
            "├── Chuyển phẫu thuật" if has_surgery else "",
            "│   └── FESS nếu thất bại nội khoa tối đa" if has_surgery else "",
            "│" if has_surgery else "",
            "└── Theo dõi dài hạn",
            "    └── Tái khám, nội soi định kỳ, kiểm soát tái phát",
        ]

    elif ch_type == "surgery":
        return [
            f"[Tiếp cận {vi_title}]",
            "│",
            "├── Trước mổ",
            "│   ├── Đánh giá chỉ định: thất bại nội khoa, biến chứng, u",
            "│   ├── Chẩn đoán hình ảnh: CT scan xoang, MRI nếu cần",
            "│   ├── Nội soi: đánh giá chi tiết giải phẫu và bệnh lý",
            "│   └── Chuẩn bị: corticoid trước mổ, kháng sinh nếu viêm",
            "│",
            "├── Trong mổ",
            "│   ├── Thiết lập: navigation, máy cắt, nội soi 0°/30°/45°/70°",
            "│   ├── Kỹ thuật: bảo tồn niêm mạc, cầm máu cẩn thận",
            "│   └── Xử trí biến chứng nếu có",
            "│",
            "├── Hậu phẫu",
            "│   ├── Nội soi làm sạch định kỳ",
            "│   ├── Thuốc: corticoid, kháng sinh, rửa mũi",
            "│   └── Theo dõi biến chứng: chảy máu, dính, hẹp lỗ thông",
            "│",
            "└── Dài hạn",
            "    ├── Kiểm soát bệnh nền (dị ứng, polyp, asthma)",
            "    └── Đánh giá kết quả và phát hiện tái phát",
        ]

    elif ch_type == "tumor":
        return [
            f"[Tiếp cận {vi_title}]",
            "│",
            "├── Lâm sàng",
            "│   ├── Triệu chứng: nghẹt mũi, chảy máu, đau, mờ mắt",
            "│   └── Thời gian: tiến triển từ từ hay nhanh",
            "│",
            "├── Nội soi + Sinh thiết",
            "│   ├── Đánh giá: vị trí, kích thước, mạch máu",
            "│   └── Sinh thiết nếu nghi ngờ",
            "│",
            "├── Chẩn đoán hình ảnh",
            "│   ├── CT scan: xâm lấn xương, vôi hóa",
            "│   └── MRI: phần mềm, màng não, nội sọ",
            "│",
            "├── Phân loại TNM / Giai đoạn",
            "│   └── Xác định giai đoạn → Kế hoạch điều trị",
            "│",
            "├── Điều trị",
            "│   ├── Phẫu thuật nội soi / mở",
            "│   ├── Xạ trị / Hóa trị (nếu cần)",
            "│   └── Đa mô thức: phẫu thuật + xạ trị ± hóa trị",
            "│",
            "└── Theo dõi: MRI định kỳ, phát hiện tái phát sớm",
        ]

    elif ch_type == "skull_base":
        return [
            f"[Tiếp cận {vi_title}]",
            "│",
            "├── Chẩn đoán",
            "│   ├── Lâm sàng: triệu chứng, cơ năng, thực thể",
            "│   ├── Nội soi: đánh giá vị trí và mức độ",
            "│   ├── CT scan nền sọ lát mỏng",
            "│   └── MRI: đánh giá phần mềm, màng não",
            "│",
            "├── Xác định vị trí",
            "│   ├── Nội soi +/- thuốc huỳnh quang (fluorescein)",
            "│   ├── CT cisternography / MRI cisternography",
            "│   └── Xét nghiệm dịch: beta-2 transferrin, beta-trace",
            "│",
            "├── Kế hoạch phẫu thuật",
            "│   ├── Lựa chọn đường tiếp cận nội soi",
            "│   ├── Dự kiến mức vá: vạt địa phương / vạt cuống mạch",
            "│   └── Dẫn lưu thắt lưng (nếu nguy cơ cao)",
            "│",
            "├── Xử trí",
            "│   ├── PT nội soi vá dò / cắt bỏ u",
            "│   ├── Tái tạo nền sọ: NSF, mỡ, fascia",
            "│   └── Kiểm soát áp lực nội sọ",
            "│",
            "└── Hậu phẫu",
            "    ├── Theo dõi tái phát: nội soi, beta-2 transferrin",
            "    ├── Tái khám định kỳ",
            "    └── Phát hiện và xử trí biến chứng muộn",
        ]

    else:
        return [
            f"[Tiếp cận {vi_title}]",
            "│",
            "├── Đánh giá ban đầu",
            "│   ├── Hỏi bệnh sử và khám lâm sàng",
            "│   └── Nội soi mũi xoang",
            "│",
            "├── Cận lâm sàng" if has_imaging or has_labs else "├── Chẩn đoán xác định",
            "│   ├── CT / MRI nếu cần" if has_imaging else "",
            "│   └── Xét nghiệm nếu có chỉ định" if has_labs else "",
            "│" if (has_imaging or has_labs) else "",
            "├── Chẩn đoán và phân loại",
            "│",
            "├── Điều trị",
            "│   ├── Nội khoa" if has_medication else "├── Điều trị",
            "│   └── Ngoại khoa (nếu thất bại nội khoa)" if has_surgery else "",
            "│" if has_medication else "",
            "└── Theo dõi và tái khám",
        ]


# ──────────────── SECTION BUILDERS ────────────────

def write_overview(L, vi_title, sections):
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


def write_objectives(L, sections, vi_title):
    L.append("## Mục tiêu học tập")
    L.append("")
    objs = sections.get("objectives", [])
    if objs:
        for b in fmt_bullets(objs):
            L.append(b)
            L.append("")
    else:
        L.append(f"* Nắm được kiến thức nền tảng về {vi_title.lower()}")
        L.append("* Hiểu cơ chế bệnh sinh và các yếu tố liên quan")
        L.append("* Biết cách tiếp cận chẩn đoán và điều trị")
        L.append("* Áp dụng vào thực hành lâm sàng Tai Mũi Họng")
    L.append(SEP)


def write_definitions(L, sections):
    """Write definitions section only if there is actual content."""
    defs = sections.get("definitions", [])
    # Check if we have real definition content
    real_defs = [d for d in defs if d.strip() and not d.strip().startswith('|')]
    if real_defs:
        L.append("## Định nghĩa")
        L.append("")
        L.append("!!! info \"Định nghĩa\"")
        for d in real_defs:
            cleaned = clean_text(d)
            if cleaned:
                L.append(f"    {cleaned}")
        L.append("")


def write_anatomy(L, sections):
    lines = sections.get("anatomy", [])
    filtered = [l for l in lines if not l.strip().startswith('#')]
    if not filtered:
        return
    L.append("## Giải phẫu")
    L.append("")
    L.append("??? info \"Giải phẫu liên quan\"")
    for line in filtered:
        cleaned = clean_text(line)
        if cleaned:
            L.append(f"    - {cleaned}")
    L.append("")
    L.append(SEP)


def write_physiology(L, sections):
    lines = sections.get("physiology", [])
    filtered = [l for l in lines if not l.strip().startswith('#')]
    if not filtered:
        return
    L.append("## Sinh lý")
    L.append("")
    L.append("??? info \"Sinh lý học\"")
    for line in filtered:
        cleaned = clean_text(line)
        if cleaned:
            L.append(f"    - {cleaned}")
    L.append("")
    L.append(SEP)


def write_pathophysiology(L, sections, used_lines):
    """Write pathophysiology section with collapsible admonition."""
    # Gather lines from multiple sources
    categories = ["pathophysiology", "clinical", "diagnosis"]
    all_relevant = []
    for cat in categories:
        all_relevant.extend(sections.get(cat, []))

    # Filter for lines matching specific pathophys keywords
    patho_keywords = [
        "nguyên nhân", "căn nguyên", "yếu tố nguy cơ", "cause", "etiology", "risk factor",
        "cơ chế", "mô học", "histology", "mô bệnh", "eosinophil", "viêm", "tế bào",
        "igE", "th2", "cytokine", "interleukin", "degranulation", "mediator",
        "histamine", "leukotriene", "prostaglandin", "protein", "receptor", "thụ thể",
        "giai đoạn", "tái cấu trúc", "remodeling", "mast", "basophil",
        "apc", "dendritic", "bệnh sinh", "pathogenes", "pathophysiology",
        "miễn dịch", "immune", "dị nguyên", "allergen", "đáp ứng", "response",
        "mũi", "xoang", "niêm mạc", "sinh thiết", "biopsy",
        "chức năng", "suy giảm", "tắc", "obstruct", "thông khí", "dẫn lưu",
        "mucociliary", "thanh thải",
    ]
    # Clinical/diagnosis/treatment lines that should NOT be in pathophysiology
    clinical_exclusions = [
        "nội soi mũi", "test lẩy da", "skin prick", "ct scan", "mri", "chụp ct", "chụp mri",
        "phân biệt", "chẩn đoán phân biệt", "khám mũi", "dấu hiệu thực thể",
        "tứ chứng", "hắt hơi", "chảy nước mũi", "ngứa mũi",
        "quầng thâm", "nếp ngang", "công thức máu", "bạch cầu ái toan",
        "hướng dẫn bệnh nhân", "tránh dị nguyên",
        "chỉ định phẫu thuật", "chống chỉ định", "thuốc:",
        "corticoid toàn thân", "kháng sinh", "kháng histamine",
        "điều trị bệnh đi kèm", "phẫu thuật vá", "phẫu thuật cắt",
        "triệu chứng:", "kèm:",
    ]

    patho_lines = []
    # First pass: lines explicitly tagged as pathophysiology
    for line in sections.get("pathophysiology", []):
        if line in used_lines:
            continue
        # Skip lines that look like clinical/diagnosis content
        line_lower = line.lower()
        if any(excl in line_lower for excl in clinical_exclusions):
            continue
        if any(kw in line_lower for kw in patho_keywords):
            patho_lines.append(line)
            used_lines.add(line)
        else:
            # Still include borderline lines (they were tagged as pathophys)
            patho_lines.append(line)
            used_lines.add(line)

    # Second pass: matching clinical/diagnosis lines (exclude overtly clinical content)
    for line in all_relevant:
        if line in used_lines:
            continue
        line_lower = line.lower()
        if any(excl in line_lower for excl in clinical_exclusions):
            continue
        if any(kw in line_lower for kw in patho_keywords):
            patho_lines.append(line)
            used_lines.add(line)

    if not patho_lines:
        return

    L.append("## Sinh lý bệnh")
    L.append("")
    L.append("??? info \"Cơ chế bệnh sinh\"")
    for line in patho_lines:
        cleaned = clean_text(line)
        if cleaned:
            L.append(f"    - {cleaned}")
    L.append("")
    L.append(SEP)


def write_epidemiology(L, sections, used_lines):
    """Write epidemiology section, skip if no content."""
    epi_lines = []
    for line in sections.get("epidemiology", []):
        if line not in used_lines:
            epi_lines.append(line)
            used_lines.add(line)

    # Also check clinical lines for epidemiology keywords
    for line in sections.get("clinical", []):
        if line not in used_lines and any(kw in line.lower() for kw in ["dịch tễ", "tỷ lệ", "prevalence", "incidence"]):
            epi_lines.append(line)
            used_lines.add(line)

    epi_lines = [clean_text(l) for l in epi_lines if clean_text(l)]
    if not epi_lines:
        return

    L.append("## Dịch tễ")
    L.append("")
    L.append("!!! tip \"Dịch tễ học\"")
    for line in epi_lines:
        L.append(f"    - {line}")
    L.append("")
    L.append(SEP)


def write_classification(L, sections):
    """Write classification section if there is actual content."""
    cl_lines = sections.get("classification", [])
    if not cl_lines:
        return
    # Filter out treatment/management lines that got misclassified
    treatment_kw = ["slit", "scit", "chỉ định", "chống chỉ định", "liều", "thuốc",
                    "điều trị", "phác đồ", "thời gian:", "tuần", "tháng"]
    real = []
    for l in cl_lines:
        cleaned = clean_text(l)
        if not cleaned:
            continue
        # Skip if it's clearly a treatment line
        if any(kw in l.lower() for kw in ["slit", "scit", "chống chỉ định", "liều:", "thuốc:"]):
            continue
        real.append(l)
    if not real:
        return

    L.append("## Phân loại")
    L.append("")
    L.append("=== \"Phân loại\"")
    L.append("")
    for line in real:
        L.append(f"    {line}")
        L.append("")
    L.append(SEP)


def write_clinical_manifestations(L, sections, used_lines):
    """Write clinical manifestations — only if there's actual remaining content."""
    all_cl = sections.get("clinical", [])

    # Subsection definitions
    subsections = [
        ("Triệu chứng", ["triệu chứng", "chảy mũi", "chảy nước", "nghẹt", "đau mặt", "đau đầu",
                         "sốt", "khứu", "chảy máu", re.compile(r'\bho\b', re.IGNORECASE), "symptom", "hắt hơi", "ngứa mũi",
                         "ngạt mũi", "tiết dịch", "chảy mủ", "đau nhức", "nhức đầu"]),
        ("Khám thực thể", ["khám", "thực thể", "sign", "dấu hiệu", "niêm mạc", "phù nề",
                           "polyp", "cuốn mũi", "mũi", "vào mũi", "nhìn", "sờ"]),
        ("Nội soi", ["nội soi", "endoscop"]),
        ("Hình ảnh học", ["ct", "mri", "scan", "x-quang", "hình ảnh", "chiếu", "chụp"]),
    ]

    # Check if any subsection has content
    has_any = False
    for _, keywords in subsections:
        if has_content(filter_by_keyword(all_cl, keywords, used_lines)):
            has_any = True
            break

    if not has_any:
        return

    L.append("## Biểu hiện lâm sàng")
    L.append("")

    for sub_name, keywords in subsections:
        matching = filter_by_keyword(all_cl, keywords, used_lines)
        if not matching:
            continue

        L.append(f"### {sub_name}")
        L.append("")
        for line in matching:
            cleaned = clean_text(line)
            if cleaned:
                L.append(f"* {cleaned}")
                L.append("")
            used_lines.add(line)

    L.append(SEP)


def write_diagnosis(L, sections, used_lines):
    """Write diagnosis section — only subsections with actual content."""
    all_cl = sections.get("clinical", [])
    all_di = sections.get("diagnosis", [])
    combined = all_cl + all_di

    subsections = [
        ("Khai thác bệnh sử", ["bệnh sử", "tiền sử", "hỏi", "history", "gia đình", "khai thác"]),
        ("Khám lâm sàng", ["khám lâm sàng", "lâm sàng:", "lâm sàng :", "dấu hiệu", "thực thể"]),
        ("Nội soi", ["nội soi", "endoscop"]),
        ("CT Scan", ["ct scan", "ct ", "chụp ct"]),
        ("MRI", ["mri", "cộng hưởng"]),
        ("Xét nghiệm", ["xét nghiệm", "test", "lab", "máu", "igE", "bạch cầu", "culture",
                        "kháng sinh đồ", "beta-2 transferrin", "beta-trace", "sinh thiết", "biopsy"]),
        ("Chẩn đoán phân biệt", ["chẩn đoán phân biệt", "phân biệt"]),
    ]

    has_any = False
    for sub_name, keywords in subsections:
        matching = filter_by_keyword(combined, keywords, used_lines)
        if matching:
            has_any = True
            break

    if not has_any:
        return

    L.append("## Chẩn đoán")
    L.append("")

    for sub_name, keywords in subsections:
        matching = filter_by_keyword(combined, keywords, used_lines)
        if not matching:
            continue
        L.append(f"### {sub_name}")
        L.append("")
        for line in matching:
            cleaned = clean_text(line)
            if cleaned:
                L.append(fmt_line(cleaned))
                L.append("")
            used_lines.add(line)

    L.append(SEP)


def write_treatment(L, sections, used_lines):
    """Write treatment section — each subsection only if it has content."""
    cl_lines = sections.get("clinical", [])
    tr_lines = sections.get("treatment", [])
    combined = cl_lines + tr_lines

    # No khoa (Medical)
    med_keywords = ["kháng sinh", "corticoid", "thuốc", "nội khoa", "xịt", "rửa mũi",
                   "kháng viêm", "kháng histamine", "kháng leukotriene", "steroid",
                   "medical", "acetazolamide", "dẫn lưu", "liều", "mg", "ngày",
                   "tuần", "tháng", "immunotherapy", "siti", "scit", "slit",
                   "miễn dịch", "sinh phẩm", "biotherap", "dupilumab", "omalizumab",
                   "mometasone", "fluticasone", "budesonide", "montelukast",
                   "cetirizine", "loratadine", "fexofenadine", "azelastine", "olopatadine"]
    med_lines = filter_by_keyword(combined, med_keywords, used_lines)

    # Also include explicit treatment lines not yet used
    for line in tr_lines:
        if line not in used_lines and line not in med_lines:
            med_lines.append(line)
            used_lines.add(line)

    # Ngoai khoa (Surgical)
    surg_keywords = ["phẫu thuật", "fess", "mổ", "surgery", "surgical", "cắt", "mở",
                     "vá", "tái tạo", "vạt", "flap", "stent", "nội soi",
                     "chỉ định", "chống chỉ định", "indication", "contraindic"]
    surg_lines = filter_by_keyword(combined, surg_keywords, used_lines)

    # Biến chứng phẫu thuật
    comp_keywords = ["biến chứng", "complication", "tai biến", "dò", "chảy máu sau mổ",
                     "viêm màng não", "tổn thương", "thủng"]

    # Theo dõi
    follow_keywords = ["theo dõi", "tái khám", "follow", "hậu phẫu", "postop",
                       "lịch", "tuần", "tháng", "định kỳ"]

    has_med = has_content(med_lines)
    has_surg = has_content(surg_lines)
    has_comp = has_content(filter_by_keyword(combined, comp_keywords, used_lines))
    has_follow = has_content(filter_by_keyword(combined, follow_keywords, used_lines))

    if not (has_med or has_surg or has_comp or has_follow):
        return

    L.append("## Điều trị")
    L.append("")

    if has_med:
        L.append("### Nội khoa")
        L.append("")
        for line in med_lines:
            cleaned = clean_text(line)
            if cleaned:
                L.append(fmt_line(cleaned))
                L.append("")
            used_lines.add(line)

    if has_surg:
        L.append("### Ngoại khoa")
        L.append("")
        for line in surg_lines:
            cleaned = clean_text(line)
            if cleaned:
                L.append(fmt_line(cleaned))
                L.append("")
            used_lines.add(line)

    # Surgical complications
    comp_lines = filter_by_keyword(combined, comp_keywords, used_lines)
    if has_content(comp_lines):
        L.append("#### Biến chứng")
        L.append("")
        L.append("!!! danger \"Biến chứng có thể gặp\"")
        for line in comp_lines:
            cleaned = clean_text(line)
            if cleaned:
                L.append(f"    - {cleaned}")
                used_lines.add(line)
        L.append("")

    # Follow-up
    follow_lines = filter_by_keyword(combined, follow_keywords, used_lines)
    if has_content(follow_lines):
        L.append("### Theo dõi")
        L.append("")
        for line in follow_lines:
            cleaned = clean_text(line)
            if cleaned:
                L.append(fmt_line(cleaned))
                L.append("")
            used_lines.add(line)

    L.append(SEP)


def write_algorithm(L, ch_num, vi_title, sections):
    """Write chapter-specific algorithm."""
    L.append("## Thuật toán tiếp cận")
    L.append("")
    L.append("```")

    algo_lines = build_algorithm(ch_num, vi_title, sections)
    for al in algo_lines:
        if al:  # skip empty lines from conditional branches
            L.append(al)
    L.append("```")
    L.append(SEP)


def write_tables(L, sections, source_text):
    """Write important tables if extracted from source."""
    tables = extract_tables(source_text)
    if tables:
        L.append("## Bảng quan trọng")
        L.append("")
        for t in tables[:3]:
            L.append(t)
            L.append("")
        L.append(SEP)


def write_pearls(L, sections, used_lines):
    """Write clinical pearls as admonitions."""
    pl_lines = sections.get("pearls", [])
    cl_lines = sections.get("clinical", [])

    pearls = []
    for line in pl_lines:
        if line not in used_lines:
            pearls.append(line)
            used_lines.add(line)

    # If no pearls section found, try to extract from clinical
    if not pearls:
        for line in cl_lines:
            if line not in used_lines and any(kw in line.lower() for kw in ["quan trọng", "cần nhớ", "lưu ý", "chú ý", "important", "key", "note", "pearl"]):
                pearls.append(line)
                used_lines.add(line)
                if len(pearls) >= 5:
                    break

    if not pearls:
        return

    L.append("## Clinical Pearls")
    L.append("")
    L.append("!!! tip \"Clinical Pearls\"")
    for line in pearls:
        cleaned = clean_text(line)
        if cleaned:
            L.append(f"    - {cleaned}")
    L.append("")
    L.append(SEP)


def write_common_mistakes(L, sections, used_lines):
    """Write chapter-specific common mistakes, skip if no relevant content."""
    cl_lines = sections.get("clinical", [])
    tr_lines = sections.get("treatment", [])

    mistakes = []
    for line in cl_lines + tr_lines:
        if line not in used_lines and any(kw in line.lower() for kw in ["sai lầm", "thường gặp", "cần tránh", "avoid", "caution", "cảnh báo", "lưu ý quan trọng", "chú ý"]):
            cleaned = clean_text(line)
            if cleaned:
                mistakes.append(cleaned)

    if not mistakes:
        return

    L.append("## Những sai lầm thường gặp")
    L.append("")
    L.append("!!! warning \"Sai lầm thường gặp\"")
    for m in mistakes[:5]:
        L.append(f"    - {m}")
    L.append("")
    L.append(SEP)


def write_exam_points(L, sections, used_lines):
    """Write exam points — extract from ALL chapter content, regardless of prior usage."""
    # Collect lines from ALL sections — we want the best content, not leftovers
    all_section_types = ["pearls", "clinical", "treatment", "pathophysiology",
                         "classification", "diagnosis", "anatomy", "physiology",
                         "epidemiology", "definitions"]
    candidates = []
    for st in all_section_types:
        lines = sections.get(st, [])
        for line in lines:
            cleaned = clean_text(line)
            if cleaned and len(cleaned) > 15:
                # Deduplicate by content
                if cleaned not in candidates:
                    candidates.append(cleaned)

    # Prioritize: lines from pearls/clinical first, then treatment, then rest
    prioritized = []
    seen = set()
    for role in ["pearls", "clinical", "treatment"]:
        for line in sections.get(role, []):
            cleaned = clean_text(line)
            if cleaned and len(cleaned) > 15 and cleaned not in seen:
                prioritized.append(cleaned)
                seen.add(cleaned)

    for cleaned in candidates:
        if cleaned not in seen:
            prioritized.append(cleaned)
            seen.add(cleaned)

    remember_points = prioritized[:6]
    if not remember_points:
        return

    L.append("## Điểm thi nội trú")
    L.append("")
    L.append("!!! abstract \"Điểm thi nội trú\"")
    L.append("")
    L.append("    === \"Cần nhớ\"")
    L.append("")
    for rp in remember_points:
        L.append(f"        - {rp}")
    L.append("")

    # Generate specific frequently-asked topics based on chapter content
    cl_lines = sections.get("clinical", [])
    tr_lines = sections.get("treatment", [])
    pa_lines = sections.get("pathophysiology", [])
    all_text = " ".join(cl_lines + tr_lines + pa_lines).lower()

    faq_topics = []
    if "chẩn đoán" in all_text or "phân loại" in all_text:
        faq_topics.append("Phân loại và tiêu chuẩn chẩn đoán")
    if "chỉ định" in all_text or "điều trị" in all_text:
        faq_topics.append("Chỉ định và nguyên tắc điều trị")
    if "biến chứng" in all_text:
        faq_topics.append("Biến chứng và cách xử trí")
    if "giải phẫu" in all_text or "cấu trúc" in all_text:
        faq_topics.append("Các mốc giải phẫu quan trọng")
    if "nguyên nhân" in all_text or "căn nguyên" in all_text or "yếu tố nguy cơ" in all_text:
        faq_topics.append("Căn nguyên và yếu tố nguy cơ")
    if "phẫu thuật" in all_text:
        faq_topics.append("Chỉ định và kỹ thuật phẫu thuật")
    if "chống chỉ định" in all_text:
        faq_topics.append("Chống chỉ định và tai biến")

    if faq_topics:
        L.append("    === \"Hay hỏi\"")
        L.append("")
        for ft in faq_topics[:5]:
            L.append(f"        - {ft}")
        L.append("")
    L.append("")
    L.append(SEP)


def write_summary(L, ch_num, vi_title, sections):
    """Write one-page summary."""
    objs = sections.get("objectives", [])
    tr_lines = sections.get("treatment", [])
    cl_lines = sections.get("clinical", [])
    pl_lines = sections.get("pearls", [])
    key_count = len(tr_lines) + len(cl_lines) + len(pl_lines)
    overview_points = []
    for b in objs:
        cleaned = re.sub(r'^\d+\.\s*', '', b).strip()
        if cleaned:
            overview_points.append(cleaned.lower())

    L.append("## One-Page Summary")
    L.append("")
    L.append("!!! quote \"Tóm tắt Chương {num}\"".format(num=ch_num))
    L.append(f"    **{vi_title}** — {len(objs)} mục tiêu, {key_count} nội dung lâm sàng.")
    if overview_points:
        L.append(f"    Trọng tâm: {', '.join(overview_points[:2])}.")
    L.append("")
    L.append(SEP)


def write_knowledge_links(L, ch_num, vi_title):
    """Write knowledge chain and cross-links."""
    L.append("## Liên kết kiến thức")
    L.append("")
    chain = get_knowledge_chain(ch_num)
    if chain:
        L.append(f"* {chain[0]}")
    else:
        L.append(f"* {vi_title} → Liên kết với các chương liên quan → Tra cứu chéo")
    L.append("")
    L.append("### Liên kết đến các chương")
    L.append("")

    if ch_num <= 9:
        L.append("* [Chương 1: Giải phẫu Mũi Xoang](chapter-01.md) — Kiến thức nền tảng")
        L.append("* [Chương 11: Chẩn đoán VMX](chapter-11.md) — Áp dụng chẩn đoán")
        if ch_num >= 6:
            L.append("* [Chương 8: Test dị ứng và MD Liệu pháp](chapter-08.md) — Dị ứng")
    elif ch_num <= 28:
        L.append("* [Chương 1: Giải phẫu Mũi Xoang](chapter-01.md) — Nền tảng giải phẫu")
        L.append("* [Chương 31: FESS](chapter-31.md) — Phẫu thuật nội soi chức năng")
        if ch_num == 24:
            L.append("* [Chương 42: Biến chứng PTNS Xoang](chapter-42.md) — Biến chứng liên quan")
    elif ch_num <= 42:
        L.append("* [Chương 11: Chẩn đoán VMX](chapter-11.md) — Tiền phẫu chẩn đoán")
        L.append("* [Chương 40: Hậu phẫu](chapter-40.md) — Chăm sóc sau mổ")
        if ch_num == 42:
            L.append("* [Chương 24: Biến chứng VMX](chapter-24.md) — Biến chứng nội sọ")
    elif ch_num <= 54:
        L.append("* [Chương 31: FESS](chapter-31.md) — Nền tảng phẫu thuật")
        L.append("* [Chương 55: Giải phẫu nền sọ](chapter-55.md) — Giải phẫu liên quan")
    else:
        L.append("* [Chương 1: Giải phẫu Mũi Xoang](chapter-01.md) — Giải phẫu nền tảng")
        L.append("* [Chương 68: Tái tạo nền sọ](chapter-68.md) — Kỹ thuật vá nền sọ")
    L.append(SEP)


def write_questions(L, sections):
    """Write questions if present."""
    qs_lines = sections.get("questions", [])
    if not qs_lines:
        return

    L.append("## Câu hỏi tự lượng giá")
    L.append("")
    L.append("??? example \"Câu hỏi ôn tập\"")
    for line in qs_lines:
        cleaned = clean_text(line)
        if cleaned:
            L.append(f"    - {cleaned}")
    L.append("")
    L.append(SEP)


def write_references(L, sections):
    """Write references if present."""
    rf_lines = sections.get("references", [])
    if not rf_lines:
        return

    L.append("## Tài liệu tham khảo")
    L.append("")
    for line in rf_lines:
        cleaned = clean_text(line)
        if cleaned:
            L.append(f"- {cleaned}")
    L.append("")


# ──────────────── MAIN GENERATOR ────────────────

def generate_chapter(ch_num, week_dir, source_prefix, vi_title):
    source_text = read_source(week_dir, source_prefix)
    sections, _ = classify_content(source_text)

    used_lines = set()
    L = []

    # Header
    L.append(f"# Chương {ch_num}: {vi_title}")
    L.append("")
    L.append(f"> **Tên gốc:** {source_prefix}")
    L.append("")

    # Sections
    write_overview(L, vi_title, sections)
    write_objectives(L, sections, vi_title)

    # Compact definition + epidemiology (as admonitions, no empty tables)
    write_definitions(L, sections)
    write_epidemiology(L, sections, used_lines)
    write_classification(L, sections)

    # Core content (collapsible)
    write_pathophysiology(L, sections, used_lines)
    write_anatomy(L, sections)
    write_physiology(L, sections)

    # Clinical
    write_clinical_manifestations(L, sections, used_lines)
    write_diagnosis(L, sections, used_lines)
    write_treatment(L, sections, used_lines)
    write_algorithm(L, ch_num, vi_title, sections)
    write_tables(L, sections, source_text)

    # Reference sections
    write_pearls(L, sections, used_lines)
    write_common_mistakes(L, sections, used_lines)
    write_exam_points(L, sections, used_lines)
    write_summary(L, ch_num, vi_title, sections)
    write_knowledge_links(L, ch_num, vi_title)
    write_questions(L, sections)
    write_references(L, sections)

    # Tags
    L.append(SEP)
    L.append("## Tags")
    L.append("")
    L.append(get_tags(ch_num))
    L.append("")

    output = "\n".join(L)
    # Clean up multiple blank lines
    output = re.sub(r'\n{4,}', '\n\n\n', output)
    return output


def main():
    total = len(CHAPTERS)
    for i, (ch_num, week_dir, source_prefix, vi_title) in enumerate(CHAPTERS, 1):
        md = generate_chapter(ch_num, week_dir, source_prefix, vi_title)
        output_path = OUTPUT_DIR / f"chapter-{ch_num:02d}.md"
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(md)
        print(f"  [{i:2d}/{total}] Chương {ch_num:02d}: {vi_title} ({len(md)} chars)")

    print(f"\nXong! Đã tạo {total} chapter trong {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
