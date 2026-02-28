"""
ESG Regulations Database
Centralized data store for climate compliance regulations by industry and market.
"""

REGULATIONS = {
    ("Dệt may", "EU"): {
        "regulations": [
            {
                "name": "CBAM (Carbon Border Adjustment Mechanism)",
                "code": "EU 2023/956",
                "description": "Cơ chế điều chỉnh carbon biên giới - áp thuế carbon cho hàng nhập khẩu",
                "effective_date": "2026-01-01",
                "severity": "high",
                "link": "https://taxation-customs.ec.europa.eu/carbon-border-adjustment-mechanism_en",
            },
            {
                "name": "EUDR (EU Deforestation Regulation)",
                "code": "EU 2023/1115",
                "description": "Quy định chống phá rừng - yêu cầu truy xuất nguồn gốc chuỗi cung ứng",
                "effective_date": "2025-12-30",
                "severity": "high",
                "link": "https://environment.ec.europa.eu/topics/forests/deforestation/regulation-deforestation-free-products_en",
            },
            {
                "name": "ESRS S1 - Lao động trong chuỗi giá trị",
                "code": "ESRS 2023",
                "description": "Tiêu chuẩn báo cáo bền vững châu Âu về quyền lao động",
                "effective_date": "2024-01-01",
                "severity": "medium",
                "link": "https://www.efrag.org/",
            },
            {
                "name": "REACH (Hóa chất độc hại)",
                "code": "EC 1907/2006",
                "description": "Kiểm soát hóa chất nguy hiểm trong sản phẩm dệt may",
                "effective_date": "Hiện hành",
                "severity": "high",
                "link": "https://echa.europa.eu/regulations/reach/understanding-reach",
            },
        ],
        "checklist": [
            {"task": "Đăng ký tài khoản CBAM Registry trên EU", "category": "Pháp lý", "priority": "Cao"},
            {"task": "Tính toán lượng phát thải carbon nhúng (embedded carbon) trong sản phẩm", "category": "Môi trường", "priority": "Cao"},
            {"task": "Kiểm toán nhà cung cấp về tiêu chuẩn lao động (ILO Core Conventions)", "category": "Xã hội", "priority": "Cao"},
            {"task": "Xây dựng hệ thống truy xuất nguồn gốc nguyên liệu thô (cotton, viscose)", "category": "Chuỗi cung ứng", "priority": "Cao"},
            {"task": "Kiểm tra danh sách hóa chất bị hạn chế theo REACH/SVHC", "category": "Sản phẩm", "priority": "Trung bình"},
            {"task": "Chuẩn bị báo cáo ESG theo chuẩn ESRS", "category": "Báo cáo", "priority": "Trung bình"},
            {"task": "Chứng nhận GRS (Global Recycled Standard) hoặc GOTS", "category": "Chứng nhận", "priority": "Trung bình"},
            {"task": "Lập kế hoạch giảm phát thải Scope 3", "category": "Môi trường", "priority": "Thấp"},
        ],
        "risk_alerts": [
            {"level": "red", "message": "CBAM chính thức áp thuế từ 01/2026 - nguy cơ tăng chi phí 5-15% nếu không chuẩn bị"},
            {"level": "red", "message": "EUDR có thể từ chối lô hàng nếu không có dữ liệu truy xuất nguồn gốc"},
            {"level": "yellow", "message": "Báo cáo ESRS bắt buộc từ 2025 cho doanh nghiệp lớn, 2026 cho SME"},
        ],
    },
    ("Dệt may", "Mỹ"): {
        "regulations": [
            {
                "name": "UFLPA (Uyghur Forced Labor Prevention Act)",
                "code": "PL 117-78",
                "description": "Cấm nhập khẩu hàng hóa sản xuất từ Tân Cương, yêu cầu chứng minh nguồn gốc",
                "effective_date": "2022-06-21",
                "severity": "high",
                "link": "https://www.cbp.gov/trade/forced-labor/UFLPA",
            },
            {
                "name": "SEC Climate Disclosure Rule",
                "code": "SEC 33-11275",
                "description": "Quy định công bố thông tin khí hậu cho công ty niêm yết tại Mỹ",
                "effective_date": "2024-03-06",
                "severity": "medium",
                "link": "https://www.sec.gov/",
            },
            {
                "name": "Lacey Act Amendment",
                "code": "16 USC 3371",
                "description": "Cấm nhập khẩu gỗ và sản phẩm khai thác bất hợp pháp",
                "effective_date": "Hiện hành",
                "severity": "medium",
                "link": "https://www.aphis.usda.gov/aphis/ourfocus/planthealth/lacey-act",
            },
        ],
        "checklist": [
            {"task": "Xây dựng UFLPA Supply Chain Due Diligence Plan", "category": "Pháp lý", "priority": "Cao"},
            {"task": "Loại trừ hoàn toàn nguồn nguyên liệu từ Tân Cương (Xinjiang)", "category": "Chuỗi cung ứng", "priority": "Cao"},
            {"task": "Thu thập bằng chứng nguồn gốc cho từng lô hàng (Invoice, BOM, Mill Certs)", "category": "Hải quan", "priority": "Cao"},
            {"task": "Kiểm tra danh sách thực thể bị cấm (UFLPA Entity List)", "category": "Pháp lý", "priority": "Cao"},
            {"task": "Đăng ký với Customs Trade Partnership Against Terrorism (CTPAT)", "category": "Hải quan", "priority": "Trung bình"},
            {"task": "Chuẩn bị Importer Security Filing (ISF 10+2)", "category": "Hải quan", "priority": "Trung bình"},
            {"task": "Tham gia chương trình Fair Labor Association (FLA)", "category": "Xã hội", "priority": "Thấp"},
        ],
        "risk_alerts": [
            {"level": "red", "message": "UFLPA: CBP có thể giữ lô hàng tại cảng - gây chậm trễ và phạt nặng"},
            {"level": "red", "message": "Danh sách UFLPA Entity List được cập nhật thường xuyên - cần theo dõi liên tục"},
            {"level": "yellow", "message": "SEC Climate Disclosure ảnh hưởng đến nhà mua hàng niêm yết - có thể yêu cầu dữ liệu từ nhà cung cấp"},
        ],
    },
    ("Dệt may", "Nhật"): {
        "regulations": [
            {
                "name": "Act on Promotion of Resource Circulation",
                "code": "Law No. 58/2000",
                "description": "Luật xúc tiến tuần hoàn tài nguyên - yêu cầu tái chế và giảm rác thải",
                "effective_date": "Hiện hành",
                "severity": "medium",
                "link": "https://www.env.go.jp/",
            },
            {
                "name": "Japan Green Procurement Law",
                "code": "Act No. 100/2000",
                "description": "Ưu tiên mua sắm xanh cho cơ quan chính phủ Nhật Bản",
                "effective_date": "Hiện hành",
                "severity": "low",
                "link": "https://www.env.go.jp/policy/hozen/green/g-law/",
            },
            {
                "name": "TCFD Alignment (Khuyến nghị TCFD)",
                "code": "TSE Guideline 2022",
                "description": "Tokyo Stock Exchange yêu cầu công bố thông tin khí hậu theo TCFD",
                "effective_date": "2022-04-04",
                "severity": "medium",
                "link": "https://www.jpx.co.jp/english/",
            },
        ],
        "checklist": [
            {"task": "Đánh giá khả năng tái chế sản phẩm (End-of-Life Design)", "category": "Môi trường", "priority": "Cao"},
            {"task": "Xin chứng nhận Eco Mark (Nhật Bản) hoặc tương đương", "category": "Chứng nhận", "priority": "Trung bình"},
            {"task": "Chuẩn bị tài liệu TCFD-aligned cho nhà mua hàng Nhật niêm yết", "category": "Báo cáo", "priority": "Trung bình"},
            {"task": "Kiểm tra tiêu chuẩn JIS về hóa chất trong dệt may", "category": "Sản phẩm", "priority": "Trung bình"},
            {"task": "Xây dựng kế hoạch giảm bao bì nhựa theo yêu cầu Nhật", "category": "Đóng gói", "priority": "Thấp"},
        ],
        "risk_alerts": [
            {"level": "yellow", "message": "Nhật Bản đang siết chặt yêu cầu về hóa chất JIS - cần cập nhật thường xuyên"},
            {"level": "yellow", "message": "Nhà mua hàng Nhật ngày càng yêu cầu báo cáo carbon footprint"},
        ],
    },
    ("Nông sản", "EU"): {
        "regulations": [
            {
                "name": "EUDR (Deforestation Regulation)",
                "code": "EU 2023/1115",
                "description": "Áp dụng cho cà phê, cao su, đậu nành, dầu cọ, ca cao - cần tọa độ GPS lô đất",
                "effective_date": "2025-12-30",
                "severity": "high",
                "link": "https://environment.ec.europa.eu/topics/forests/deforestation/regulation-deforestation-free-products_en",
            },
            {
                "name": "Farm to Fork Strategy",
                "code": "EU Green Deal",
                "description": "Chiến lược từ nông trại đến bàn ăn - giảm 50% thuốc trừ sâu, 20% phân bón",
                "effective_date": "2030 Target",
                "severity": "medium",
                "link": "https://food.ec.europa.eu/horizontal-topics/farm-fork-strategy_en",
            },
            {
                "name": "CBAM (Phân bón & Xi măng)",
                "code": "EU 2023/956",
                "description": "CBAM áp dụng cho phân bón nhập khẩu - gián tiếp ảnh hưởng nông sản",
                "effective_date": "2026-01-01",
                "severity": "medium",
                "link": "https://taxation-customs.ec.europa.eu/carbon-border-adjustment-mechanism_en",
            },
        ],
        "checklist": [
            {"task": "Thu thập tọa độ GPS (polygon) toàn bộ vùng nguyên liệu", "category": "Dữ liệu", "priority": "Cao"},
            {"task": "Đăng ký trên EU EUDR Information System khi ra mắt", "category": "Pháp lý", "priority": "Cao"},
            {"task": "Kiểm tra lịch sử sử dụng đất (không phá rừng sau 31/12/2020)", "category": "Môi trường", "priority": "Cao"},
            {"task": "Xây dựng hệ thống quản lý chuỗi giá trị nông nghiệp (Farm Management System)", "category": "Công nghệ", "priority": "Cao"},
            {"task": "Đào tạo nông dân về thực hành nông nghiệp bền vững (GAP)", "category": "Năng lực", "priority": "Trung bình"},
            {"task": "Kiểm tra dư lượng thuốc trừ sâu theo MRL của EU", "category": "Sản phẩm", "priority": "Trung bình"},
            {"task": "Tham khảo cơ chế chứng nhận Rainforest Alliance hoặc UTZ", "category": "Chứng nhận", "priority": "Thấp"},
        ],
        "risk_alerts": [
            {"level": "red", "message": "EUDR: Không có GPS polygon = không thể xuất khẩu vào EU từ 12/2025"},
            {"level": "red", "message": "Phá rừng sau 31/12/2020 sẽ bị từ chối hoàn toàn - không có ngoại lệ"},
            {"level": "yellow", "message": "Dư lượng thuốc trừ sâu vượt MRL có thể dẫn đến thu hồi lô hàng"},
        ],
    },
    ("Nông sản", "Mỹ"): {
        "regulations": [
            {
                "name": "Food Safety Modernization Act (FSMA)",
                "code": "PL 111-353",
                "description": "Luật hiện đại hóa an toàn thực phẩm - yêu cầu FSVP cho nhà nhập khẩu",
                "effective_date": "2011-01-04",
                "severity": "high",
                "link": "https://www.fda.gov/food/food-safety-modernization-act-fsma",
            },
            {
                "name": "USDA Organic Regulation",
                "code": "7 CFR Part 205",
                "description": "Tiêu chuẩn hữu cơ USDA cho nông sản xuất khẩu",
                "effective_date": "Hiện hành",
                "severity": "medium",
                "link": "https://www.ams.usda.gov/about-ams/programs-offices/national-organic-program",
            },
        ],
        "checklist": [
            {"task": "Đăng ký Foreign Supplier Verification Program (FSVP)", "category": "Pháp lý", "priority": "Cao"},
            {"task": "Kiểm tra chứng nhận an toàn thực phẩm (HACCP, SQF, BRC)", "category": "Chứng nhận", "priority": "Cao"},
            {"task": "Đăng ký cơ sở chế biến với FDA", "category": "Pháp lý", "priority": "Cao"},
            {"task": "Chuẩn bị hồ sơ Prior Notice cho mỗi lô hàng", "category": "Hải quan", "priority": "Trung bình"},
            {"task": "Kiểm tra bioterrorism act compliance", "category": "An ninh", "priority": "Thấp"},
        ],
        "risk_alerts": [
            {"level": "red", "message": "Không có FSVP = FDA từ chối thông quan lô hàng"},
            {"level": "yellow", "message": "FDA Import Alert có thể đặt vào Detention Without Physical Examination (DWPE)"},
        ],
    },
    ("Nông sản", "Nhật"): {
        "regulations": [
            {
                "name": "Food Sanitation Act (Shokunin-ho)",
                "code": "Act No. 233/1947",
                "description": "Luật vệ sinh thực phẩm Nhật - tiêu chuẩn MRL nghiêm ngặt nhất thế giới",
                "effective_date": "Hiện hành",
                "severity": "high",
                "link": "https://www.mhlw.go.jp/",
            },
            {
                "name": "JAS (Japanese Agricultural Standard)",
                "code": "Act No. 175/1950",
                "description": "Tiêu chuẩn nông nghiệp Nhật - bắt buộc cho nhiều loại nông sản",
                "effective_date": "Hiện hành",
                "severity": "medium",
                "link": "https://www.maff.go.jp/j/jas/",
            },
        ],
        "checklist": [
            {"task": "Kiểm tra danh sách MRL Nhật Bản (Positive List System)", "category": "Sản phẩm", "priority": "Cao"},
            {"task": "Xin chứng nhận JAS Organic nếu xuất khẩu hữu cơ", "category": "Chứng nhận", "priority": "Cao"},
            {"task": "Chuẩn bị kiểm dịch thực vật (Plant Quarantine Certificate)", "category": "Pháp lý", "priority": "Cao"},
            {"task": "Ghi nhãn tiếng Nhật đúng quy định (Shokunin-ho)", "category": "Sản phẩm", "priority": "Trung bình"},
        ],
        "risk_alerts": [
            {"level": "red", "message": "Positive List System: chỉ cần 1 hóa chất vượt ngưỡng là cả lô hàng bị tiêu hủy"},
            {"level": "yellow", "message": "Nhật có thể yêu cầu kiểm tra 100% nếu phát hiện vi phạm từ quốc gia xuất khẩu"},
        ],
    },
}

INDUSTRIES = ["Dệt may", "Nông sản"]
MARKETS = ["EU", "Mỹ", "Nhật"]

def get_data(industry: str, market: str) -> dict:
    """Retrieve ESG compliance data for a given industry and market."""
    key = (industry, market)
    return REGULATIONS.get(key, {
        "regulations": [],
        "checklist": [],
        "risk_alerts": [{"level": "yellow", "message": f"Đang cập nhật dữ liệu cho {industry} - {market}. Vui lòng liên hệ chuyên gia ESG."}],
    })
