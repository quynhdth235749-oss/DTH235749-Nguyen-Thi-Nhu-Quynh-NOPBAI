import tkinter as tk
from tkinter import messagebox

def classify_bmi(bmi):
    if bmi < 18.5:
        return "Thiếu Cân", "Thấp"
    elif 18.5 <= bmi < 23:
        return "Bình Thường", "Trung Bình"
    elif 23 <= bmi < 25:
        return "Thừa Cân", "Cao"
    elif 25 <= bmi < 30:
        return "Hơi Béo", "Hơi hơi cao"
    else: # bmi >= 30
        return "Béo Phì", "Rất cao"

def calculate_bmi():
    """Hàm tính toán và hiển thị BMI, tình trạng và nguy cơ."""
    try:
        height_str = height_entry.get()
        weight_str = weight_entry.get()
        if not height_str or not weight_str:
            messagebox.showerror("Lỗi", "Vui lòng nhập đầy đủ Chiều cao và Cân nặng.")
            return
        height = float(height_str)
        weight = float(weight_str)

        if height <= 0 or weight <= 0:
            messagebox.showerror("Lỗi", "Chiều cao và Cân nặng phải là số dương.")
            return
        
        bmi_value = weight / (height ** 2)
    
        bmi_value_rounded = round(bmi_value, 2)
        
        status, risk = classify_bmi(bmi_value)
        bmi_var.set(str(bmi_value_rounded))
        status_var.set(status)
        risk_var.set(risk)
        update_status_color(status)

    except ValueError:
        messagebox.showerror("Lỗi", "Đầu vào không hợp lệ. Vui lòng nhập số.")
        bmi_var.set("")
        status_var.set("")
        risk_var.set("")
        status_result_label.config(bg="white", fg="black") 
def update_status_color(status):
    if status in ("Bình Thường", "Trung Bình"):
        color = "#99ff99" 
    elif status == "Thiếu Cân":
        color = "#ffff99" 
    elif status in ("Thừa Cân", "Hơi Béo"):
        color = "#ffcc66"
    else: 
        color = "#ff6666" 
    
    status_result_label.config(bg=color)
    risk_result_label.config(bg=color)

def exit_app():
    """Hàm đóng ứng dụng."""
    root.destroy()
root = tk.Tk()
root.title("Tính Chỉ số BMI")
root.geometry("400x450")
root.resizable(False, False)

BACKGROUND_COLOR = "#ffff66"

main_frame = tk.Frame(root, bg=BACKGROUND_COLOR, padx=20, pady=20, relief=tk.RAISED, bd=5)
main_frame.pack(expand=True, fill='both', padx=10, pady=10)

bmi_var = tk.StringVar(value="")
status_var = tk.StringVar(value="")
risk_var = tk.StringVar(value="")
tk.Label(main_frame, text="Nhập chiều cao:", font=('Arial', 12), bg=BACKGROUND_COLOR).grid(row=0, column=0, sticky='w', padx=5, pady=10)
height_entry = tk.Entry(main_frame, font=('Arial', 14), width=10, justify='center', relief=tk.SUNKEN, bd=2)
height_entry.grid(row=0, column=1, sticky='w', padx=5, pady=10)
height_entry.insert(0, "1.8") 
tk.Label(main_frame, text="Nhập cân nặng:", font=('Arial', 12), bg=BACKGROUND_COLOR).grid(row=1, column=0, sticky='w', padx=5, pady=10)
weight_entry = tk.Entry(main_frame, font=('Arial', 14), width=10, justify='center', relief=tk.SUNKEN, bd=2)
weight_entry.grid(row=1, column=1, sticky='w', padx=5, pady=10)
weight_entry.insert(0, "172")
bmi_button = tk.Button(
    main_frame, 
    text="Tính BMI", 
    font=('Arial', 12, 'bold'), 
    command=calculate_bmi, 
    bg="#3399ff", 
    fg="white", 
    relief=tk.RAISED, 
    bd=3,
    width=10
)
bmi_button.grid(row=2, column=1, sticky='w', padx=5, pady=10)
tk.Label(main_frame, text="BMI của bạn:", font=('Arial', 12), bg=BACKGROUND_COLOR).grid(row=3, column=0, sticky='w', padx=5, pady=10)
bmi_result_label = tk.Label(
    main_frame, 
    textvariable=bmi_var, 
    font=('Arial', 14, 'bold'), 
    bg="white",
    width=10,
    anchor='center',
    relief=tk.SUNKEN
)
bmi_result_label.grid(row=3, column=1, sticky='w', padx=5, pady=10)
tk.Label(main_frame, text="Tình trạng của bạn:", font=('Arial', 12), bg=BACKGROUND_COLOR).grid(row=4, column=0, sticky='w', padx=5, pady=10)
status_result_label = tk.Label(
    main_frame, 
    textvariable=status_var, 
    font=('Arial', 14, 'bold'), 
    fg="black",
    bg="white", 
    width=10,
    anchor='center',
    relief=tk.SUNKEN
)
status_result_label.grid(row=4, column=1, sticky='w', padx=5, pady=10)
tk.Label(main_frame, text="Nguy cơ phát triển bệnh:", font=('Arial', 12), bg=BACKGROUND_COLOR).grid(row=5, column=0, sticky='w', padx=5, pady=10)
risk_result_label = tk.Label(
    main_frame, 
    textvariable=risk_var, 
    font=('Arial', 14, 'bold'), 
    fg="black",
    bg="white", 
    width=10,
    anchor='center',
    relief=tk.SUNKEN
)
risk_result_label.grid(row=5, column=1, sticky='w', padx=5, pady=10)
exit_button = tk.Button(
    main_frame, 
    text="Thoát", 
    font=('Arial', 12), 
    command=exit_app, 
    bg="#cccccc", 
    relief=tk.RAISED, 
    bd=3,
    width=10
)
exit_button.grid(row=6, column=1, sticky='w', padx=5, pady=10)
calculate_bmi() 
root.mainloop()