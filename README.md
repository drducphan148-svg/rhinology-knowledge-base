# Rhinology 2nd Edition — Kiến thức Tai Mũi Họng

> Hệ thống kiến thức Tai Mũi Họng dành cho bác sĩ nội trú — Dịch thuật và biên soạn từ Rhinology 2nd Edition (ENT resident knowledge base)

---

## 📚 Giới thiệu

Dự án này biên soạn nội dung từ sách **Rhinology 2nd Edition** thành một website tra cứu toàn diện bằng tiếng Việt, với 69 chương bao phủ toàn bộ kiến thức về Mũi Xoang dành cho bác sĩ nội trú Tai Mũi Họng.

Mỗi chương được cấu trúc theo template chuẩn:
- Tổng quan (Overview)
- Mục tiêu học tập (Learning Objectives)
- Định nghĩa & Phân loại (Definitions & Classification)
- Giải phẫu liên quan (Relevant Anatomy)
- Sinh lý bệnh (Pathophysiology)
- Chẩn đoán (Diagnosis)
- Điều trị Nội khoa (Medical Management)
- Điều trị Ngoại khoa (Surgical Management)
- Các sai lầm thường gặp (Common Mistakes)
- Liên kết kiến thức (Knowledge Links)
- Tài liệu tham khảo (References)

## 🌐 Website

Trang web được xây dựng với [MkDocs Material](https://squidfunk.github.io/mkdocs-material/) và triển khai trên **Cloudflare Pages**.

👉 **URL:** [https://rhinology-vn.pages.dev](https://rhinology-vn.pages.dev)

## 🚀 Tính năng

- ✅ 69 chương đầy đủ từ Rhinology 2nd Edition
- ✅ Nội dung song ngữ (tiếng Việt với thuật ngữ tiếng Anh)
- ✅ Tìm kiếm toàn văn (hỗ trợ tiếng Việt và tiếng Anh)
- ✅ Chế độ tối / sáng
- ✅ Bảng tra cứu nhanh (glossary, TNM, Lund-Mackay, polyp grading)
- ✅ Responsive — hoạt động tốt trên mọi thiết bị
- ✅ Tự động triển khai qua GitHub → Cloudflare Pages

## 🛠️ Phát triển tại địa phương

### Yêu cầu

- Python 3.11+
- pip

### Cài đặt

```bash
# Clone repo
git clone https://github.com/drducphan148-svg/rhinology-knowledge-base.git
cd rhinology-knowledge-base

# Tạo virtual environment (khuyến nghị)
python3 -m venv .venv
source .venv/bin/activate

# Cài đặt dependencies
pip install -r requirements.txt
```

### Chạy dev server

```bash
python -m mkdocs serve
```

Mở trình duyệt tại `http://127.0.0.1:8000`.

### Build tĩnh

```bash
python -m mkdocs build
```

Kết quả build được lưu trong thư mục `site/`.

## ☁️ Triển khai lên Cloudflare Pages

Dự án sử dụng **GitHub Actions** để tự động build và deploy lên Cloudflare Pages mỗi khi có push lên nhánh `main`.

### Cấu hình lần đầu (một lần duy nhất):

1. **Truy cập** [Cloudflare Dashboard → Pages](https://dash.cloudflare.com/?to=/:account/pages)
2. **Chọn "Create a project" → "Connect to Git"**
3. **Kết nối GitHub account** và chọn repo `drducphan148-svg/rhinology-knowledge-base`
4. **Cấu hình build** (sẽ tự động được phát hiện):
   - **Build command:** `python -m mkdocs build`
   - **Build output directory:** `site`
5. Nhấn **"Save and Deploy"**

Sau lần đầu, mọi commit lên `main` sẽ tự động build và deploy.

### (Cách khác) Dùng GitHub Actions workflow

Nếu muốn dùng GitHub Actions thay vì Cloudflare tích hợp sẵn:

1. Tạo **Cloudflare API Token** (Permissions: `Cloudflare Pages -- Edit`)
2. Thêm vào GitHub Secrets với tên `CLOUDFLARE_API_TOKEN`
3. Thêm `CF_ACCOUNT_ID` vào GitHub Secrets (lấy từ URL Cloudflare Dashboard)
4. Push lên `main` — workflow sẽ tự động chạy

## 📄 Giấy phép

**Rhinology Knowledge Base** © 2024-2026 Phan Đức.

Nội dung trong kho lưu trữ này được cấp phép theo **Giấy phép Creative Commons Attribution-NonCommercial 4.0 Quốc tế (CC BY-NC 4.0)**.

Bạn được quyền:
- **Chia sẻ** — sao chép và phân phối tài liệu dưới bất kỳ hình thức nào
- **Phối lại** — tùy chỉnh, biến đổi và xây dựng dựa trên tài liệu

Với các điều kiện sau:
- **Ghi công** — phải cung cấp thông tin về tác giả và dẫn đến giấy phép
- **Phi thương mại** — không được sử dụng tài liệu cho mục đích thương mại

Xem toàn văn giấy phép tại [LICENSE](./LICENSE) hoặc [creativecommons.org/licenses/by-nc/4.0/](https://creativecommons.org/licenses/by-nc/4.0/legalcode.vi).

> **Lưu ý:** Nội dung được biên soạn và dịch thuật từ *Rhinology 2nd Edition* nhằm mục đích giáo dục cho bác sĩ nội trú Tai Mũi Họng. Vui lòng tôn trọng bản quyền của tác giả gốc.

## 📂 Cấu trúc thư mục

```
Book_Knowledge_Base/
├── docs/
│   ├── index.md                 # Trang chủ
│   ├── chapter-01.md ... 69.md  # Các chương
│   ├── glossary.md              # Bảng thuật ngữ
│   ├── tnm-classification.md    # TNM classification
│   ├── lund-mackay-score.md     # Lund-Mackay score
│   ├── polyp-grading.md         # Polyp grading
│   ├── stylesheets/
│   │   └── extra.css            # Tùy chỉnh CSS
│   └── images/                  # Hình ảnh
├── scripts/
│   └── generate_v2.py           # Script sinh nội dung
├── mkdocs.yml                   # Cấu hình MkDocs
├── requirements.txt             # Python dependencies
└── README.md
```

## 🤝 Đóng góp

Đây là dự án giáo dục cá nhân. Nếu bạn phát hiện lỗi hoặc muốn đóng góp, vui lòng tạo [Issue](https://github.com/drducphan148-svg/rhinology-knowledge-base/issues) hoặc [Pull Request](https://github.com/drducphan148-svg/rhinology-knowledge-base/pulls).
