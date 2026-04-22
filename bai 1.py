import os

def nhap_chitieu():
    danh_sach = []
    while True:
        ten = input("Nhập tên món hàng (hoặc 'stop' để kết thúc): ").strip()
        if ten.lower() == 'stop':
            break
        try:
            gia = float(input("Nhập giá tiền: "))
            danh_sach.append((ten, gia))
        except ValueError:
            print("Giá tiền không hợp lệ, vui lòng nhập số.")
    return danh_sach

def tong_tien(danh_sach):
    return sum(gia for _, gia in danh_sach)

def mon_hang_dac_nhat(danh_sach):
    if not danh_sach:
        return None, 0
    return max(danh_sach, key=lambda x: x[1])

def xuat_file(danh_sach, tong, max_mon, ten_file="chitieu.txt"):
    thu_muc_script = os.path.dirname(os.path.abspath(__file__))
    duong_dan_day_du = os.path.join(thu_muc_script, ten_file)
    
    with open(duong_dan_day_du, "w", encoding="utf-8") as f:
        f.write("DANH SÁCH CHI TIÊU\n")
        f.write("==================\n")
        for ten, gia in danh_sach:
            f.write(f"{ten}: {gia:,.0f} VND\n")
        f.write(f"\nTổng chi tiêu: {tong:,.0f} VND\n")
        f.write(f"Món hàng đắt nhất: {max_mon[0]} - {max_mon[1]:,.0f} VND\n")
    
    print(f"\n✅ Đã lưu kết quả vào file:")
    print(f"   {duong_dan_day_du}")

def main():
    ds = nhap_chitieu()
    if not ds:
        print("Không có dữ liệu chi tiêu.")
        return
    tong = tong_tien(ds)
    max_mon = mon_hang_dac_nhat(ds)
    print(f"\nTổng tiền: {tong:,.0f} VND")
    print(f"Món hàng đắt nhất: {max_mon[0]} - {max_mon[1]:,.0f} VND")
    xuat_file(ds, tong, max_mon)

if __name__ == "__main__":
    main()