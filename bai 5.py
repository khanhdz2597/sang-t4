import matplotlib.pyplot as plt

# Dữ liệu đầu vào (số lượng bán)
so_luong_ban = {'Laptop': 10, 'Mouse': 50, 'Keyboard': 30}

# Bảng giá cho từng mặt hàng (tự định nghĩa theo thực tế)
bang_gia = {'Laptop': 15000000, 'Mouse': 150000, 'Keyboard': 500000}

# Tính doanh thu từng mặt hàng và tổng doanh thu
doanh_thu = {}
tong_doanh_thu = 0

print("===== BÁO CÁO DOANH THU =====")
for mat_hang, so_luong in so_luong_ban.items():
    gia = bang_gia[mat_hang]
    thanh_tien = so_luong * gia
    doanh_thu[mat_hang] = thanh_tien
    tong_doanh_thu += thanh_tien
    print(f"{mat_hang}: {so_luong} cái × {gia:,.0f} VND = {thanh_tien:,.0f} VND")

print(f"\nTỔNG DOANH THU: {tong_doanh_thu:,.0f} VND")

# Vẽ biểu đồ cột số lượng sản phẩm đã bán
mat_hangs = list(so_luong_ban.keys())
so_luongs = list(so_luong_ban.values())

plt.figure(figsize=(8, 5))
plt.bar(mat_hangs, so_luongs, color=['blue', 'green', 'red'])
plt.title('Biểu đồ số lượng sản phẩm đã bán', fontsize=14)
plt.xlabel('Mặt hàng', fontsize=12)
plt.ylabel('Số lượng (cái)', fontsize=12)
plt.grid(axis='y', linestyle='--', alpha=0.7)

# Hiển thị số liệu trên đỉnh cột
for i, v in enumerate(so_luongs):
    plt.text(i, v + 1, str(v), ha='center', va='bottom', fontweight='bold')

plt.tight_layout()
plt.show()