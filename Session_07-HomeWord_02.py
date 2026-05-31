# code chưa chỉnh sửa
# transaction =(" nguyEN vAn a | PYTHON-01 | 15000000 | paid ")
#
# transaction.strip()
#
# parts = transaction.split("-")
#
# student_name = parts[0].title()
# course_code = parts[1]
# amount = parts[2]
# status =  parts[3].upper()
#
# print("Học viên: ", student_name)
# print("Khóa học: ", course_code)
# print("Số tiền: ", amount)
# print("Trạng thái: ", status)
#
# transaction.strip() không thay đổi chuỗi gốc vì string là immutable, cần gán lại kết quả.

# Dữ liệu thực tế được phân tách bằng dấu "|" chứ không phải "-".

# split("-") sai vì dấu "-" nằm trong mã khóa học (PYTHON-01), không phải dấu phân cách chính.

# Tách sai delimiter làm dữ liệu trong parts bị lệch, không đúng vị trí các trường.

# Cần strip() từng phần sau split() để loại bỏ khoảng trắng thừa ở đầu/cuối dữ liệu.

# amount đang là chuỗi (str), cần chuyển sang số (int/float) để tính toán và định dạng tiền tệ.
#
# Code sau chỉnh sửa
transaction = " nguyEN vAn a | PYTHON-01 | 15000000 | paid "

# Bước 1: Loại bỏ khoảng trắng đầu/cuối
transaction = transaction.strip()

# Bước 2: Tách dữ liệu theo dấu |
parts = transaction.split("|")

# Bước 3: Chuẩn hóa dữ liệu
student_name = parts[0].strip().title()
course_code = parts[1].strip()

# Chuyển sang số để phục vụ tính toán và định dạng tiền
amount = int(parts[2].strip())

status = parts[3].strip().upper()

# Bước 4: Xuất báo cáo
print("Học viên :", student_name)
print("Khóa học :", course_code)
print(f"Số tiền  : {amount:,} VND")
print("Trạng thái:", status)