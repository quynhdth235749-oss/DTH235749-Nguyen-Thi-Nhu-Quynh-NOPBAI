import csv
import random
import os

FILE_NAME = "data_ngau_nhien.csv"
NUM_LINES = 10
NUM_PER_LINE = 10
DELIMITER = ';' # Sử dụng dấu chấm phẩy theo yêu cầu

# --- 1. HÀM TẠO VÀ LƯU FILE CSV ---

def create_random_csv_file(filename, num_lines, num_per_line, min_val=1, max_val=100):
    """
    Tạo một file CSV chứa các số nguyên ngẫu nhiên.
    Mỗi dòng có 10 số, cách nhau bởi dấu ';'.
    """
    print(f"Bắt đầu tạo file CSV '{filename}'...")
    
    try:
        with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
            # Đối tượng writer được khởi tạo với delimiter là ';'
            writer = csv.writer(csvfile, delimiter=DELIMITER)
            
            # Khởi tạo 10 dòng
            for i in range(num_lines):
                # Tạo 10 số nguyên ngẫu nhiên trong khoảng [min_val, max_val]
                random_numbers = [random.randint(min_val, max_val) for _ in range(num_per_line)]
                
                # Ghi dòng dữ liệu vào file
                writer.writerow(random_numbers)
                
        print(f"✅ Đã tạo file '{filename}' thành công với {num_lines} dòng dữ liệu ngẫu nhiên.")
        
    except Exception as e:
        print(f"Lỗi xảy ra khi tạo file: {e}")

# --- 2. HÀM ĐỌC FILE CSV VÀ TÍNH TỔNG ---

def read_and_sum_csv_file(filename):
    """
    Đọc file CSV, chuyển đổi các giá trị thành số nguyên và tính tổng mỗi dòng.
    """
    print(f"\nBắt đầu đọc file CSV '{filename}' và tính tổng mỗi dòng...")
    
    if not os.path.exists(filename):
        print(f"Lỗi: Không tìm thấy file '{filename}'. Vui lòng tạo file trước.")
        return

    try:
        # Mở file với newline='' và delimiter là ';'
        with open(filename, newline='', encoding='utf-8') as csvfile:
            reader = csv.reader(csvfile, delimiter=DELIMITER)
            
            # Duyệt qua từng dòng trong file
            for line_number, row in enumerate(reader, 1):
                total = 0
                
                # Chuyển đổi và tính tổng các phần tử
                for item in row:
                    try:
                        # Chuyển chuỗi thành số nguyên
                        value = int(item.strip())
                        total += value
                    except ValueError:
                        # Xử lý nếu gặp ký tự không phải số
                        print(f"[CẢNH BÁO] Dòng {line_number}: Bỏ qua giá trị không phải số '{item}'")
                        
                print(f"Dòng {line_number} (Số lượng {len(row)} phần tử): Tổng giá trị là {total}")
                
    except Exception as e:
        print(f"Lỗi xảy ra khi đọc file: {e}")

# --- CHƯƠNG TRÌNH CHÍNH ---

if __name__ == "__main__":
    
    # 1. Thực hiện Yêu cầu 1: Tạo và lưu file CSV
    create_random_csv_file(FILE_NAME, NUM_LINES, NUM_PER_LINE)
    
    # 2. Thực hiện Yêu cầu 2: Đọc và tính tổng các giá trị trên mỗi dòng
    read_and_sum_csv_file(FILE_NAME)
