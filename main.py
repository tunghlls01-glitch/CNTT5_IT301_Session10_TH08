"""Chương trình menu dòng lệnh công thức khuyến mãi Haravan. Chạy: python main.py"""
from cong_thuc import Shop, money, eval_v1, eval_v2, set_formula, promo_prices, benchmark

SIZES = (1000, 2000, 4000)

def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== HARAVAN - CÔNG THỨC KHUYẾN MÃI =====")
    print("1. Xem giá khuyến mãi")
    print("2. Đổi công thức")
    print("3. Thử công thức với một giá")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")

def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    shop = Shop()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
            match choice:
                case "1":
                    print(f"Công thức: {shop.formula}")
                    for ma, ten, gia, gia_moi in promo_prices(shop):
                        print(f"{ma} | {ten} | {money(gia)} -> {money(gia_moi)}")
                case "2":
                    cong_thuc = input("Công thức: ")
                    cong_thuc = set_formula(shop, cong_thuc)
                    print(f"Đã áp dụng: {cong_thuc}")
                case "3":
                    print("1. Dùng danh sách")
                    print("2. Dùng Stack")
                    chon = input("Chọn giải pháp (1-2): ").strip()
                    if chon not in ("1", "2"):
                        print("Lựa chọn không hợp lệ.")
                        continue
                    cong_thuc = input("Công thức: ")
                    gia = input("Giá gốc: ").strip()
                    if not gia.isdecimal():
                        raise ValueError("Giá gốc phải là số nguyên không âm")
                    gia = int(gia)
                    if chon == "1":
                        ket_qua = eval_v1(cong_thuc, gia)
                    else:
                        ket_qua = eval_v2(cong_thuc, gia)
                    print(f"Kết quả: {money(ket_qua)}")
                case "4":
                    print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
                    for n, tg1, tg2 in benchmark(SIZES):
                        print(f"{n} | {tg1:.1f} | {tg2:.1f}")
                case "5":
                    print("Đã lưu công thức. Tạm biệt!")
                    break
                case _:
                    print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as loi:
            print(f"Lỗi: {loi}")
        except EOFError:
            break

if __name__ == "__main__":
    main()
