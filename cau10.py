import time
import os
import platform

HINH_1 = """
        *
      * *
    * * *
* * * * * * *
    * * *
    * *
     *
"""

HINH_2 = """
     * *
    * * *
   * * * *
* * * * * * *
* * *
  * *
  *
"""


HINH_3 = """
* * * * * * *
      *
      *
      *
      * * *
    * * * *
* * * * * * * *
"""


HINH_4 = """
* * * * * * *
      *
      *
      * * *
          *
          *
* * * * * * * *
"""

def clear_screen():

    if platform.system() == "Windows":
        os.system('cls')
    else:
        os.system('clear')

def draw_and_sleep(hinh_name, hinh_content, delay):
    """Vẽ hình lên màn hình, chờ (delay) giây, sau đó xóa màn hình."""
    clear_screen()
    print(f"--- Đang vẽ {hinh_name} (Chờ {delay} giây) ---")
    print(hinh_content)
    time.sleep(delay)

def main_program():
    
    danh_sach_hinh = [
        ("Hình 1", HINH_1),
        ("Hình 2", HINH_2),
        ("Hình 3", HINH_3),
        ("Hình 4", HINH_4)
    ]
    
    THOI_GIAN_CHO = 5 
    
    print("Bắt đầu vẽ 4 hình, mỗi hình cách nhau 5 giây...")
    time.sleep(1)
    for hinh_name, hinh_content in danh_sach_hinh:
        draw_and_sleep(hinh_name, hinh_content, THOI_GIAN_CHO)
        
    clear_screen()
    print("--- CHƯƠNG TRÌNH KẾT THÚC ---")
    print(f"Hình cuối cùng ({danh_sach_hinh[-1][0]}):")
    print(danh_sach_hinh[-1][1])

if __name__ == "__main__":
    main_program()