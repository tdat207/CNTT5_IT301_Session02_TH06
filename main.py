"""Chương trình menu dòng lệnh sổ quỹ Circle K. Chạy: python main.py"""
from so_quy import make_book, money, balance, running_balances, add_tx, totals, top_expenses, benchmark

SIZES = (20000, 40000, 80000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== CIRCLE K LÊ LỢI - SỔ QUỸ TRONG CA =====")
    print("1. Xem sổ quỹ")
    print("2. Ghi giao dịch")
    print("3. Báo cáo")
    print("4. Đo hiệu năng")
    print("5. Thoát")


def format_tx(tx):
    """Một dòng giao dịch: "GD001 | THU | 450.000đ"."""
    return f"{tx[0]} | {tx[1]} | {money(tx[2])}"


def view_menu(book):
    """Chức năng 1, menu phụ: 1 toàn bộ kèm số dư sau mỗi giao dịch; 2 k giao dịch gần nhất (mới nhất trước)."""
    print("1. Toàn bộ kèm số dư  2. k giao dịch gần nhất")
    chon = input("Chọn cách xem: ").strip()
    if chon == "1":
        ds_du = running_balances(book)
        for i in range(len(book)):
            print(f"{format_tx(book[i])} | số dư {money(ds_du[i])}")
    elif chon == "2":
        s = input("Số giao dịch: ").strip()
        if s == "" or not s.isdigit() or int(s) <= 0:
            print("Lỗi: Số giao dịch phải là số nguyên dương")
            return
        k = int(s)
        stop = len(book) - k
        if stop < 0:
            stop = 0
        for i in range(len(book) - 1, stop - 1, -1):
            print(format_tx(book[i]))
    else:
        print("Lựa chọn không hợp lệ.")


def add_menu(book):
    """Chức năng 2: hỏi loại và số tiền; in mã mới và số dư hoặc "Lỗi: <thông báo>"."""
    loai = input("Loại (THU/CHI): ")
    tien = input("Số tiền (đồng): ")
    try:
        tx = add_tx(book, loai, tien)
        print(f"Đã ghi {tx[0]}. Số dư: {money(balance(book))}")
    except ValueError as e:
        print("Lỗi:", e)


def report_menu(book):
    """Chức năng 3, menu phụ: 1 tổng thu, tổng chi, số dư; 2 top 3 khoản chi lớn nhất."""
    print("1. Tổng thu, tổng chi, số dư  2. Top 3 khoản chi lớn nhất")
    chon = input("Chọn báo cáo: ").strip()
    if chon == "1":
        thu, chi, du = totals(book)
        print(f"Tổng thu: {money(thu)} | Tổng chi: {money(chi)} | Số dư: {money(du)}")
    elif chon == "2":
        top = top_expenses(book, 3)
        if len(top) == 0:
            print("Chưa có khoản chi nào.")
        else:
            for i in range(len(top)):
                print(f"{i + 1}. {format_tx(top[i])}")
    else:
        print("Lựa chọn không hợp lệ.")


def benchmark_menu():
    """Chức năng 4: in bảng thời gian tính số dư và kích thước list sổ với n = 20.000, 40.000, 80.000."""
    rows = benchmark(SIZES)
    print("n | tính số dư (ms) | getsizeof list sổ (byte)")
    prev_ms = 0
    for i in range(len(rows)):
        n, ms, size_b = rows[i]
        if i == 0:
            print(f"{n} | {ms:.2f} | {size_b}")
        else:
            ty_le = ms / prev_ms
            print(f"{n} | {ms:.2f} (x{ty_le:.1f}) | {size_b}")
        prev_ms = ms


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    book = make_book()
    while True:
        show_menu()
        chon = input("Chọn chức năng (1-5): ").strip()
        if chon == "1":
            view_menu(book)
        elif chon == "2":
            add_menu(book)
        elif chon == "3":
            report_menu(book)
        elif chon == "4":
            benchmark_menu()
        elif chon == "5":
            print(f"Chốt ca với số dư {money(balance(book))}. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
