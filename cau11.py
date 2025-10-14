import os
from openpyxl import Workbook, load_workbook
from openpyxl.utils.exceptions import InvalidFileException

# --- 1. CẤU HÌNH VÀ CẤU TRÚC DỮ LIỆU ---
EXCEL_FILE = "employee_data.xlsx"
SHEET_NAME = "DanhSachNhanVien"
HEADERS = ["MaNV", "TenNV", "Tuoi"]

# --- 2. HÀM XỬ LÝ FILE EXCEL (LOAD/SAVE) ---

def initialize_workbook():
    """Tạo hoặc tải workbook và đảm bảo sheet tồn tại."""
    if not os.path.exists(EXCEL_FILE):
        # Tạo Workbook mới nếu file chưa tồn tại
        wb = Workbook()
        ws = wb.active
        ws.title = SHEET_NAME
        # Ghi tiêu đề (headers)
        ws.append(HEADERS)
        wb.save(EXCEL_FILE)
        return wb
    
    try:
        # Tải Workbook nếu file đã tồn tại
        wb = load_workbook(EXCEL_FILE)
        if SHEET_NAME not in wb.sheetnames:
            # Thêm sheet nếu thiếu
            ws = wb.create_sheet(SHEET_NAME)
            ws.append(HEADERS)
            wb.save(EXCEL_FILE)
        return wb
    except InvalidFileException:
        print(f"[LỖI] File {EXCEL_FILE} không phải là file Excel hợp lệ. Vui lòng kiểm tra lại.")
        return None
    except Exception as e:
        print(f"[LỖI] Xảy ra lỗi khi tải file Excel: {e}")
        return None

def load_employees():
    """Đọc toàn bộ danh sách nhân viên từ file Excel."""
    employees = []
    wb = initialize_workbook()
    if not wb:
        return employees

    ws = wb[SHEET_NAME]
    
    # Bỏ qua hàng tiêu đề (hàng đầu tiên)
    for row_num, row in enumerate(ws.iter_rows(min_row=2, values_only=True)):
        if all(c is not None for c in row): # Chỉ xử lý các hàng có dữ liệu
            try:
                # Cột 0: Mã, Cột 1: Tên, Cột 2: Tuổi
                employees.append({
                    "MaNV": str(row[0]).strip(),
                    "TenNV": str(row[1]).strip(),
                    "Tuoi": int(row[2])
                })
            except (ValueError, IndexError):
                print(f"[CẢNH BÁO] Bỏ qua hàng {row_num + 2} do lỗi định dạng dữ liệu (Tuổi không phải số hoặc thiếu cột).")
                continue
    return employees

def save_employees(employees):
    """Ghi toàn bộ danh sách nhân viên vào file Excel."""
    wb = initialize_workbook()
    if not wb:
        return False

    ws = wb[SHEET_NAME]
    
    # Xóa dữ liệu cũ (giữ lại tiêu đề)
    ws.delete_rows(2, ws.max_row) 
    
    # Ghi dữ liệu mới
    for emp in employees:
        ws.append([emp["MaNV"], emp["TenNV"], emp["Tuoi"]])
    
    try:
        wb.save(EXCEL_FILE)
        return True
    except Exception as e:
        print(f"[LỖI] Không thể lưu file. Đảm bảo file {EXCEL_FILE} không đang mở: {e}")
        return False

# --- 3. CHỨC NĂNG PHẦN MỀM ---

def add_employee(employees):
    """Thêm một nhân viên mới và lưu vào Excel."""
    print("\n--- LƯU MỚI NHÂN VIÊN ---")
    
    # Nhập Mã NV và kiểm tra trùng lặp
    while True:
        ma_nv = input("Nhập Mã Nhân Viên (ví dụ: NV001): ").strip().upper()
        if any(emp['MaNV'] == ma_nv for emp in employees):
            print("Lỗi: Mã nhân viên đã tồn tại. Vui lòng nhập mã khác.")
        else:
            break

    ten_nv = input("Nhập Tên Nhân Viên: ").strip()
    
    # Nhập Tuổi và kiểm tra tính hợp lệ
    while True:
        try:
            tuoi = int(input("Nhập Tuổi: "))
            if 18 <= tuoi <= 100:
                break
            print("Tuổi không hợp lệ (nên trong khoảng 18-100).")
        except ValueError:
            print("Vui lòng nhập một số nguyên hợp lệ.")
    
    employees.append({
        "MaNV": ma_nv,
        "TenNV": ten_nv,
        "Tuoi": tuoi
    })
    
    if save_employees(employees):
        print(f"Đã thêm nhân viên '{ten_nv}' và lưu vào Excel thành công.")
    else:
        print("Không thể lưu file Excel.")


def display_employees(employees, title="DANH SÁCH NHÂN VIÊN HIỆN TẠI"):
    """Hiển thị danh sách nhân viên."""
    print("\n" + "=" * 50)
    print(f"{title:^50}")
    print("=" * 50)
    if not employees:
        print("Danh sách nhân viên trống.")
        return
        
    print(f"{'Mã NV':<10}{'Tên Nhân Viên':<25}{'Tuổi':>15}")
    print("-" * 50)
    for emp in employees:
        print(f"{emp['MaNV']:<10}{emp['TenNV']:<25}{emp['Tuoi']:>15}")
    print("=" * 50)


def sort_employees(employees):
    """Sắp xếp nhân viên theo Tuổi tăng dần."""
    print("\n--- SẮP XẾP NHÂN VIÊN THEO TUỔI ---")
    
    if not employees:
        print("Danh sách nhân viên trống, không thể sắp xếp.")
        return
        
    # Sắp xếp theo 'Tuoi' tăng dần (mặc định reverse=False)
    sorted_list = sorted(employees, key=lambda emp: emp['Tuoi'])
    
    # Lưu lại danh sách đã sắp xếp vào Excel
    if save_employees(sorted_list):
        print("Đã sắp xếp danh sách theo Tuổi tăng dần và lưu vào Excel.")
        display_employees(sorted_list, "DANH SÁCH NHÂN VIÊN ĐÃ SẮP XẾP (TUỔI TĂNG DẦN)")
    else:
        print("Không thể lưu file Excel sau khi sắp xếp.")


# --- 4. MENU CHÍNH ---

def main():
    print("--- PHẦN MỀM QUẢN LÝ NHÂN VIÊN (LƯU EXCEL) ---")
    
    while True:
        # Luôn load dữ liệu mới nhất từ Excel trước khi hiển thị menu
        employees = load_employees() 
        print(f"\n\n=============== MENU HỆ THỐNG ===============")
        print("1. LƯU MỚI Nhân viên vào Excel")
        print("2. ĐỌC Danh sách Nhân viên từ Excel")
        print("3. SẮP XẾP Nhân viên theo Tuổi (Tăng dần)")
        print("4. THOÁT")
        print("=============================================")
        
        choice = input("Vui lòng chọn chức năng (1-4): ").strip()

        if choice == '1':
            add_employee(employees)
        elif choice == '2':
            display_employees(employees)
        elif choice == '3':
            sort_employees(employees)
        elif choice == '4':
            print("\nChương trình đã kết thúc.")
            break
        else:
            print("Lựa chọn không hợp lệ. Vui lòng chọn lại.")

# Khởi chạy chương trình
if __name__ == "__main__":
    main()
