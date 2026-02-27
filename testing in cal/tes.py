import tkinter as tk

window = tk.Tk()

entry = tk.Entry(window, font=('calibra', 10), justify='right', width=20)
entry.grid(row=0, column=0, columnspan=2, padx=10, pady=10)

first_number = None
operator = None

def entryy(new):
    entry.insert(tk.END, new)

def set_addition():
    global first_number, operator
    try:
        first_number = int(entry.get())
        operator = '+'
        entry.delete(0, tk.END)  # Remove from display
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

def calculate():
    global first_number, operator
    try:
        second_number = int(entry.get())
        if operator == '+':
            result = first_number + second_number
            entry.delete(0, tk.END)
            entry.insert(0, str(result))
            print(result)
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

button1 = tk.Button(window, text='1', width=5, height=2, command=lambda: entryy('1'))
button1.grid(row=1, column=0)

button2 = tk.Button(window, text='2', width=5, height=2, command=lambda: entryy('2'))
button2.grid(row=1, column=1)

button_add = tk.Button(window, text='+', width=5, height=2, command=set_addition)
button_add.grid(row=2, column=0)

button_eq = tk.Button(window, text='=', width=5, height=2, command=calculate)
button_eq.grid(row=2, column=1)

window.mainloop()
