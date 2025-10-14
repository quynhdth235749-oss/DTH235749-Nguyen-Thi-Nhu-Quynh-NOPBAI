import os
FILE_NAME = "products.txt"
def input_product():
    print("\n--- NHẬP THÔNG TIN SẢN PHẨM ---")
    ma = input("Nhập Mã Sản phẩm (ví dụ: sp1): ").strip()
    ten = input("Nhập Tên Sản phẩm: ").strip()
    while True:
        try:
            don_gia = float(input("Nhập Đơn Giá (ví dụ: 15.5): "))
            if don_gia < 0:
                print("Lỗi: Đơn giá không được âm.")
            else:
                break
        except ValueError:
            print("Lỗi: Đơn giá phải là một số hợp lệ.")
            
    product_line = f"{ma};{ten};{don_gia}\n"
    
    try:
        with open(FILE_NAME, 'a', encoding='utf-8') as file:
            file.write(product_line)
        print(f"Đã lưu sản phẩm '{ten}' vào file {FILE_NAME} thành công.")
    except Exception as e:
        print(f"Lỗi khi ghi file: {e}")

def load_products_from_file():
    products = []
    if not os.path.exists(FILE_NAME):
        print(f"File '{FILE_NAME}' không tồn tại. Danh sách rỗng.")
        return products

    try:
        with open(FILE_NAME, 'r', encoding='utf-8') as file:
            for line in file:
                parts = line.strip().split(';')
                if len(parts) == 3:
                    try:
                        product = {
                            "Ma": parts[0],
                            "Ten": parts[1],
                            "DonGia": float(parts[2])
                        }
                        products.append(product)
                    except ValueError:
                        print(f"Lỗi định dạng giá trị Đơn giá trong dòng: {line.strip()}")
        return products
    except Exception as e:
        print(f"Lỗi khi đọc file: {e}")
        return []

def display_products(products, title="DANH SÁCH SẢN PHẨM"):
    print("\n" + "=" * 50)
    print(f"{title:^50}")
    print("=" * 50)
    if not products:
        print("Danh sách sản phẩm trống.")
        return

    print(f"{'Mã':<10}{'Tên Sản phẩm':<30}{'Đơn giá':>10}")
    print("-" * 50)
    for p in products:
        print(f"{p['Ma']:<10}{p['Ten']:<30}{p['DonGia']:>10.2f}")
    print("=" * 50)

def sort_products_by_price_descending(products):
    sorted_products = sorted(products, key=lambda p: p['DonGia'], reverse=True)
    return sorted_products
def main():
    while True:
        print("\n\n=============== MENU CHÍNH ===============")
        print("1. Nhập thông tin và lưu sản phẩm vào File")
        print("2. Xuất danh sách sản phẩm từ File")
        print("3. Sắp xếp sản phẩm theo Đơn giá (Giảm dần)")
        print("4. Thoát")
        print("==========================================")
        
        choice = input("Vui lòng chọn chức năng (1-4): ")

        if choice == '1':
            input_product()
        
        elif choice == '2':
            products = load_products_from_file()
            display_products(products, "DANH SÁCH SẢN PHẨM TỪ FILE")
            
        elif choice == '3':
            products = load_products_from_file()
            if products:
                sorted_list = sort_products_by_price_descending(products)
                display_products(sorted_list, "DANH SÁCH SẮP XẾP THEO ĐƠN GIÁ GIẢM DẦN")
            else:
                print("Không có sản phẩm để sắp xếp.")
            
        elif choice == '4':
            print("Cảm ơn đã sử dụng chương trình!")
            break
            
        else:
            print("Lựa chọn không hợp lệ. Vui lòng chọn lại.")
if __name__ == "__main__":
    main()