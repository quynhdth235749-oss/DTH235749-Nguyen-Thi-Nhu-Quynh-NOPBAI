def input_matrix():
    while True:
        try:
            R = int(input("Nhập số hàng (Rows): "))
            C = int(input("Nhập số cột (Cols): "))
            if R <= 0 or C <= 0:
                print("Lỗi: Số hàng và số cột phải là số nguyên dương.")
                continue
            break
        except ValueError:
            print("Lỗi: Vui lòng nhập số nguyên hợp lệ.")

    matrix = []
    print(f"Bắt đầu nhập {R}x{C} phần tử:")
    for i in range(R):
        row = []
        for j in range(C):
            while True:
                try:
                    val = float(input(f"Nhập phần tử [{i}][{j}]: "))
                    row.append(val)
                    break
                except ValueError:
                    print("Lỗi: Vui lòng nhập số thực hợp lệ.")
        matrix.append(row)
    
    return matrix, R, C

def print_matrix(matrix, name="Matrix"):
    """In ma trận ra màn hình."""
    print(f"\n--- {name} ---")
    for row in matrix:
        print([f"{x:^8.2f}" for x in row])
    print("-" * (len(matrix[0]) * 10))