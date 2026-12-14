from doc_bao import Reader, visit, go_back, go_forward, history


def show_menu():
    print("\n===== VNEXPRESS - ĐỌC BÁO =====")
    print("1. Xem bài đang đọc")
    print("2. Mở bài")
    print("3. Quay lại")
    print("4. Tiến tới")
    print("5. Xem lịch sử")
    print("6. Thoát")


def history_menu(reader):
    print("1. Quay lại  2. Tiến tới")
    sub = input("Chọn danh sách: ").strip()
    if sub == "1":
        items = history(reader, "back")
    elif sub == "2":
        items = history(reader, "forward")
    else:
        print("Lựa chọn không hợp lệ.")
        return
    if not items:
        print("(trống)")
    else:
        print(", ".join(items))


def main():
    reader = Reader()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ").strip()
        if choice == "1":
            print(f"Đang đọc: {reader.current}")
        elif choice == "2":
            try:
                print(f"Đang đọc: {visit(reader, input('Mã bài: '))}")
            except ValueError as err:
                print(f"Lỗi: {err}")
        elif choice == "3":
            try:
                print(f"Đang đọc: {go_back(reader)}")
            except ValueError as err:
                print(f"Lỗi: {err}")
        elif choice == "4":
            try:
                print(f"Đang đọc: {go_forward(reader)}")
            except ValueError as err:
                print(f"Lỗi: {err}")
        elif choice == "5":
            history_menu(reader)
        elif choice == "6":
            print("Cảm ơn bạn đã đọc VnExpress!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")


if __name__ == "__main__":
    main()
