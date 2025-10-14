import os
CATEGORY_FILE = "categories.txt"
PRODUCT_FILE = "products.txt"

CATEGORIES_DATA = []  
PRODUCTS_DATA = []  

def load_data():
    global CATEGORIES_DATA, PRODUCTS_DATA
    if os.path.exists(CATEGORY_FILE):
        with open(CATEGORY_FILE, 'r', encoding='utf-8') as f:
            for line in f:
                parts = line.strip().split(';')
                if len(parts) == 2:
                    CATEGORIES_DATA.append({'Ma': parts[0], 'Ten': parts[1]})
    
    if os.path.exists(PRODUCT_FILE):
        with open(PRODUCT_FILE, 'r', encoding='utf-8') as f:
            for line in f:
                parts = line.strip().split(';')
                if len(parts) == 4:
                    try:
                        PRODUCTS_DATA.append({
                            'Ma': parts[0],
                            'Ten': parts[1],
                            'DonGia': float(parts[2]),
                            'MaDanhMuc': parts[3]
                        })
                    except ValueError:
                        print(f"Lỗi đọc dữ liệu Đơn giá trong file {PRODUCT_FILE}: {line.strip()}")

def save_data():
    
    with open(CATEGORY_FILE, 'w', encoding='utf-8') as f:
        for cat in CATEGORIES_DATA:
            f.write(f"{cat['Ma']};{cat['Ten']}\n")
    
    with open(PRODUCT_FILE, 'w', encoding='utf-8') as f:
        for prod in PRODUCTS_DATA:
            f.write(f"{prod['Ma']};{prod['Ten']};{prod['DonGia']};{prod['MaDanhMuc']}\n")
    
    print("\n[Hệ thống] Đã lưu tất cả dữ liệu thành công vào các file Text.")
def find_category_by_code(ma_dm):
    """Tìm danh mục theo mã."""
    for cat in CATEGORIES_DATA:
        if cat['Ma'].upper() == ma_dm.upper():
            return cat
    return None

def find_product_by_code(ma_sp):
    """Tìm sản phẩm theo mã."""
    for prod in PRODUCTS_DATA:
        if prod['Ma'].upper() == ma_sp.upper():
            return prod
    return None

def display_products(product_list, title="DANH SÁCH SẢN PHẨM"):
    """Hiển thị danh sách sản phẩm theo định dạng bảng."""
    print("\n" + "=" * 80)
    print(f"{title:^80}")
    print("=" * 80)
    if not product_list:
        print("Danh sách sản phẩm trống.")
        return
        
    print(f"{'Mã SP':<10}{'Tên Sản phẩm':<35}{'Đơn Giá':>15}{'Mã Danh mục':>15}")
    print("-" * 80)
    for prod in product_list:
        ma_dm = prod['MaDanhMuc']
        print(f"{prod['Ma']:<10}{prod['Ten']:<35}{prod['DonGia']:>15,.0f}{ma_dm:>15}")
    print("=" * 80)
def manage_categories():
    """Menu quản lý danh mục đơn giản."""
    print("\n--- QUẢN LÝ DANH MỤC ---")
    print(f"Tổng số danh mục hiện tại: {len(CATEGORIES_DATA)}")
    
    for cat in CATEGORIES_DATA:
        print(f"[{cat['Ma']}] - {cat['Ten']}")
        
    choice = input("\nChọn thao tác: (A)dd/Thêm, (E)dit/Sửa, (D)elete/Xóa, (B)ack/Quay lại: ").upper()
    
    if choice == 'A':
        ma = input("Nhập Mã Danh mục mới: ").strip()
        if find_category_by_code(ma):
            print("Lỗi: Mã danh mục đã tồn tại.")
            return
        ten = input("Nhập Tên Danh mục: ").strip()
        CATEGORIES_DATA.append({'Ma': ma, 'Ten': ten})
        print(f"Đã thêm danh mục [{ma}] thành công.")
        
    elif choice == 'E':
        ma = input("Nhập Mã Danh mục cần sửa: ").strip()
        cat = find_category_by_code(ma)
        if cat:
            new_ten = input(f"Nhập Tên mới cho '{cat['Ten']}' (Để trống nếu không đổi): ").strip()
            if new_ten:
                cat['Ten'] = new_ten
                print(f"Đã sửa tên danh mục [{ma}] thành công.")
            else:
                print("Không có thay đổi.")
        else:
            print("Lỗi: Không tìm thấy Mã Danh mục này.")

    elif choice == 'D':
        ma = input("Nhập Mã Danh mục cần xóa: ").strip()
        cat = find_category_by_code(ma)
        if cat:
            if any(prod['MaDanhMuc'].upper() == ma.upper() for prod in PRODUCTS_DATA):
                print("LỖI: Không thể xóa danh mục này vì có sản phẩm đang thuộc về nó.")
                return
                
            CATEGORIES_DATA.remove(cat)
            print(f"Đã xóa danh mục [{ma}] thành công.")
        else:
            print("Lỗi: Không tìm thấy Mã Danh mục này.")
            
    elif choice == 'B':
        return
    else:
        print("Lựa chọn không hợp lệ.")
        
    save_data()

