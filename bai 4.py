import random
import os
import math

FILE_KYLUC = "diem_cao.txt"

def doc_kyluc():
    if not os.path.exists(FILE_KYLUC):
        return None
    with open(FILE_KYLUC, "r", encoding="utf-8") as f:
        try:
            return int(f.read().strip())
        except:
            return None

def luu_kyluc(so_lan):
    with open(FILE_KYLUC, "w", encoding="utf-8") as f:
        f.write(str(so_lan))

# --- Các hàm gợi ý trả về (mô_tả, đúng_sai) ---
def la_so_chan(so):
    return "số CHẴN", so % 2 == 0

def la_so_le(so):
    return "số LẺ", so % 2 == 1

def la_so_nguyen_to(so):
    if so < 2:
        return "số NGUYÊN TỐ", False
    for i in range(2, int(so**0.5)+1):
        if so % i == 0:
            return "số NGUYÊN TỐ", False
    return "số NGUYÊN TỐ", True

def chia_het_cho_3(so):
    return "chia hết cho 3", so % 3 == 0

def chia_het_cho_5(so):
    return "chia hết cho 5", so % 5 == 0

def lon_hon_50(so):
    return "lớn hơn 50", so > 50

def nho_hon_50(so):
    return "nhỏ hơn 50", so < 50

def trong_khoang_30_70(so):
    return "nằm trong khoảng 30-70", 30 <= so <= 70

def so_chinh_phuong(so):
    return "là số chính phương", math.isqrt(so)**2 == so

def main():
    print("===== TRÒ CHƠI ĐOÁN SỐ  =====")
    print("Máy tính chọn số 1..100, bạn có 7 lượt. Sau mỗi lượt sai bạn nhận một gợi ý đúng.\n")

    while True:
        so_bi_mat = random.randint(1, 100)
        so_luot_toi_da = 7
        so_luot_da_dung = 0
        da_thang = False

       
        tat_ca_goi_y = [la_so_chan, la_so_le, la_so_nguyen_to, chia_het_cho_3, chia_het_cho_5,
                        lon_hon_50, nho_hon_50, trong_khoang_30_70, so_chinh_phuong]

        
        goi_y_dung = []
        for func in tat_ca_goi_y:
            mo_ta, dung = func(so_bi_mat)
            if dung:
                goi_y_dung.append((mo_ta, func))  

       
        random.shuffle(goi_y_dung)

        goi_y_dau = goi_y_dung.pop(0)[0] if goi_y_dung else "số bất kỳ"
        print(f"Gợi ý khởi đầu: Số bí mật là {goi_y_dau}.")

        for luot in range(1, so_luot_toi_da + 1):
            try:
                so_doan = int(input(f"Lượt {luot}/{so_luot_toi_da} - Nhập số đoán: "))
                so_luot_da_dung += 1

                if so_doan == so_bi_mat:
                    print(f"Chúc mừng! Bạn đoán đúng số {so_bi_mat} sau {so_luot_da_dung} lượt.")
                    da_thang = True
                    break
                elif so_doan < so_bi_mat:
                    print("🔻 Số bí mật LỚN HƠN số bạn đoán.")
                else:
                    print("🔺 Số bí mật NHỎ HƠN số bạn đoán.")

                
                if luot < so_luot_toi_da and goi_y_dung:
                    mo_ta_tiep, _ = goi_y_dung.pop(0)  
                    print(f"💡 Gợi ý thêm: Số bí mật {mo_ta_tiep}.")

            except ValueError:
                print("❌ Lỗi: Vui lòng nhập số nguyên! Lượt này không bị tính.")
                so_luot_da_dung -= 1
                continue

        if not da_thang:
            print(f"\n😞 Hết lượt! Số bí mật là {so_bi_mat}.")

        if da_thang:
            kyluc = doc_kyluc()
            if kyluc is None or so_luot_da_dung < kyluc:
                luu_kyluc(so_luot_da_dung)
                print(f"🎉 KỶ LỤC MỚI! {so_luot_da_dung} lượt.")
            else:
                print(f"📊 Kỷ lục: {kyluc} lượt.")

        again = input("\nChơi lại? (y/n): ").strip().lower()
        if again != 'y':
            print("Cảm ơn bạn!")
            break

if __name__ == "__main__":
    main()