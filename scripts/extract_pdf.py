#!/usr/bin/env python3
"""
Công cụ trích xuất nội dung từ PDF và tạo file Markdown
cho Book_Knowledge_Base - Tai Mũi Họng
"""
import fitz
import re
import os
import sys

def extract_text_from_pdf(pdf_path):
    """Trích xuất toàn bộ text từ PDF"""
    doc = fitz.open(pdf_path)
    full_text = []
    for page_num in range(doc.page_count):
        page = doc[page_num]
        text = page.get_text()
        full_text.append(text)
    doc.close()
    return "\n".join(full_text)

def clean_text(text):
    """Làm sạch text, loại bỏ header/footer không cần thiết"""
    # Loại bỏ số trang đơn lẻ
    text = re.sub(r'\n\d+\n', '\n', text)
    return text

def extract_chapter_info(text):
    """Trích xuất thông tin chapter từ text"""
    lines = text.strip().split('\n')
    
    # Tìm tên chapter (thường là dòng đầu tiên)
    chapter_name = lines[0].strip() if lines else ""
    
    # Tìm tác giả
    authors = ""
    for i, line in enumerate(lines):
        if i > 0 and len(line.strip()) > 5 and not line.startswith('Abstract') and not line.startswith('Keywords'):
            if i == 1:
                authors = line.strip()
            break
    
    # Tìm Abstract
    abstract = ""
    in_abstract = False
    for line in lines:
        if line.strip() == 'Abstract':
            in_abstract = True
            continue
        if in_abstract:
            if line.strip().startswith('Keywords') or line.strip().startswith('1.'):
                break
            abstract += line.strip() + " "
    
    return chapter_name, authors, abstract.strip()

def pdf_to_markdown(pdf_path, output_path, chapter_num, vietnamese_title):
    """Chuyển đổi PDF sang markdown với cấu trúc template"""
    
    # Trích xuất text
    raw_text = extract_text_from_pdf(pdf_path)
    raw_text = clean_text(raw_text)
    
    chapter_name, authors, abstract = extract_chapter_info(raw_text)
    
    # Tạo frontmatter
    md = f"""---
title: "{vietnamese_title}"
chapter: {chapter_num}
original_title: "{chapter_name}"
authors: "{authors}"
tags: [TMH, NoiTruTMH]
---

# {vietnamese_title}

> **Tên gốc:** {chapter_name}  
> **Tác giả:** {authors}

⸻

## Tổng quan

{abstract}

⸻

## Mục tiêu học tập

* Nắm được giải phẫu và chức năng liên quan
* Hiểu cơ chế bệnh sinh
* Biết cách chẩn đoán và điều trị
* Áp dụng vào lâm sàng

⸻

## Định nghĩa

| Thuật ngữ | Định nghĩa |
|-----------|------------|

⸻

## Giải phẫu

⸻

## Sinh lý

⸻

## Sinh lý bệnh

⸻

## Dịch tễ

⸻

## Phân loại

⸻

## Biểu hiện lâm sàng

### Triệu chứng

### Khám thực thể

### Nội soi

### Hình ảnh học

⸻

## Chẩn đoán

### Khai thác bệnh sử

### Khám lâm sàng

### Nội soi

### CT Scan

### MRI

### Xét nghiệm

### Chẩn đoán phân biệt

#### Thường gặp

#### Quan trọng

#### Không được bỏ sót

⸻

## Điều trị

### Nội khoa

### Ngoại khoa

#### Chỉ định

#### Chống chỉ định

#### Biến chứng

### Theo dõi

⸻

## Thuật toán tiếp cận

⸻

## Hình ảnh quan trọng

⸻

## Bảng quan trọng

⸻

## Clinical Pearls

* 

⸻

## Những sai lầm thường gặp

* 

⸻

## Điểm thi nội trú

### Cần nhớ

### Hay hỏi

### Dễ quên

⸻

## One-Page Summary

⸻

## Liên kết kiến thức

⸻

## Tags

#TMH #NoiTruTMH #Rhinology
"""
    
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(md)
    
    return md

def main():
    if len(sys.argv) < 3:
        print("Usage: python extract_pdf.py <pdf_path> <output_path> <chapter_num> <vietnamese_title>")
        return
    
    pdf_path = sys.argv[1]
    output_path = sys.argv[2]
    chapter_num = sys.argv[3]
    vietnamese_title = sys.argv[4] if len(sys.argv) > 4 else ""
    
    pdf_to_markdown(pdf_path, output_path, chapter_num, vietnamese_title)
    print(f"Done: {output_path}")

if __name__ == "__main__":
    main()
