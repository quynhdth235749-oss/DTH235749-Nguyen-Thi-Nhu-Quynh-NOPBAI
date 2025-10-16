import tkinter as tk
from tkinter import messagebox

THIEN_CAN = ["Canh", "Tân", "Nhâm", "Quý", "Giáp", "Ất", "Bính", "Đinh", "Mậu", "Kỷ"]
DIA_CHI = ["Thân", "Dậu", "Tuất", "Hợi", "Tý", "Sửu", "Dần", "Mão", "Thìn", "Tỵ", "Ngọ", "Mùi"]

CAN_CHINH = ["Giáp", "Ất", "Bính", "Đinh", "Mậu", "Kỷ", "Canh", "Tân", "Nhâm", "Quý"] # Giáp = 0
CHI_CHINH = ["Tý", "Sửu", "Dần", "Mão", "Thìn", "Tỵ", "Ngọ", "Mùi", "Thân", "Dậu", "Tuất", "Hợi"] # Tý = 0

def convert_solar_to_lunar():
    try:
        year_str = year_entry.get()
        if not year_str:
            messagebox.showerror("Lỗi", "Vui lòng nhập năm Dương lịch.")
            return

        solar_year = int(year_str)

        if solar_year < 0:
            messagebox.showerror("Lỗi", "Năm phải là số nguyên dương.")
            return
        can_index = (solar_year - 4) % 10
        thien_can = CAN_CHINH[can_index]
        chi_index = (solar_year - 4) % 12
        dia_chi = CHI_CHINH[chi_index]

        lunar_year = f"{thien_can} {dia_chi}"
        lunar_year_var.set(lunar_year)

    except ValueError:
        messagebox.showerror("Lỗi", "Đầu vào không hợp lệ. Vui lòng nhập số nguyên.")
    except Exception as e:
        messagebox.showerror("Lỗi", f"Đã xảy ra lỗi: {e}")

root = tk.Tk()
root.title("Chuyển đổi Dương - Âm Lịch")
root.geometry("400x200")
root.resizable(False, False)
lunar_year_var = tk.StringVar(value="")
main_frame = tk.Frame(root, bg="#ffcc00", padx=20, pady=20, relief=tk.RAISED, bd=5)
main_frame.pack(expand=True, fill='both', padx=10, pady=10)
solar_label = tk.Label(main_frame, text="Nhập năm dương:", font=('Arial', 12), bg="#ffcc00")
solar_label.grid(row=0, column=0, sticky='w', padx=5, pady=10)
year_entry = tk.Entry(main_frame, font=('Arial', 14), width=10, justify='center', relief=tk.SUNKEN, bd=2)
year_entry.grid(row=0, column=1, sticky='we', padx=5, pady=10)
year_entry.insert(0, "1982") 
convert_button = tk.Button(
    main_frame, 
    text="Chuyển", 
    font=('Arial', 12, 'bold'), 
    command=convert_solar_to_lunar, 
    bg="#3399ff",
    fg="white", 
    relief=tk.RAISED, 
    bd=3,
    width=10
)
convert_button.grid(row=1, column=1, sticky='n', padx=5, pady=5)
lunar_label = tk.Label(main_frame, text="Năm âm:", font=('Arial', 12), bg="#ffcc00")
lunar_label.grid(row=2, column=0, sticky='w', padx=5, pady=10)
lunar_result_label = tk.Label(
    main_frame, 
    textvariable=lunar_year_var, 
    font=('Arial', 14, 'bold'), 
    bg="#ffcc00", 
    fg="black",
    width=10,
    anchor='w'
)
lunar_result_label.grid(row=2, column=1, sticky='w', padx=5, pady=10)
main_frame.grid_columnconfigure(1, weight=1) 
convert_solar_to_lunar() 
root.mainloop()