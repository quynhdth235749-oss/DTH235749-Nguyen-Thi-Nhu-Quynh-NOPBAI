import tkinter as tk

root = tk.Tk()
root.title("Hiển thị Button Styles")
root.geometry("750x300")
root.resizable(False, False)
main_frame = tk.Frame(root, padx=10, pady=10)
main_frame.pack(fill=tk.BOTH, expand=True)
relief_styles = ['raised', 'sunken', 'flat', 'ridge', 'groove', 'solid']
borderwidth_values = [0, 1, 2, 3, 4]
tk.Label(main_frame, text="", width=12).grid(row=0, column=0, padx=5, pady=5)

for col_index, relief_name in enumerate(relief_styles):
    tk.Label(main_frame, text=relief_name, font=('Arial', 10, 'bold'), width=10).grid(
        row=0, 
        column=col_index + 1, 
        padx=5, 
        pady=5
    )

for row_index, bw in enumerate(borderwidth_values):
    tk.Label(main_frame, text=f"borderwidth = {bw}", font=('Arial', 10)).grid(
        row=row_index + 1, 
        column=0, 
        sticky='w', 
        padx=5, 
        pady=5
    )
    
    for col_index, relief_name in enumerate(relief_styles):
        btn = tk.Button(
            main_frame, 
            text=relief_name,
            relief=relief_name, 
            bd=bw,              
            width=10,
            command=lambda r=relief_name, b=bw: print(f"Clicked: {r}, bw={b}")
        )
        btn.grid(
            row=row_index + 1, 
            column=col_index + 1, 
            padx=5, 
            pady=5
        )
root.mainloop()