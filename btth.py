employee_total = int(input("Nhập số lượng nhân viên: "))
while True:
    for index in range(employee_total):
        print(f"\nNhân viên thứ {index + 1}")
        employee_name = input("Nhập tên nhân viên: ")
        working_days = int(input("Nhập số ngày làm việc: "))
        if working_days < 0 or working_days > 22:
            print("Dữ liệu không hợp lệ!!!")
            continue
        print(f"Tên nhân viên: {employee_name}")
        if working_days == 0:
            print("Nhân viên nghỉ toàn bộ tháng")
            continue
        for star in range(working_days):
            print("*", end="")
        print()
        if working_days > 18:
            print("Làm việc chăm chỉ!")
        elif working_days < 10:
            print("Làm việc ít")
        else:
            print("Làm việc bình thường")
    break