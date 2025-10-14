def optimize_name_string(input_str):
    words = input_str.split()
    optimized_words = []
    for word in words:
        optimized_words.append(word.capitalize())
    optimized_str = ' '.join(optimized_words)
    
    return optimized_str
input_example = """    
 TRần    
duY 
 thAnH   """

print("--- Tối Ưu Chuỗi Danh Từ ---")
print(f"Chuỗi đầu vào:\n'{input_example}'")

output = optimize_name_string(input_example)

print("\nChuỗi sau khi tối ưu:")
print(f"'{output}'")

input_str_2 = "   nGUYEN    vAN    a  "
print(f"\nKiểm tra thêm:\nInput: '{input_str_2}'")
print(f"Output: '{optimize_name_string(input_str_2)}'")