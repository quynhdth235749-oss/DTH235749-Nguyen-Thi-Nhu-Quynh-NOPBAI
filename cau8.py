import tkinter as tk
from tkinter import messagebox

def convert_f_to_c():
    try:
        f_str = fahrenheit_entry.get()
        if not f_str:
            celsius_var.set("Độ C ở đây")
            return
        fahrenheit = float(f_str)
        celsius = (fahrenheit - 32) * (5 / 9)
        result_text = f"{celsius:.2f} °C"
        celsius_var.set(result_text)

    except ValueError:
        messagebox.showerror("Lỗi", "Đầu vào không hợp lệ. Vui lòng nhập một giá trị số.")
        celsius_var.set("Lỗi nhập liệu")
    except Exception as e:
        messagebox.showerror("Lỗi", f"Đã xảy ra lỗi: {e}")
        celsius_var.set("Lỗi")

root = tk.Tk()
root.title("Chuyển đổi Độ F sang Độ C")
root.geometry("400x200")
root.resizable(False, False)

celsius_var = tk.StringVar(value="Độ C ở đây")
main_frame = tk.Frame(root, bg="#ffee33", padx=20, pady=20, relief=tk.RAISED, bd=5)
main_frame.pack(expand=True, fill='both', padx=10, pady=10)
f_label = tk.Label(main_frame, text="Nhập độ F", font=('Arial', 12), bg="#ffee33")
f_label.grid(row=0, column=0, sticky='w', padx=5, pady=10)
fahrenheit_entry = tk.Entry(main_frame, font=('Arial', 14), width=8, justify='center', relief=tk.SUNKEN, bd=2)
fahrenheit_entry.grid(row=0, column=1, sticky='w', padx=5, pady=5, columnspan=2)
fahrenheit_entry.insert(0, "350")
convert_button = tk.Button(
    main_frame, 
    text="Chuyển", 
    font=('Arial', 12, 'bold'), 
    command=convert_f_to_c, 
    bg="#3377ff", 
    fg="white", 
    relief=tk.RAISED, 
    bd=3,
    width=8
)
convert_button.grid(row=1, column=1, sticky='w', padx=5, pady=5) 
c_label = tk.Label(main_frame, text="Độ C", font=('Arial', 12), bg="#ffee33")
c_label.grid(row=2, column=0, sticky='w', padx=5, pady=10)
celsius_result_label = tk.Label(
    main_frame, 
    textvariable=celsius_var,
    font=('Arial', 14, 'bold'), 
    bg="#ffee33", 
    fg="black",
    width=10,
    anchor='w'
)
celsius_result_label.grid(row=2, column=1, sticky='w', padx=5, pady=10)
main_frame.grid_columnconfigure(0, weight=1) 
main_frame.grid_columnconfigure(1, weight=1) 
convert_f_to_c() 
root.mainloop()