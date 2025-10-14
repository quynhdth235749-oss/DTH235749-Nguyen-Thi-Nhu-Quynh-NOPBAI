def input_ascending_sequence():
    sequence = []
    while True:
        try:
            current_number = int(input("Nhập số đầu tiên (hoặc 'q' để kết thúc): "))
            sequence.append(current_number)
            break
        except ValueError:
            print("Lỗi: Vui lòng nhập một số nguyên hợp lệ.")
    
    print("\n--- Bắt đầu nhập dãy số tăng dần ---")
    print("Nhập 'q' để kết thúc và in kết quả.")
    
    while True:
        prompt = f"Nhập số tiếp theo (phải lớn hơn {sequence[-1]}): "
        user_input = input(prompt).strip().lower()
        
        if user_input == 'q':
            break
            
        try:
            current_number = int(user_input)
            previous_number = sequence[-1]
            
            if current_number > previous_number:
                sequence.append(current_number)
            else:
                print(f"LỖI QUY CÁCH: Số bạn nhập ({current_number}) phải lớn hơn số trước đó ({previous_number}). Vui lòng nhập lại.")
                
        except ValueError:
            print("LỖI: Vui lòng nhập một số nguyên hợp lệ hoặc 'q' để kết thúc.")
            
    print("\n" + "=" * 40)
    print("Dãy số đã nhập theo thứ tự tăng dần là:")
    print(sequence)
    print(f"Tổng số phần tử: {len(sequence)}")
    print("=" * 40)

input_ascending_sequence()