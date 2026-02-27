import tkinter as tk

window = tk.Tk()
window.title("Calculator")

entry = tk.Entry(window, width=20, font=('Arial', 24), bd=10, insertwidth=2, justify='right')
entry.grid(row=0, column=0, columnspan=4)

current = 0
operator = None

def click(num):
    entry.insert(tk.END, num)

def clear():
    global current, operator
    entry.delete(0, tk.END)
    current = 0
    operator = None

def operate(op):
    global current, operator
    try:
        num = float(entry.get())
    except:
        entry.delete(0, tk.END)
        return

    if operator:
        if operator == '+':
            current += num
        elif operator == '-':
            current -= num
        elif operator == '*':
            current *= num
        elif operator == '/':
            if num == 0:
                entry.delete(0, tk.END)
                entry.insert(tk.END, 'Error')
                return
            current /= num
    else:
        current = num

    operator = op
    entry.delete(0, tk.END)
    entry.insert(tk.END, str(int(current) if current == int(current) else current))

def equal():
    operate(None)

# Button definitions
buttons = [
    ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('+', 1, 3),
    ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('-', 2, 3),
    ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('*', 3, 3),
    ('0', 4, 0), ('.', 4, 1), ('C', 4, 2), ('/', 4, 3),
    ('=', 5, 0)
]

for (text, row, col) in buttons:
    if text == '=':
        tk.Button(window, text=text, padx=80, pady=20, command=equal).grid(row=row, column=col, columnspan=4)
    elif text == 'C':
        tk.Button(window, text=text, padx=20, pady=20, command=clear).grid(row=row, column=col)
    elif text in '+-*/':
        tk.Button(window, text=text, padx=20, pady=20, command=lambda t=text: operate(t)).grid(row=row, column=col)
    else:
        tk.Button(window, text=text, padx=20, pady=20, command=lambda t=text: click(t)).grid(row=row, column=col)

window.mainloop()
