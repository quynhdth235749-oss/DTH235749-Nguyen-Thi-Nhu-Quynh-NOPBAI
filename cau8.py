def sort_and_print_descending():
    M = []
    while True:
        try:
            n = int(input("Nhập số lượng phần tử N: "))
            if n > 0:
                break
            else:
                print("N phải là số nguyên dương.")
        except ValueError:
            print("Vui lòng nhập một số nguyên hợp lệ.")
    print(f"Bắt đầu nhập {n} số thực:")
    for i in range(n):
        while True:
            try:
                element = float(input(f"Nhập phần tử M[{i}]: "))
                M.append(element)
                break
            except ValueError:
                print("Vui lòng nhập một số thực hợp lệ.")
    M.sort(reverse=True)
    print("\n" + "=" * 30)
    print("Dãy số sau khi sắp xếp giảm dần:")
    print(M)
    print("=" * 30)

sort_and_print_descending()