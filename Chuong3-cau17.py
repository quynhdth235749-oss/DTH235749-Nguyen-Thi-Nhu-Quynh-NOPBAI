n, m = 0, 100
while n != m:
    try:
        n = int(input("Nhập n: "))
    except ValueError:
        print("Vui lòng nhập một số nguyên hợp lệ.")
        continue 
    if n < 0:
        break    
    print("n", n)  
print("Kết thúc vòng lặp. Giá trị cuối cùng của n là:", n)