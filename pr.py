transport = []
id_auto = 1

while True:
    print("""
QUẢN LÝ BÃI XE - SMART PARKING
1. Check-in (Đăng ký xe vào)
2. Báo cáo tồn kho
3. Tìm kiếm xe
4. Check-out
5. Thoát chương trình
""")

    try:
        choice = int(input("Nhập lựa chọn của bạn (1-5): "))
    except ValueError:
        print("Vui lòng nhập số từ 1-5")
        continue

    if choice not in [1, 2, 3, 4, 5]:
        print("Chỉ được chọn từ 1-5")
        continue

    if choice == 5:
        print("Thoát chương trình")
        break

    elif choice == 1:
        while True:
            plate = input("Nhập biển số xe: ").strip().upper()

            if not plate:
                print("Biển số không được để trống")
                continue

            duplicate = False

            for item in transport:
                if item["plate"] == plate:
                    duplicate = True
                    break

            if duplicate:
                print("Xe đã tồn tại trong bãi")
                break

            vehicle_type = input("Nhập loại xe (Xe máy/Ô tô): ").strip()
            checkin_time = int(input("Nhập giờ vào: "))

            transport.append({
                "id": id_auto,
                "plate": plate,
                "type": vehicle_type,
                "checkin": checkin_time
            })

            print("Check-in thành công")
            id_auto += 1
            break

    elif choice == 2:
        if not transport:
            print("Bãi xe đang trống")
        else:
            print(f"{'ID':<5}{'BIỂN SỐ':<15}{'LOẠI XE':<15}{'GIỜ VÀO':<10}")

            for item in transport:
                print(
                    f"{item['id']:<5}"
                    f"{item['plate']:<15}"
                    f"{item['type']:<15}"
                    f"{item['checkin']:<10}"
                )

    elif choice == 3:
        search_plate = input("Nhập biển số cần tìm: ").strip().upper()

        found = None

        for item in transport:
            if item["plate"] == search_plate:
                found = item
                break

        if found:
            print(found)
        else:
            print("Không tìm thấy xe")

    elif choice == 4:
        checkout_plate = input("Nhập biển số xe ra: ").strip().upper()

        found_index = -1

        for i, item in enumerate(transport):
            if item["plate"] == checkout_plate:
                found_index = i
                break

        if found_index == -1:
            print("Không tìm thấy xe")
            continue

        checkout_time = int(input("Nhập giờ ra: "))
        if checkout_time < transport[found_index]["checkin"]:
            print(" Giờ ra phải lớn hơn hoặc bằng giờ vào")
            continue

        hours = checkout_time - transport[found_index]["checkin"]
        if transport[found_index]["type"].lower() == "xe máy":
            fee = hours * 5000
        else:
            fee = hours * 10000

        print(f"Phí gửi xe: {fee:,} VNĐ")

        del transport[found_index]

        print("Check-out thành công")
