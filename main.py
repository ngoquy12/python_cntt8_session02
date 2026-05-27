# Toán tử số học
first_number = 20
second_number = 30

print(f"{first_number} + {second_number} = {first_number + second_number}")
print(f"{first_number} - {second_number} = {first_number - second_number}")
print(f"{first_number} * {second_number} = {first_number * second_number}")
print(f"{first_number} / {second_number} = {first_number / second_number}")
# Lấy phần nguyên
print(f"{first_number} // {second_number} = {first_number // second_number}")
# Lấy phần dư
print(f"{first_number} % {second_number} = {first_number % second_number}")

# Toán tử so sánh
print(f"{first_number} > {second_number}: {first_number > second_number}")  # False
print(f"{first_number} < {second_number}: {first_number < second_number}")  # True
print(f"{first_number} >= {second_number}: {first_number >= second_number}")
print(f"{first_number} <= {second_number}: {first_number <= second_number}")
print(f"{first_number} != {second_number}: {first_number != second_number}")
print(f"{first_number} == {second_number}: {first_number == second_number}")

# Toán tử logic: and, or, not
# Trong python sẽ có một số giá trị mặc định là False: Số 0, False, "", [], (), {}
first_result = 20 > 10 and 30 > 10 and 100
second_result = 0 or 30 > 10 or 100


print(f"first_result: {first_result}")
print(f"second_result: {second_result}")
print(f"not của second_result: {not second_result}")

# Cấu trúc điều kiện
# Lưu ý: Trong python, để thể hiện 1 block code thì dùng tab thay cho {}
# 1. Trường hợp bài toán chỉ có 1 điều kiện duy nhất
age = 18
if age >= 18:
    print("Đủ tuổi thi bằng lái xe")

# 2. Trường hợp bài toán có 2 điều kiện

gender = "FEMALE"
if gender == "MALE":
    print("Giới tính nam")
else:
    print("Giới tính nữ")

# Trường hợp bài toán có 2 điều kiện trở lên và điều kiện phải nằm trong 1 khoảng
avg_point = 5.5
# Kiêm tra học lực của sinh viên
if avg_point >= 9 and avg_point <= 10:
    print("Học lực xuất sắc")
elif avg_point >= 8 and avg_point < 9:
    print("Học lực giỏi")
elif avg_point >= 6.5 and avg_point < 8:
    print("Học lực khá")
elif avg_point >= 5 and avg_point < 6.5:
    print("Học lực trung bình")
else:
    print("Học lực yếu")

# match case
status = "ACTIVES"  # ACTIVE, INACTIVE, PAUSE_ACTIVE
match status:
    case "ACTIVE":
        print('Đang hoạt động')
    case "INACTIVE":
        print("Ngừng hoạt động")
    case "PAUSE_ACTIVE":
        print("Tạm dừng hoạt động")
    case _:
        print('Trạng thái không hợp lệ')

# Điều kiện lồng nhau
# Kiểm tra điều kiện thi bằng lái: tuổi >= 18, độ cận < 3
my_age = 18
nearsightedness = 5
if my_age >= 18:
    # Tiếp tực kiểm tra độ
    if (nearsightedness > 3):
        print("Đủ tuổi để thi nhưng độ cận cao. Kết luận không đạt")
    else:
        print("Đủ điều kiện thi")
else:
    print("Chưa đủ tuổi thi bằng lái")

# Toán tử 3 ngôi

# gender = "FEMALE"
# if gender == "MALE":
#     print("Giới tính nam")
# else:
#     print("Giới tính nữ")
print(f"{"Nam" if gender == "MALE" else "Nữ"}")
