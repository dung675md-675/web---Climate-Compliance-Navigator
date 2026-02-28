# 🌿 Climate Compliance Navigator

**MVP v1.0** — Công cụ tra cứu ESG thông minh cho doanh nghiệp xuất khẩu Việt Nam.

---

## 📋 Tổng quan

Climate Compliance Navigator giúp doanh nghiệp xuất khẩu nhanh chóng:
- 🔍 **Tra cứu** các quy định môi trường theo ngành hàng và thị trường
- ✅ **Tạo Checklist** các công việc cần hoàn thành để đạt chuẩn ESG
- ⚠️ **Nhận cảnh báo** rủi ro pháp lý được phân loại theo mức độ nghiêm trọng

### Phạm vi MVP hiện tại
| Ngành hàng | Thị trường |
|-----------|-----------|
| Dệt may   | EU, Mỹ, Nhật |
| Nông sản  | EU, Mỹ, Nhật |

---

## 🚀 Hướng dẫn cài đặt & Chạy ứng dụng

### Yêu cầu hệ thống
- Python 3.9 trở lên
- pip (Python package manager)

### Bước 1: Clone hoặc giải nén dự án

```bash
# Nếu dùng git
git clone <repo-url>
cd climate-compliance-navigator

# Hoặc giải nén file ZIP
unzip climate-compliance-navigator.zip
cd climate-compliance-navigator
```

### Bước 2: Tạo môi trường ảo (khuyến nghị)

```bash
# Tạo virtual environment
python -m venv venv

# Kích hoạt (macOS/Linux)
source venv/bin/activate

# Kích hoạt (Windows)
venv\Scripts\activate
```

### Bước 3: Cài đặt thư viện

```bash
pip install -r requirements.txt
```

### Bước 4: Chạy ứng dụng

```bash
streamlit run app.py
```

Ứng dụng sẽ tự động mở tại: **http://localhost:8501**

---

## 📁 Cấu trúc dự án

```
climate-compliance-navigator/
│
├── app.py                    # 🏠 Entry point - Giao diện chính Streamlit
│
├── data/
│   ├── __init__.py
│   └── regulations.py        # 📊 Database quy định ESG (dễ mở rộng)
│
├── modules/                  # 🔧 Module mở rộng (phát triển tiếp)
│
├── requirements.txt          # 📦 Danh sách thư viện
└── README.md                 # 📖 Tài liệu này
```

---

## 🔧 Hướng dẫn mở rộng

### Thêm ngành hàng mới

Mở file `data/regulations.py` và thêm entry mới vào dict `REGULATIONS`:

```python
("Điện tử", "EU"): {
    "regulations": [
        {
            "name": "EU Battery Regulation",
            "code": "EU 2023/1542",
            "description": "Quy định pin và ắc quy - yêu cầu carbon footprint",
            "effective_date": "2024-08-17",
            "severity": "high",
            "link": "https://...",
        },
    ],
    "checklist": [...],
    "risk_alerts": [...],
}
```

Sau đó thêm vào danh sách:
```python
INDUSTRIES = ["Dệt may", "Nông sản", "Điện tử"]  # Thêm vào đây
```

### Thêm thị trường mới

```python
MARKETS = ["EU", "Mỹ", "Nhật", "Hàn Quốc"]  # Thêm vào đây
```

---

## 🌐 Triển khai lên Production (Streamlit Cloud)

### Option 1: Streamlit Community Cloud (Miễn phí)

1. Push code lên GitHub repository
2. Truy cập [share.streamlit.io](https://share.streamlit.io)
3. Kết nối GitHub và chọn repo
4. Set `app.py` là file chính
5. Deploy!

### Option 2: Docker

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 8501
CMD ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

```bash
docker build -t climate-navigator .
docker run -p 8501:8501 climate-navigator
```

### Option 3: Heroku / Railway / Render

Thêm `Procfile`:
```
web: streamlit run app.py --server.port=$PORT --server.address=0.0.0.0
```

---

## 🗺️ Roadmap phát triển

- [ ] **v1.1**: Thêm ngành Gỗ & Nội thất, Thủy sản
- [ ] **v1.2**: Export checklist ra PDF/Excel
- [ ] **v1.3**: Theo dõi tiến độ checklist với tài khoản người dùng
- [ ] **v2.0**: API integration với EUR-Lex, CBP.gov để cập nhật quy định tự động
- [ ] **v2.1**: AI chatbot tư vấn tuân thủ ESG

---

## 📞 Hỗ trợ

- 📧 Email: support@climatenavigator.vn
- 📄 Lưu ý: Dữ liệu mang tính tham khảo. Vui lòng tham vấn chuyên gia pháp lý ESG để có tư vấn chính thức.

---

*Made with ❤️ for Vietnamese Exporters | Climate Compliance Navigator MVP v1.0*
