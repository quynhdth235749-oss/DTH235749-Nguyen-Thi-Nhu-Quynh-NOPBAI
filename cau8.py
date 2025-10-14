import math

def calculate_log_a_x():
    while True:
        try:
            a = float(input("Nhập cơ số a (a > 0 và a != 1): "))            
            if a <= 0:
                print("Lỗi: Cơ số a phải lớn hơn 0.")
                continue
            if a == 1:
                print("Lỗi: Cơ số a phải khác 1.")
                continue
            
            x = float(input("Nhập đối số x (x > 0): "))
            if x <= 0:
                print("Lỗi: Đối số x phải lớn hơn 0.")
                continue               
            break            
        except ValueError:
            print("Lỗi: Vui lòng nhập số thực hợp lệ.")
    
    ln_x = math.log(x)
    ln_a = math.log(a)
    
    log_a_x = ln_x / ln_a
    print(f"\nVới cơ số a = {a} và đối số x = {x}:")
    print(f"log_{a}({x}) = {log_a_x}")
    print(f"Kết quả làm tròn: {log_a_x:.4f}")

calculate_log_a_x()