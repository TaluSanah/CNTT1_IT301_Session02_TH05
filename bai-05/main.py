"""Chương trình menu dòng lệnh nhật ký quẹt thẻ Viettel Tower. Chạy: python main.py"""
from quet_the import (make_logs, to_text, latest, add_swipe, count_card, busiest_hour,
                      benchmark)

SIZES = (20000, 40000, 80000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIETTEL TOWER - NHẬT KÝ QUẸT THẺ =====")
    print("1. Xem các lượt quẹt gần nhất")
    print("2. Ghi lượt quẹt mới")
    print("3. Tra cứu")
    print("4. Đo hiệu năng")
    print("5. Thoát")


def latest_menu(logs):
    """Chức năng 1: hỏi số lượt k (số nguyên dương), in k lượt gần nhất "<i>. <HH:MM> | <mã thẻ>"."""
    count_text = input("Số lượt cần xem: ").strip()
    if not count_text.isdigit() or int(count_text) == 0:
        print("Lỗi: Số lượt phải là số nguyên dương")
        return
    count = int(count_text)

    for index, log in enumerate(latest(logs, count), start=1):
        print(f"{index}. {to_text(log[1])} | {log[0]}")


def add_menu(logs):
    """Chức năng 2: hỏi mã thẻ, giờ quẹt; in kết quả hoặc "Lỗi: <thông báo>"."""
    card = input("Mã thẻ: ")
    time_text = input("Giờ quẹt (HH:MM): ")
    try:
        swipe = add_swipe(logs, card, time_text)
        print(
            f"Đã ghi lượt {swipe[0]} lúc {to_text(swipe[1])}. "
            f"Tổng {len(logs)} lượt."
        )
    except ValueError as error:
        print(f"Lỗi: {error}")


def search_menu(logs):
    """Chức năng 3, menu phụ: 1 số lượt của một thẻ, 2 giờ đông nhất."""
    print("1. Số lượt của một thẻ  2. Giờ đông nhất")
    choice = input("Chọn tra cứu: ").strip()
    if choice == "1":
        card = input("Mã thẻ: ").strip().upper()
        print(f"Thẻ {card} quẹt {count_card(logs, card)} lượt.")
    elif choice == "2":
        hour, count = busiest_hour(logs)
        if hour is None:
            print("Nhật ký chưa có lượt quẹt nào.")
        else:
            print(f"Giờ đông nhất: {hour:02d}:00-{hour:02d}:59 với {count} lượt.")
    else:
        print("Lựa chọn không hợp lệ.")


def benchmark_menu():
    """Chức năng 4: in bảng thời gian của hai thao tác với n = 20.000, 40.000, 80.000 và tỉ lệ so với n trước đó."""
    print("n | đếm lượt một thẻ (ms) | giờ đông nhất (ms)")
    previous_count_time = None
    previous_busiest_time = None
    for size, count_time, busiest_time in benchmark(SIZES):
        if previous_count_time is None:
            print(f"{size} | {count_time:.2f} | {busiest_time:.2f}")
        else:
            count_ratio = count_time / previous_count_time
            busiest_ratio = busiest_time / previous_busiest_time
            print(
                f"{size} | {count_time:.2f} (x{count_ratio:.1f}) | "
                f"{busiest_time:.2f} (x{busiest_ratio:.1f})"
            )
        previous_count_time = count_time
        previous_busiest_time = busiest_time


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    logs = make_logs()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            latest_menu(logs)
        elif choice == "2":
            add_menu(logs)
        elif choice == "3":
            search_menu(logs)
        elif choice == "4":
            benchmark_menu()
        elif choice == "5":
            print("Đã lưu nhật ký. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
