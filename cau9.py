import math

def is_prime(n):
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True

def analyze_natural_numbers():
    input_str = input("Nhập mảng số tự nhiên, cách nhau bằng dấu cách (ví dụ: 1 2 3 4 5 6 7 8 9 10): ")
    try:
        numbers = [int(s) for s in input_str.split() if s.isdigit() and int(s) >= 0]
    except ValueError:
        print("Lỗi: Đầu vào không hợp lệ. Vui lòng chỉ nhập số tự nhiên.")
        return
    odd_numbers = []
    even_numbers = []
    prime_numbers = []
    non_prime_numbers = []

    for num in numbers:
        if num % 2 == 0:
            even_numbers.append(num)
        else:
            odd_numbers.append(num)
        if is_prime(num):
            prime_numbers.append(num)
        else:
            non_prime_numbers.append(num)

    print("\n" + "=" * 40)
    print("KẾT QUẢ PHÂN TÍCH MẢNG SỐ TỰ NHIÊN")
    print("=" * 40)
    print(f"Dòng 1 (Số lẻ): {odd_numbers} (Tổng cộng: {len(odd_numbers)} số)")
    print(f"Dòng 2 (Số chẵn): {even_numbers} (Tổng cộng: {len(even_numbers)} số)")
    print(f"Dòng 3 (Số nguyên tố): {prime_numbers}")
    print(f"Dòng 4 (Không nguyên tố): {non_prime_numbers}")
    print("=" * 40)
analyze_natural_numbers()