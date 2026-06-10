# Dữ liệu từ API: (Tên, Số trận, MMR)
data = [
    ("Levi", 120, 2500),      # Dữ liệu chuẩn
    ("SofM", 150),            # Lỗi API: Bị thiếu mất trường MMR (Tuple chỉ có 2 phần tử)
    ("Optimus", 100, "N/A")   # Lỗi dữ liệu: Điểm MMR bị ghi chữ "N/A"
]

# Hàm xử lý dồn cục, không có cơ chế bẫy lỗi
def process(ds):
    print("--- BẢNG TÍNH THƯỞNG RP ---")
    for p in ds:
        t = p[0]
        m = p[1]
        r = p[2]  # Lấy điểm MMR
        if r >= 2000:
            rp = 1000
        elif r >= 1500:
            rp = 500
        else:
            rp = 100
        print(f"{t}: RP thưởng = {rp}")

# Chạy hệ thống
process(data)