def add_product():
    """Lưu mới một sản phẩm."""
    print("\n--- LƯU MỚI SẢN PHẨM ---")
    ma = input("Nhập Mã Sản phẩm: ").strip()
    if find_product_by_code(ma):
        print("Lỗi: Mã sản phẩm đã tồn tại.")
        return
        
    ten = input("Nhập Tên Sản phẩm: ").strip()
    
    while True:
        try:
            don_gia = float(input("Nhập Đơn Giá (VND): "))
            if don_gia >= 0:
                break
            print("Đơn giá phải là số không âm.")
        except ValueError:
            print("Vui lòng nhập một số hợp lệ.")
            
    while True:
        ma_dm = input("Nhập Mã Danh mục (Ví dụ: DM1): ").strip()
        if find_category_by_code(ma_dm):
            break
        print("Lỗi: Mã Danh mục không tồn tại. Vui lòng kiểm tra lại.")

    PRODUCTS_DATA.append({
        'Ma': ma, 
        'Ten': ten, 
        'DonGia': don_gia, 
        'MaDanhMuc': ma_dm
    })
    print(f"Đã thêm sản phẩm '{ten}' thành công.")
    save_data()

def edit_product():
    print("\n--- SỬA SẢN PHẨM ---")
    ma = input("Nhập Mã Sản phẩm cần sửa: ").strip()
    prod = find_product_by_code(ma)
    
    if prod:
        print(f"Đang sửa sản phẩm: {prod['Ten']}")
        
        new_ten = input(f"Nhập Tên mới ({prod['Ten']}): ").strip()
        if new_ten: prod['Ten'] = new_ten
        
        while True:
            new_gia = input(f"Nhập Đơn Giá mới ({prod['DonGia']}): ").strip()
            if not new_gia: break
            try:
                new_gia_float = float(new_gia)
                if new_gia_float >= 0:
                    prod['DonGia'] = new_gia_float
                    break
                print("Đơn giá phải là số không âm.")
            except ValueError:
                print("Vui lòng nhập một số hợp lệ.")

        while True:
            new_ma_dm = input(f"Nhập Mã Danh mục mới ({prod['MaDanhMuc']}): ").strip()
            if not new_ma_dm: break
            if find_category_by_code(new_ma_dm):
                prod['MaDanhMuc'] = new_ma_dm
                break
            print("Lỗi: Mã Danh mục không tồn tại.")
            
        print(f"Đã cập nhật sản phẩm [{ma}] thành công.")
        save_data()
    else:
        print("Lỗi: Không tìm thấy Mã Sản phẩm này.")

def delete_product():
    print("\n--- XÓA SẢN PHẨM ---")
    ma = input("Nhập Mã Sản phẩm cần xóa: ").strip()
    prod = find_product_by_code(ma)
    
    if prod:
        PRODUCTS_DATA.remove(prod)
        print(f"Đã xóa sản phẩm '{prod['Ten']}' thành công.")
        save_data()
    else:
        print("Lỗi: Không tìm thấy Mã Sản phẩm này.")

def search_products():
    print("\n--- TÌM KIẾM SẢN PHẨM ---")
    keyword = input("Nhập Mã hoặc Tên Sản phẩm cần tìm: ").strip().lower()
    
    results = []
    for prod in PRODUCTS_DATA:
        if keyword in prod['Ma'].lower() or keyword in prod['Ten'].lower():
            results.append(prod)
            
    display_products(results, f"KẾT QUẢ TÌM KIẾM CHO '{keyword}'")

def sort_products():
    print("\n--- SẮP XẾP SẢN PHẨM ---")
    
    if not PRODUCTS_DATA:
        print("Danh sách sản phẩm trống, không thể sắp xếp.")
        return
    sorted_list = sorted(PRODUCTS_DATA, key=lambda p: p['DonGia'], reverse=True)
    
    display_products(sorted_list, "DANH SÁCH SẢN PHẨM SẮP XẾP THEO ĐƠN GIÁ GIẢM DẦN")
def main():
    load_data()
    print("--- CHƯƠNG TRÌNH QUẢN LÝ SẢN PHẨM ---")
    print(f"Đã tải {len(CATEGORIES_DATA)} Danh mục và {len(PRODUCTS_DATA)} Sản phẩm.")

    while True:
        print("\n\n=============== MENU HỆ THỐNG ===============")
        print("1. Quản lý Danh mục (Thêm/Sửa/Xóa)")
        print("2. LƯU MỚI Sản phẩm")
        print("3. SỬA Sản phẩm")
        print("4. XÓA Sản phẩm")
        print("5. XUẤT Danh sách Sản phẩm")
        print("6. TÌM KIẾM Sản phẩm")
        print("7. SẮP XẾP Sản phẩm (theo Đơn giá giảm dần)")
        print("8. THOÁT (Tự động Lưu dữ liệu)")
        print("=============================================")
        
        choice = input("Vui lòng chọn chức năng (1-8): ").strip()

        if choice == '1':
            manage_categories()
        elif choice == '2':
            add_product()
        elif choice == '3':
            edit_product()
        elif choice == '4':
            delete_product()
        elif choice == '5':
            display_products(PRODUCTS_DATA)
        elif choice == '6':
            search_products()
        elif choice == '7':
            sort_products()
        elif choice == '8':
            save_data()
            print("\nChương trình đã kết thúc. Hẹn gặp lại!")
            break
        else:
            print("Lựa chọn không hợp lệ. Vui lòng chọn lại.")

if __name__ == "__main__":
    main()