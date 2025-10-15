import tkinter as tk

def click_button(value):
    current = entry.get()
    entry.delete(0, tk.END)
    entry.insert(0, current + value)

def clear():
    entry.delete(0, tk.END)

def calculate():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, str(result))
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

root = tk.Tk()
root.title("ماشین حساب")

entry = tk.Entry(root, width=16, font=('Arial', 24), bd=2, relief='ridge', justify='right')
entry.grid(row=0, column=0, columnspan=4)

buttons = [
    '7', '8', '9', '/',
    '4', '5', '6', '*',
    '1', '2', '3', '-',
    '0', '.', 'C', '+'
]

row_val = 1
col_val = 0
for button in buttons:
    if button == 'C':
        action = clear
    else:
        action = lambda x=button: click_button(x)
    b = tk.Button(root, text=button, width=4, height=2, font=('Arial', 18), command=action)
    b.grid(row=row_val, column=col_val)
    col_val += 1
    if col_val > 3:
        col_val = 0
        row_val += 1

equal_button = tk.Button(root, text='=', width=10, height=2, font=('Arial', 18), command=calculate)
equal_button.grid(row=row_val, column=0, columnspan=4)

root.mainloop()