def analyze_string():
    """
    Nhập một chuỗi và đếm số lượng chữ in hoa, in thường, chữ số, 
    khoảng trắng và ký tự đặc biệt.
    """
    # Khởi tạo các biến đếm
    count_upper = 0
    count_lower = 0
    count_digit = 0
    count_space = 0
    count_special = 0

    input_string = input("Vui lòng nhập một chuỗi bất kỳ: ")
    for char in input_string:
        if char.isupper():
            count_upper += 1
        elif char.islower():
            count_lower += 1
        elif char.isdigit():
            count_digit += 1
        elif char.isspace():
            count_space += 1
        else:
            count_special += 1

    print("\n" + "- " * 10)
    print("KẾT QUẢ PHÂN TÍCH CHUỖI")
    print("- " * 10)
    print(f"Tổng số ký tự: {len(input_string)}")
    print(f"Số chữ IN HOA: {count_upper}")
    print(f"Số chữ in thường: {count_lower}")
    print(f"Số chữ là chữ số: {count_digit}")
    print(f"Số chữ là khoảng trắng: {count_space}")
    print(f"Số chữ là ký tự đặc biệt: {count_special}")
    print("- " * 10)

analyze_string()