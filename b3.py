# Input:
# - number_classroom (int): số lượng phòng học
# - rows (int): số hàng ghế
# - seats (int): số ghế mỗi hàng
#
# Output:
# - In sơ đồ phòng học bằng dấu *
# - Báo lỗi nếu dữ liệu không hợp lệ
# bước lm
#Nhập số lượng phòng học, sau đó kiểm tra số lượng phòng hợp lệ.Dùng vòng lặp nhập từng phòng rồi kiểm tra dữ liệu từng phòng và in sơ đồ bằng nested loop

number_classroom = int(input("Nhập số lượng phòng học: "))

if number_classroom <= 0:
    print("Số lượng phòng học không hợp lệ")
else:

    for i in range(number_classroom):

        print(f"\n--- Phòng học thứ {i + 1} ---")

        rows = int(input("Nhập số hàng ghế: "))
        seats = int(input("Nhập số ghế mỗi hàng: "))

        if rows <= 0 or seats <= 0:
            print("Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này")
            continue

        if rows > 10 or seats > 10:
            print("Phòng quá lớn. Dừng nhập dữ liệu")
            break

        print("\nSơ đồ chỗ ngồi:")

        for r in range(rows):

            for s in range(seats):
                print("*", end="")

            print()