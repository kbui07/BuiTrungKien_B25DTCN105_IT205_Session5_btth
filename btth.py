so_nhan_vien = int(input("Nhập số lượng nhân viên: "))

for i in range(so_nhan_vien):
    print(f"Nhân viên {i + 1}")

    ten = input("Nhập tên nhân viên: ")
    ngay_lam = int(input("Nhập số ngày làm: "))

    # Kiểm tra dữ liệu hợp lệ
    if ngay_lam < 0 or ngay_lam > 22:
        print("Dữ liệu không hợp lệ")
        continue

    # Kiểm tra nghỉ toàn bộ tháng
    if ngay_lam == 0:
        print("Nhân viên nghỉ toàn bộ tháng")
        continue

    print("Biểu đồ ngày làm việc:")
    for dong in range(1):         
        for cot in range(ngay_lam):  
            print("*", end="")
    print()

    print(f"{ten}:")
    if ngay_lam >= 18:
        print("Làm việc chăm chỉ")
    elif ngay_lam < 10:
        print("Làm việc ít")
    else:
        print("Làm việc bình thường")