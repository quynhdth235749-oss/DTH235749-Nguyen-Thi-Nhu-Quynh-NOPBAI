import os
import json

# --- 1. CẤU HÌNH VÀ DỮ LIỆU TOÀN CỤC ---
CLASS_FILE = "classes.json"
STUDENT_FILE = "students.json"

# Danh sách chứa dữ liệu (được load từ file khi khởi động)
CLASSES_DATA = []    # List of dicts: [{'MaLop': 'CNTT1', 'TenLop': 'Công nghệ thông tin 1'}]
STUDENTS_DATA = []   # List of dicts: [{'MaSV': 'SV001', 'TenSV': 'Trần A', 'NamSinh': 2000, 'MaLop': 'CNTT1'}]

# --- 2. HÀM XỬ LÝ FILE (LƯU VÀ ĐỌC JSON) ---

def load_data():
    """Đọc dữ liệu Lớp học và Sinh viên từ JSON File."""
    global CLASSES_DATA, STUDENTS_DATA
    
    # 2a. Đọc Lớp học
    if os.path.exists(CLASS_FILE):
        try:
            with open(CLASS_FILE, 'r', encoding='utf-8') as f:
                CLASSES_DATA = json.load(f)
        except json.JSONDecodeError:
            print(f"[CẢNH BÁO] File {CLASS_FILE} rỗng hoặc định dạng sai. Khởi tạo dữ liệu rỗng.")
    
    # 2b. Đọc Sinh viên
    if os.path.exists(STUDENT_FILE):
        try:
            with open(STUDENT_FILE, 'r', encoding='utf-8') as f:
                STUDENTS_DATA = json.load(f)
        except json.JSONDecodeError:
            print(f"[CẢNH BÁO] File {STUDENT_FILE} rỗng hoặc định dạng sai. Khởi tạo dữ liệu rỗng.")

def save_data():
    """Lưu dữ liệu Lớp học và Sinh viên vào JSON File."""
    
    # 1. Lưu Lớp học
    try:
        with open(CLASS_FILE, 'w', encoding='utf-8') as f:
            json.dump(CLASSES_DATA, f, ensure_ascii=False, indent=4)
        
        # 2. Lưu Sinh viên
        with open(STUDENT_FILE, 'w', encoding='utf-8') as f:
            json.dump(STUDENTS_DATA, f, ensure_ascii=False, indent=4)
            
        print("\n[Hệ thống] Đã lưu tất cả dữ liệu thành công vào các file JSON.")
    except Exception as e:
        print(f"[LỖI] Xảy ra lỗi khi lưu file: {e}")

# --- 3. HÀM HỖ TRỢ CHUNG ---

def find_class_by_code(ma_lop):
    """Tìm lớp theo mã."""
    for cls in CLASSES_DATA:
        if cls['MaLop'].upper() == ma_lop.upper():
            return cls
    return None

def find_student_by_code(ma_sv):
    """Tìm sinh viên theo mã."""
    for sv in STUDENTS_DATA:
        if sv['MaSV'].upper() == ma_sv.upper():
            return sv
    return None

def display_students(student_list, title="DANH SÁCH SINH VIÊN"):
    """Hiển thị danh sách sinh viên theo định dạng bảng."""
    print("\n" + "=" * 80)
    print(f"{title:^80}")
    print("=" * 80)
    if not student_list:
        print("Danh sách sinh viên trống.")
        return
        
    print(f"{'Mã SV':<10}{'Tên Sinh Viên':<35}{'Năm Sinh':>15}{'Mã Lớp':>15}")
    print("-" * 80)
    for sv in student_list:
        ma_lop = sv['MaLop']
        print(f"{sv['MaSV']:<10}{sv['TenSV']:<35}{sv['NamSinh']:>15}{ma_lop:>15}")
    print("=" * 80)

# --- 4. QUẢN LÝ LỚP HỌC ---

