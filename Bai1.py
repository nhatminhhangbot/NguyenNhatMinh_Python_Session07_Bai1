# student_name.strip() và student_name.title() không tạo ra kết quả như mong muốn vì không gán giá trị mới vào một biến khác
# student_code.upper() không chuyển thành chữ hoa vì không gán lại giá trị mới vào một biến khác
# email.lower() không chuyển thành chữ thường vì không gán lại giá trị mới vào một biến khác
# Code đúng:

student_name = "  nguYEn vAn a  "
student_code = "  rk-001-python  "
email = "  Student01@GMAIL.COM  "

student_name = student_name.strip().title()

student_code = student_code.strip().upper()

email = email.strip().lower()

print("Họ tên:", student_name)
print("Mã học viên:", student_code)
print("Email:", email)