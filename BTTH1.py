# Chức năng 1: Cho phép thu ngân nhập vào tổng số tiền ban đầu (ép kiểu về số nguyên int)
total_amount = int(input("Nhập tổng tiền hóa đơn ban đầu: "))

# Chức năng 2: Áp dụng kiến thức để tính số tiền giảm giá
if total_amount >= 500000:
    discount = int(total_amount * 0.1)  # Giảm 10% (ép về int để không bị hiển thị dạng số thực .0)
else:
    discount = 0  # Không được giảm giá (Giảm 0%)

# Chức năng 3: Tính toán số tiền thực tế khách phải trả
final_amount = total_amount - discount

# In kết quả ra màn hình theo đúng định dạng mẫu
print("--- HÓA ĐƠN THANH TOÁN RIKKEI STORE ---")
print(f"Số tiền được giảm giá: {discount} VND")
print(f"Tổng tiền khách phải trả: {final_amount} VND")