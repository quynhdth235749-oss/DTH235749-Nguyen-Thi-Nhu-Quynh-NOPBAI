import re

def NegativeNumberInStrings(input_string): 
    pattern = r'-\d+'
    negative_numbers = re.findall(pattern, input_string)

    final_negative_numbers = []

    
    for match in negative_numbers:

        final_negative_numbers.append(match)

    if final_negative_numbers:
        print(f"Các số nguyên âm tìm được trong chuỗi \"{input_string}\" là:")
        for num in final_negative_numbers:
            print(num)
    else:
        print(f"Không tìm thấy số nguyên âm nào trong chuỗi \"{input_string}\".")
input_str_1 = "abc-5xyz-12k9l--p"
print("\n--- Ví dụ 1 ---")
NegativeNumberInStrings(input_str_1)

input_str_2 = "Gia_tri: 10, -1, -500. Doi_lai_la_2"
print("\n--- Ví dụ 2 ---")
NegativeNumberInStrings(input_str_2)