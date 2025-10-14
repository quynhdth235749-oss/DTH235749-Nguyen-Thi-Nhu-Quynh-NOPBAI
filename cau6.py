import random

def generate_unique_random_list():
    MIN_VALUE = 1 
    MAX_VALUE = 100 
    
    while True:
        try:
            N = int(input(f"Nhập số lượng phần tử N (từ 1 đến {MAX_VALUE - MIN_VALUE + 1}): "))
            if N <= 0:
                print("Lỗi: N phải là số nguyên dương.")
            elif N > (MAX_VALUE - MIN_VALUE + 1):
                print(f"Lỗi: N quá lớn. Phạm vi chỉ có thể chứa tối đa {MAX_VALUE - MIN_VALUE + 1} số không trùng nhau.")
            else:
                break
        except ValueError:
            print("Lỗi: Vui lòng nhập một số nguyên hợp lệ.")
    population = list(range(MIN_VALUE, MAX_VALUE + 1))
    random_list = random.sample(population, k=N)
    
    print("\n" + "=" * 30)
    print(f"Đã tạo {N} số ngẫu nhiên KHÔNG TRÙNG NHAU:")
    print(f"List kết quả: {random_list}")
    print(f"Phạm vi giá trị: [{MIN_VALUE}, {MAX_VALUE}]")
    print("=" * 30)
generate_unique_random_list()