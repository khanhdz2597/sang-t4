def chuan_hoa_chuoi(s):
    """Chuẩn hóa chuỗi: bỏ khoảng trắng thừa, viết hoa chữ cái đầu mỗi từ."""
    words = s.strip().split()
    words = [w[0].upper() + w[1:].lower() for w in words if w]
    return " ".join(words)

def lay_ten(ho_ten):
    """Trích xuất tên (từ cuối cùng) từ họ tên đã chuẩn hóa."""
    return ho_ten.split()[-1]

def main():
    danh_sach_loi_xao = [
        " nguYen vaN a ",
        "tRAn tHi b",
        "  lE   THI  c  ",
        "pHAm   MINH  d  ",
        "   nguyen     thi   e   "
    ]
    print("Danh sách ban đầu:")
    for ten in danh_sach_loi_xao:
        print(f"'{ten}'")

    
    danh_sach_chuan = [chuan_hoa_chuoi(ten) for ten in danh_sach_loi_xao]
    print("\nSau khi chuẩn hóa:")
    for ten in danh_sach_chuan:
        print(ten)

    
    danh_sach_sap_xep = sorted(danh_sach_chuan, key=lay_ten)
    print("\nDanh sách sắp xếp theo tên (A-Z):")
    for ten in danh_sach_sap_xep:
        print(ten)

if __name__ == "__main__":
    main()