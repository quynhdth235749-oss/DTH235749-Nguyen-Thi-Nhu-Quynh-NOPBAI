def kiem_tra_nam_nhuan(nam):
    return (nam % 4 == 0 and nam % 100 != 0) or (nam % 400 == 0)

def so_ngay_trong_thang(thang, nam):
    if thang in [1, 3, 5, 7, 8, 10, 12]:
        return 31
    elif thang in [4, 6, 9, 11]:
        return 30
    elif thang == 2:
        return 29 if kiem_tra_nam_nhuan(nam) else 28
    return 0 

def kiem_tra_ngay_hop_le(ngay, thang, nam):
    if nam <= 0 or thang < 1 or thang > 12 or ngay < 1:
        return False
    
    ngay_toi_da = so_ngay_trong_thang(thang, nam)
    if ngay > ngay_toi_da:
        return False
        
    return True

def tim_ngay_ke_sau(ngay, thang, nam):
    
    ngay_toi_da = so_ngay_trong_thang(thang, nam)
    
    if ngay < ngay_toi_da:
        return ngay + 1, thang, nam
    else:
        if thang < 12:
            return 1, thang + 1, nam
        else:
            return 1, 1, nam + 1

def nhap_va_tim_ngay_ke_sau():
    
    print("--- CHƯƠNG TRÌNH TÌM NGÀY KẾ SAU ---")
    while True:
        try:
            ngay = int(input("Nhập ngày (dd): "))
            thang = int(input("Nhập tháng (mm): "))
            nam = int(input("Nhập năm (yyyy): "))
        
            if kiem_tra_ngay_hop_le(ngay, thang, nam):
                break
            else:
                print("\nNgày tháng năm bạn nhập KHÔNG HỢP LỆ! Vui lòng nhập lại.")
        
        except ValueError:
            print("Lỗi: Vui lòng nhập các giá trị là số nguyên.")
    ngay_moi, thang_moi, nam_moi = tim_ngay_ke_sau(ngay, thang, nam)
    print("\n------------------------------------")
    print(f"Ngày bạn đã nhập: {ngay:02d}/{thang:02d}/{nam}")
    print(f"Ngày kế sau là:   {ngay_moi:02d}/{thang_moi:02d}/{nam_moi}")
    print("------------------------------------")
nhap_va_tim_ngay_ke_sau()