def manage_classes():
    """Quản lý các thao tác cơ bản với Lớp học."""
    print("\n--- QUẢN LÝ LỚP HỌC ---")
    print(f"Tổng số lớp hiện tại: {len(CLASSES_DATA)}")
    
    for cls in CLASSES_DATA:
        print(f"[{cls['MaLop']}] - {cls['TenLop']}")
        
    choice = input("\nChọn thao tác: (A)dd/Thêm, (D)elete/Xóa, (B)ack/Quay lại: ").upper()
    
    if choice == 'A':
        ma = input("Nhập Mã Lớp mới: ").strip()
        if find_class_by_code(ma):
            print("Lỗi: Mã lớp đã tồn tại.")
            return
        ten = input("Nhập Tên Lớp: ").strip()
        CLASSES_DATA.append({'MaLop': ma, 'TenLop': ten})
        print(f"Đã thêm lớp [{ma}] thành công.")
        
    elif choice == 'D':
        ma = input("Nhập Mã Lớp cần xóa: ").strip()
        cls = find_class_by_code(ma)
        if cls:
            # Kiểm tra xem có sinh viên nào thuộc lớp này không
            if any(sv['MaLop'].upper() == ma.upper() for sv in STUDENTS_DATA):
                print("LỖI: Không thể xóa lớp này vì có sinh viên đang thuộc về nó.")
                return
                
            CLASSES_DATA.remove(cls)
            print(f"Đã xóa lớp [{ma}] thành công.")
        else:
            print("Lỗi: Không tìm thấy Mã Lớp này.")
            
    elif choice == 'B':
        return
    else:
        print("Lựa chọn không hợp lệ.")
        
    save_data()

# --- 5. QUẢN LÝ SINH VIÊN (CRUD, Search, Sort) ---

def add_student():
    """Lưu mới một sinh viên."""
    print("\n--- LƯU MỚI SINH VIÊN ---")
    ma = input("Nhập Mã Sinh Viên: ").strip()
    if find_student_by_code(ma):
        print("Lỗi: Mã sinh viên đã tồn tại.")
        return
        
    ten = input("Nhập Tên Sinh Viên: ").strip()
    
    while True:
        try:
            nam_sinh = int(input("Nhập Năm Sinh: "))
            if 1950 <= nam_sinh <= 2025: # Giới hạn năm sinh hợp lý
                break
            print("Năm sinh không hợp lệ (nên nằm trong khoảng 1950-2025).")
        except ValueError:
            print("Vui lòng nhập một số nguyên hợp lệ cho năm sinh.")
            
    while True:
        ma_lop = input("Nhập Mã Lớp (Ví dụ: CNTT1): ").strip()
        if find_class_by_code(ma_lop):
            break
        print("Lỗi: Mã Lớp không tồn tại. Vui lòng kiểm tra lại.")

    STUDENTS_DATA.append({
        'MaSV': ma, 
        'TenSV': ten, 
        'NamSinh': nam_sinh, 
        'MaLop': ma_lop
    })
    print(f"Đã thêm sinh viên '{ten}' thành công.")
    save_data()

def edit_student():
    """Sửa thông tin sinh viên."""
    print("\n--- SỬA THÔNG TIN SINH VIÊN ---")
    ma = input("Nhập Mã Sinh Viên cần sửa: ").strip()
    sv = find_student_by_code(ma)
    
    if sv:
        print(f"Đang sửa sinh viên: {sv['TenSV']}")
        
        new_ten = input(f"Nhập Tên mới ({sv['TenSV']}): ").strip()
        if new_ten: sv['TenSV'] = new_ten
        
        while True:
            new_nam_sinh = input(f"Nhập Năm Sinh mới ({sv['NamSinh']}): ").strip()
            if not new_nam_sinh: break
            try:
                new_nam_sinh_int = int(new_nam_sinh)
                if 1950 <= new_nam_sinh_int <= 2025:
                    sv['NamSinh'] = new_nam_sinh_int
                    break
                print("Năm sinh không hợp lệ.")
            except ValueError:
                print("Vui lòng nhập một số nguyên hợp lệ.")

        while True:
            new_ma_lop = input(f"Nhập Mã Lớp mới ({sv['MaLop']}): ").strip()
            if not new_ma_lop: break
            if find_class_by_code(new_ma_lop):
                sv['MaLop'] = new_ma_lop
                break
            print("Lỗi: Mã Lớp không tồn tại.")
            
        print(f"Đã cập nhật sinh viên [{ma}] thành công.")
        save_data()
    else:
        print("Lỗi: Không tìm thấy Mã Sinh Viên này.")

