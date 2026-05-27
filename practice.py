# Nhập thông tin bệnh nhân
user_name = input("Nhập tên bệnh nhân: ")
birth_year = int(input("Nhập năm sinh: "))
total_date = int(input("Nhập số ngày bị bệnh: "))
body_temperature = float(input("Nhập nhiệt độ cơ thể: "))
cost = float(input("Nhập chi phí khám: "))

# Kiểm tra dữ liệu đầu vào
# Tên không được để trống
# Năm sinh phải nằm trong khoảng hợp lệ (1900 → năm hiện tại)
# Số ngày bị bệnh ≥ 0
# Nhiệt độ nằm trong khoảng 30 → 45°C
# Chi phí khám > 0

if user_name == "":
    print("Tên không được để trống.")

if birth_year < 1900 or birth_year > 2026:
    print("Năm sinh không hợp lệ.")

if total_date < 0:
    print("Số ngày bị bệnh không hợp lệ.")

if body_temperature < 30 or body_temperature > 45:
    print("Nhiệt độ không hợp lệ.")

if cost < 0:
    print("Chi phí khám không hợp lệ.")


# Tính toán thông tin
my_age = 2026 - birth_year  # Tính tuổi bệnh nhân
surcharge = cost * 0.1  # TÍnh phụ phí
total_cost = cost + surcharge  # Tổng tiền thanh toán

# Phân loại tình trạng sức khỏe
# Nếu nhiệt độ > 38°C và số ngày bệnh > 3 → "Nguy hiểm"
# Nếu nhiệt độ > 38°C → "Sốt cao"
# Nếu nhiệt độ > 37.5°C → "Sốt nhẹ"
# Ngược lại → "Bình thường"
if body_temperature > 38 and total_date > 3:
    print("Nguy hiểm")
elif body_temperature > 38:
    print("Sốt cao")
elif body_temperature > 37.5:
    print("Sốt nhẹ")
else:
    print("Bình thường")

# Đánh giá mức độ ưu tiên
# Nếu tình trạng là "Nguy hiểm":
# Nếu tuổi > 60 → "Cấp cứu"
# Ngược lại → "Ưu tiên cao"
# Các trường hợp khác:
# → "Bình thường"

if body_temperature > 38 and total_date > 3:
    if my_age > 60:
        print("Cấp cứu")
    else:
        print("Ưu tiên cao")
else:
    print("Bình thường")

# Đánh giá mức chi phí
# Nếu tổng chi phí > 500000 → "Cao"
# Ngược lại → "Thấp"
evaluation = "Cao" if total_cost > 500000 else "Thấp"

print(f"Đánh giá chi phí: {evaluation}")
