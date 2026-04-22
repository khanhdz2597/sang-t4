def celsius_to_fahrenheit(c):
    return c * 9/5 + 32

def fahrenheit_to_celsius(f):
    return (f - 32) * 5/9

def usd_to_vnd(usd, ty_gia):
    return usd * ty_gia

def main():
    while True:
        print("\n===== CHUYỂN ĐỔI ĐƠN VỊ =====")
        print("1. Chuyển đổi °C -> °F")
        print("2. Chuyển đổi °F -> °C")
        print("3. Chuyển đổi USD -> VND")
        print("4. Thoát")
        choice = input("Chọn chức năng (1-4): ").strip()

        if choice == '4':
            print("Tạm biệt!")
            break

        if choice == '1':
            try:
                c = float(input("Nhập độ C: "))
                f = celsius_to_fahrenheit(c)
                print(f"{c}°C = {f:.2f}°F")
            except ValueError:
                print("Lỗi: Vui lòng nhập số!")

        elif choice == '2':
            try:
                f = float(input("Nhập độ F: "))
                c = fahrenheit_to_celsius(f)
                print(f"{f}°F = {c:.2f}°C")
            except ValueError:
                print("Lỗi: Vui lòng nhập số!")

        elif choice == '3':
            try:
                usd = float(input("Nhập số USD: "))
                ty_gia = float(input("Nhập tỷ giá USD/VND: "))
                vnd = usd_to_vnd(usd, ty_gia)
                print(f"{usd} USD = {vnd:,.0f} VND")
            except ValueError:
                print("Lỗi: Vui lòng nhập số!")

        else:
            print("Lựa chọn không hợp lệ, vui lòng chọn lại.")

if __name__ == "__main__":
    main()