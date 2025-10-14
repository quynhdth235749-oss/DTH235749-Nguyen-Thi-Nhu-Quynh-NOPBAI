import os

def get_filename_with_extension(file_path):
    return os.path.basename(file_path)

def get_filename_without_extension(file_path):
    full_filename = os.path.basename(file_path)
    
    filename_root, filename_ext = os.path.splitext(full_filename)
    
    return filename_root

file_path_example = r"d:\music\muabui.mp3" # Dùng r"" để tránh lỗi ký tự thoát

filename_full = get_filename_with_extension(file_path_example)
print(f"1. Tên file đầy đủ (muabui.mp3): {filename_full}")

filename_root = get_filename_without_extension(file_path_example)
print(f"2. Tên file không mở rộng (muabui): {filename_root}")

file_path_2 = "/Users/user/downloads/my_favorite_song.wav"

print(f"\n--- Kiểm tra đường dẫn khác ---")
print(f"Đường dẫn: {file_path_2}")
print(f"Tên file đầy đủ: {get_filename_with_extension(file_path_2)}")
print(f"Tên file không mở rộng: {get_filename_without_extension(file_path_2)}")