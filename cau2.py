import os
FILE_NAME = "data.txt"

def create_sample_file():
    if not os.path.exists(FILE_NAME):
        sample_data = """5,6,8,9,-5
                        -9,5,4,7,8
                        6,7,8,3,6,46,7,2,-6,-7"""
        with open(FILE_NAME, 'w', encoding='utf-8') as f:
            f.write(sample_data)
        print(f"Đã tạo file mẫu '{FILE_NAME}'.")
    else:
        print(f"Sử dụng file '{FILE_NAME}' đã có.")

def read_and_display_lists(filename):
    all_lists = []
    print("\n--- a) Đọc file và Khởi tạo List từ mỗi dòng ---")
    
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            for line_number, line in enumerate(file, 1):
                parts = line.strip().split(',')
                try:
                    int_list = [int(p) for p in parts]
                    all_lists.append(int_list)
                    print(f"Dòng {line_number}: {int_list}")
                except ValueError:
                    print(f"Lỗi: Dòng {line_number} chứa ký tự không phải số.")
                    
        return all_lists
        
    except FileNotFoundError:
        print(f"Lỗi: Không tìm thấy file '{filename}'.")
        return []
def display_negative_numbers(list_of_lists):
    print("\n--- b) Xuất các số âm trên mỗi dòng ---")
    
    if not list_of_lists:
        print("Danh sách rỗng, không có số âm nào để hiển thị.")
        return
        
    for i, current_list in enumerate(list_of_lists, 1):
        negative_numbers = [num for num in current_list if num < 0]
        
        print(f"Dòng {i} ({current_list}): Các số âm là: {negative_numbers}")
def main():
    create_sample_file()
    data_lists = read_and_display_lists(FILE_NAME)
    if data_lists:
        display_negative_numbers(data_lists)

if __name__ == "__main__":
    main()