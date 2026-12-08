from thong_bao import make_feed, push, latest, notice_at, bench_front, bench_index

FRONT_SIZES = (10000, 20000, 40000)
INDEX_SIZES = (2000, 4000, 8000)


def show_menu():
    print()
    print("===== TIKI - THÔNG BÁO ĐƠN HÀNG =====")
    print("1. Xem các thông báo mới nhất")
    print("2. Thêm thông báo")
    print("3. Xem thông báo theo thứ tự")
    print("4. Đo so sánh với list")
    print("5. Thoát")


def main():
    feed = make_feed()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
            if choice == "1":
                k_text = input("Số thông báo: ")
                for i, text in enumerate(latest(feed, k_text), start=1):
                    print(f"{i}. {text}")
            elif choice == "2":
                push(feed, input("Nội dung: "))
                print(f"Đã thêm. Có {feed.size} thông báo.")
            elif choice == "3":
                print(notice_at(feed, input("Thứ tự: ")))
            elif choice == "4":
                print("1. Thêm vào đầu  2. Đọc theo vị trí")
                method = input("Chọn phép đo: ").strip()
                if method == "1":
                    rows = bench_front(FRONT_SIZES)
                elif method == "2":
                    rows = bench_index(INDEX_SIZES)
                else:
                    print("Lựa chọn không hợp lệ.")
                    continue
                print("n | list (ms) | danh sách liên kết (ms)")
                for n, list_ms, feed_ms in rows:
                    print(f"{n} | {list_ms:.2f} | {feed_ms:.2f}")
            elif choice == "5":
                print("Cảm ơn bạn đã mua sắm trên Tiki!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as error:
            print(f"Lỗi: {error}")
        except (EOFError, KeyboardInterrupt):
            print("\nCảm ơn bạn đã mua sắm trên Tiki!")
            break


if __name__ == "__main__":
    main()
