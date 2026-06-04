smart_parking = []
id = 1

while True:
    print("===============================")
    print("QUẢN LÝ BÃI XE - SMART PARKING")
    print("===============================")
    print("1. Thêm xe mới vào bãi")
    print("2. Hiển thị danh sách xe trong bãi")
    print("3. Xóa xe khỏi bãi (khi xe ra)")
    print("4. Thoát chương trình")
    print("===============================")

    choice = input("Nhập vào lựa chọn của bạn: ")

    if choice == "1":
        new_type = input("Nhập vào loại xe: ")
        new_owner = input("Nhập tên chủ xe: ")

        if new_type == "":
            print("Loại xe không được để trống!")
            continue

        if new_owner == "":
            print("Chủ xe không được để trống!")
            continue

        smart_parking.append(
            {
                "id": id,
                "type": new_type,
                "owner": new_owner
            }
        )

        id += 1

        print("Thêm xe thành công!")

    elif choice == "2":
        if len(smart_parking) == 0:
            print("Bãi xe hiện đang trống!")
            continue

        header = f"{'ID':<6}| {'Loại xe':<15}| {'Chủ xe':<12}"

        print(header)
        print("-" * len(header))

        for i in smart_parking:
            print(f"{i['id']:<6}| {i['type']:<15}| {i['owner']:<12}")

    elif choice == "3":

        delete_id = int(input("Nhập ID cần xóa: "))

        found = False

        for i in smart_parking:
            if i["id"] == delete_id:
                smart_parking.remove(i)

                found = True

                print("Xóa thành công!")
                break

        if found == False:
            print("Không tìm thấy xe để xóa!")

    elif choice == "4":

        print("Thoát chương trình!")
        break

    else:

        print("Lựa chọn không hợp lệ!")