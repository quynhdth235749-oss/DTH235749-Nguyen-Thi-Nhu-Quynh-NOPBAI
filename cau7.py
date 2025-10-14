import math
print("Nhập toạ độ điểm A:")
xA = float(input("Nhập xA: "))
yA = float(input("Nhập yA: "))

print("\nNhập toạ độ điểm B:")
xB = float(input("Nhập xB: "))
yB = float(input("Nhập yB: "))

delta_x_squared = (xB - xA)**2 

delta_y_squared = (yB - yA)**2

sum_of_squares = delta_x_squared + delta_y_squared

dAB = math.sqrt(sum_of_squares)

print(f"\nToạ độ điểm A: ({xA}, {yA})")
print(f"Toạ độ điểm B: ({xB}, {yB})")
print(f"Độ dài đoạn AB là: {dAB}")
print(f"Độ dài đoạn AB (làm tròn): {dAB:.3f}")