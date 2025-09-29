def xac_dinh_quy():
    while True:
        try:
            thang = int(input("Nhập tháng (1 đến 12): "))
            
            if 1 <= thang <= 12:
                break
            else:
                print("Lỗi: Tháng phải là số nguyên từ 1 đến 12. Vui lòng thử lại.")
        except ValueError:
            print("Lỗi: Vui lòng nhập một số nguyên.")
    quy = (thang - 1) // 3 + 1

    print(f"\nTháng {thang} thuộc Quý {quy} trong năm.")
xac_dinh_quy()