def delete_student():
    """Xóa một sinh viên."""
    print("\n--- XÓA SINH VIÊN ---")
    ma = input("Nhập Mã Sinh Viên cần xóa: ").strip()
    sv = find_student_by_code(ma)
    
    if sv:
        STUDENTS_DATA.remove(sv)
        print(f"Đã xóa sinh viên '{sv['TenSV']}' thành công.")
        save_data()
    else:
        print("Lỗi: Không tìm thấy Mã Sinh Viên này.")

def search_students():
    """Tìm kiếm sinh viên theo Mã, Tên hoặc Mã Lớp."""
    print("\n--- TÌM KIẾM SINH VIÊN ---")
    keyword = input("Nhập Mã/Tên SV hoặc Mã Lớp cần tìm: ").strip().lower()
    
    results = []
    for sv in STUDENTS_DATA:
        if (keyword in sv['MaSV'].lower() or 
            keyword in sv['TenSV'].lower() or 
            keyword in sv['MaLop'].lower()):
            results.append(sv)
            
    display_students(results, f"KẾT QUẢ TÌM KIẾM CHO '{keyword}'")

def sort_students():
    """Sắp xếp sinh viên theo Năm Sinh (Giảm dần)."""
    print("\n--- SẮP XẾP SINH VIÊN ---")
    
    if not STUDENTS_DATA:
        print("Danh sách sinh viên trống, không thể sắp xếp.")
        return
        
    # Sắp xếp theo Năm Sinh giảm dần (người trẻ hơn lên đầu)
    sorted_list = sorted(STUDENTS_DATA, key=lambda sv: sv['NamSinh'], reverse=True)
    
    display_students(sorted_list, "DANH SÁCH SINH VIÊN SẮP XẾP THEO NĂM SINH GIẢM DẦN")

# --- 6. CHƯƠNG TRÌNH CHÍNH (MENU) ---

def main():
    # Load dữ liệu khi khởi động
    load_data()
    print("--- CHƯƠNG TRÌNH QUẢN LÝ SINH VIÊN ---")
    print(f"Đã tải {len(CLASSES_DATA)} Lớp học và {len(STUDENTS_DATA)} Sinh viên.")

    while True:
        print("\n\n=============== MENU HỆ THỐNG ===============")
        print("1. Quản lý Lớp học (Thêm/Xóa)")
        print("2. LƯU MỚI Sinh viên")
        print("3. SỬA Sinh viên")
        print("4. XÓA Sinh viên")
        print("5. XUẤT Danh sách Sinh viên")
        print("6. TÌM KIẾM Sinh viên")
        print("7. SẮP XẾP Sinh viên (theo Năm Sinh giảm dần)")
        print("8. THOÁT (Tự động Lưu dữ liệu)")
        print("=============================================")
        
        choice = input("Vui lòng chọn chức năng (1-8): ").strip()

        if choice == '1':
            manage_classes()
        elif choice == '2':
            add_student()
        elif choice == '3':
            edit_student()
        elif choice == '4':
            delete_student()
        elif choice == '5':
            display_students(STUDENTS_DATA)
        elif choice == '6':
            search_students()
        elif choice == '7':
            sort_students()
        elif choice == '8':
            save_data()
            print("\nChương trình đã kết thúc. Hẹn gặp lại!")
            break
        else:
            print("Lựa chọn không hợp lệ. Vui lòng chọn lại.")

# Khởi chạy chương trình
if __name__ == "__main__":
    main()