import tkinter as tk
from tkinter import messagebox
def process_ok():
    old_pass = old_pass_entry.get()
    new_pass = new_pass_entry.get()
    confirm_pass = confirm_pass_entry.get()

    if not old_pass or not new_pass or not confirm_pass:
        messagebox.showerror("Lỗi", "Vui lòng điền đầy đủ tất cả các trường.")
        return

    if new_pass != confirm_pass:
        messagebox.showerror("Lỗi", "Mật khẩu mới không khớp.")
        return
    messagebox.showinfo("Thành công", "Mật khẩu đã được đổi thành công!")
    old_pass_entry.delete(0, tk.END)
    new_pass_entry.delete(0, tk.END)
    confirm_pass_entry.delete(0, tk.END)
def process_cancel():
    root.destroy()
root = tk.Tk()
root.title("Enter New Password")
root.geometry("450x200")
root.resizable(False, False) 
root.config(bg="#f0f0f0") 
main_frame = tk.Frame(root, padx=10, pady=10, bg="#f0f0f0")
main_frame.pack(expand=True)

old_pass_label = tk.Label(main_frame, text="Old Password:", anchor='w', bg="#f0f0f0")
old_pass_label.grid(row=0, column=0, sticky='w', padx=5, pady=5)

old_pass_entry = tk.Entry(main_frame, show="x", width=30, relief=tk.SUNKEN) 
old_pass_entry.grid(row=0, column=1, padx=5, pady=5)

new_pass_label = tk.Label(main_frame, text="New Password:", anchor='w', bg="#f0f0f0")
new_pass_label.grid(row=1, column=0, sticky='w', padx=5, pady=5)

new_pass_entry = tk.Entry(main_frame, show="x", width=30, relief=tk.SUNKEN) 
new_pass_entry.grid(row=1, column=1, padx=5, pady=5)
confirm_pass_label = tk.Label(main_frame, text="Enter New Password Again:", anchor='w', bg="#f0f0f0")
confirm_pass_label.grid(row=2, column=0, sticky='w', padx=5, pady=5)

confirm_pass_entry = tk.Entry(main_frame, show="*", width=30, relief=tk.SUNKEN)
confirm_pass_entry.grid(row=2, column=1, padx=5, pady=5)
button_frame = tk.Frame(root, bg="#f0f0f0")
button_frame.pack(pady=10)
ok_button = tk.Button(
    button_frame, 
    text="OK", 
    width=10, 
    height=1, 
    command=process_ok, 
    bd=3, 
    relief=tk.RAISED
)
ok_button.pack(side=tk.LEFT, padx=15)
cancel_button = tk.Button(
    button_frame, 
    text="Cancel", 
    width=10, 
    height=1, 
    command=process_cancel, 
    bd=3, 
    relief=tk.RAISED
)
cancel_button.pack(side=tk.LEFT, padx=15)
root.mainloop()