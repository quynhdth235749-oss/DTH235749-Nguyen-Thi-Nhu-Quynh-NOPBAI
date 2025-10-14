def sum_of_proper_divisors(n):
    if n <= 0:
        return 0
    if n == 1:
        return 0 
    
    total_sum = 1 
    i = 2
    while i * i <= n:
        if n % i == 0:
            total_sum += i
            complementary_divisor = n // i
            
            if i != complementary_divisor:
                total_sum += complementary_divisor
        i += 1
        
    return total_sum

def is_perfect_number(n):
    """
    Kiểm tra xem số nguyên dương n có phải là số hoàn thiện hay không.
    """
    # Sử dụng hàm đã viết
    sum_divisors = sum_of_proper_divisors(n)
    
    # Số hoàn thiện: tổng các ước số riêng bằng chính nó
    return sum_divisors == n

# --- Ví dụ ---
print("\n--- Kiểm tra Số Hoàn Thiện (Perfect Number) ---")
print(f"Số 6 là số hoàn thiện? {is_perfect_number(6)}")   # Kết quả: True (1+2+3 = 6)
print(f"Số 28 là số hoàn thiện? {is_perfect_number(28)}") # Kết quả: True (1+2+4+7+14 = 28)
print(f"Số 10 là số hoàn thiện? {is_perfect_number(10)}") # Kết quả: False

def is_abundant_number(n):
    """
    Kiểm tra xem số nguyên dương n có phải là số thịnh vượng hay không.
    """
    # Sử dụng hàm đã viết
    sum_divisors = sum_of_proper_divisors(n)
    
    # Số thịnh vượng: tổng các ước số riêng lớn hơn chính nó
    return sum_divisors > n

# --- Ví dụ ---
print("\n--- Kiểm tra Số Thịnh Vượng (Abundant Number) ---")
print(f"Số 12 là số thịnh vượng? {is_abundant_number(12)}") # Kết quả: True (1+2+3+4+6 = 16 > 12)
print(f"Số 18 là số thịnh vượng? {is_abundant_number(18)}") # Kết quả: True (1+2+3+6+9 = 21 > 18)
print(f"Số 15 là số thịnh vượng? {is_abundant_number(15)}") # Kết quả: False (1+3+5 = 9 < 15)