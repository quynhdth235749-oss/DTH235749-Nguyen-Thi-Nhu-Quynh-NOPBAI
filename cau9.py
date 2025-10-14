import math

def nested_square_root_calculator():
    while True:
        try:
            x = float(input("Nhập giá trị x (x phải là số dương): "))
            if x <= 0:
                print("Lỗi: x phải là số dương.")
                continue            
            break 
            
        except ValueError:
            print("Lỗi: Vui lòng nhập số thực hợp lệ.")
    inside_sqrt = 1 + 4 * x
    sqrt_term = math.sqrt(inside_sqrt)
    numerator = 1 + sqrt_term
    y = numerator / 2
    print(f"\nGiá trị x nhập vào: {x}")
    print("--------------------------------------------------")
    print(f"Giá trị hội tụ của biểu thức sqrt({x} + sqrt({x} + ...)) là:")
    print(f"y = {y}")
    print(f"Kết quả làm tròn: {y:.6f}")

nested_square_root_calculator()