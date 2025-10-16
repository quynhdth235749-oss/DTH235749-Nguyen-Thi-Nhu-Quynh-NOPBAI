import tkinter as tk
from tkinter import messagebox

def button_click(item):
    global expression
    current_text = result_display.get()

    if item == 'Clr':
        expression = ""
        result_display.set("")
    elif item == '=':
        try:
            if current_text:
                result = str(eval(current_text))
                expression = result
                result_display.set(result)
        except ZeroDivisionError:
            expression = ""
            result_display.set("Lỗi: Chia 0")
        except Exception as e:
            expression = ""
            result_display.set("Lỗi Cú pháp")
    else:
        if current_text in ("Lỗi: Chia 0", "Lỗi Cú pháp"):
             expression = ""
        is_operator = item in ('+', '-', '*', '/')
        if is_operator and not current_text and item != '-':
            return 
        if current_text and current_text[-1] in ('+', '*', '/') and is_operator and item != '-':
            expression = current_text[:-1] + item
            result_display.set(expression)
            return

        expression += str(item)
        result_display.set(expression)
root = tk.Tk()
root.title("Calculator Đơn giản")
root.geometry("250x350")
root.resizable(False, False) 
expression = ""
result_display = tk.StringVar()
display_frame = tk.Frame(root)
display_frame.pack(expand=True, fill='both')
result_label = tk.Entry(
    display_frame, 
    textvariable=result_display, 
    font=('Arial', 20), 
    bd=10, 
    relief=tk.SUNKEN, 
    justify='right'
)

result_label.pack(expand=True, fill='both')
buttons_frame = tk.Frame(root)
buttons_frame.pack(expand=True, fill='both')
buttons_frame.grid_rowconfigure(0, weight=1) 
buttons_frame.grid_rowconfigure(1, weight=1) 
buttons_frame.grid_rowconfigure(2, weight=1) 
buttons_frame.grid_rowconfigure(3, weight=1)
buttons_frame.grid_rowconfigure(4, weight=1) 
buttons_frame.grid_rowconfigure(5, weight=1)
buttons_frame.grid_columnconfigure(0, weight=1)
buttons_frame.grid_columnconfigure(1, weight=1)
buttons_frame.grid_columnconfigure(2, weight=1)
buttons_frame.grid_columnconfigure(3, weight=1)
buttons = [
    ('1', 2, 0, 1), ('2', 2, 1, 1), ('3', 2, 2, 1), 
    ('4', 1, 0, 1), ('5', 1, 1, 1), ('6', 1, 2, 1), 
    ('7', 0, 0, 1), ('8', 0, 1, 1), ('9', 0, 2, 1), 
    ('-', 3, 0, 1), ('0', 3, 1, 1), ('.', 3, 2, 1),
    
    ('+', 4, 0, 1), ('-', 4, 1, 1), ('*', 4, 2, 1), ('/', 4, 3, 1), ('=', 4, 3, 1),
    ('Clr', 5, 0, 4)
]
operators = ['+', '-', '*', '/']
special_buttons = {'=': (4, 3, 1), 'Clr': (5, 0, 4)} 
button_list = [
    ('7', 0, 0), ('8', 0, 1), ('9', 0, 2),
    ('4', 1, 0), ('5', 1, 1), ('6', 1, 2),
    ('1', 2, 0), ('2', 2, 1), ('3', 2, 2),
    ('0', 3, 1),
]

operator_list = [
    ('+', 4, 0), ('-', 4, 1), ('*', 4, 2), ('/', 4, 3),
    ('=', 3, 3), 
    ('Clr', 5, 0),
    ('.', 3, 2)
]
all_buttons = button_list + operator_list
def create_button(text, row, col, columnspan=1):

    bg_color = '#f0f0f0' 
    if text in operators:
        bg_color = '#ccc'
    elif text == 'Clr':
        bg_color = '#ff9999' 
    elif text == '=':
        bg_color = '#66ccff' 
        
    btn = tk.Button(
        buttons_frame, 
        text=text, 
        font=('Arial', 14), 
        bd=5, 
        command=lambda t=text: button_click(t),
        bg=bg_color
    )
    btn.grid(row=row, column=col, sticky='nsew', padx=1, pady=1, columnspan=columnspan)
create_button('7', 0, 0)
create_button('8', 0, 1)
create_button('9', 0, 2)
create_button('4', 1, 0)
create_button('5', 1, 1)
create_button('6', 1, 2)
create_button('1', 2, 0)
create_button('2', 2, 1)
create_button('3', 2, 2)
create_button('-', 3, 0) 
create_button('0', 3, 1)
create_button('.', 3, 2)
create_button('+', 4, 0)
create_button('-', 4, 1)
create_button('*', 4, 2)
create_button('/', 4, 3)
create_button('+', 4, 0)
create_button('-', 4, 1)
create_button('*', 4, 2)
create_button('/', 4, 3) 
create_button('=', 5, 3) 
create_button('Clr', 6, 0, 4) 
root.mainloop()