# (1) Phân tích và thiết kế giải pháp (Bắt buộc)
# Phân tích Input/Output: 
# Input: Kiểu string
# Output: Kiểu string
# Đề xuất giải pháp: 
# Cách xử lý bài toán: Đầu tiên yêu cầu người dùng nhập dữ liệu vào bằng bàn phím. Tiếp theo sẽ hiển thị kết quả ra màn hình người dùng
# Hàm: Input(), Output()
# Thiết kế thuật toán:
# Các bước:
# Bước 1: Dùng hàm input() để dừng chương và yêu cầu người dùng nhập dữ liệu đầu vào
# Bước 2: Dùng hàm output() để hiển thị ra màn hình người dùng kết quả đã xử lý
#
#
# Triển khai code 
# Viết source code Python hoàn chỉnh theo thiết kế ở phần (1).
# Code phải chạy tốt, hiển thị phiếu khám rõ ràng và chuyên nghiệp.
patient_name = input("Nhập vào tên bệnh nhân: ")
medical_record = input("Nhập vào mã bệnh nhân: ")
department = input("Nhập vào khoa: ")

print(f"Bệnh nhân: {patient_name} - Mã BA: {medical_record} - Chuyển tới: {department}")
