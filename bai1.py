# Phân tích lỗi
# student_name.strip() không đổi trực tiếp student_name vì string trong Python là immutable
# Các hàm .strip(), .title(), .upper(), .lower() trả về chuỗi mới, không sửa chuỗi cũ
# Code cũ chỉ gọi hàm nhưng không gán lại kết quả, nên dữ liệu ban đầu giữ nguyên
# Muốn có hiệu lực phải viết:
# student_name = student_name.strip().title()

student_name = "  nguYEn vAn a  "
student_code = "  rk-001-python  "
email = "  Student01@GMAIL.COM  "
student_name = student_name.strip().title()
student_code =student_code.strip().upper()
email=email.strip().lower()
print("Họ tên:", student_name)
print("Mã học viên:", student_code)
print("Email:", email)