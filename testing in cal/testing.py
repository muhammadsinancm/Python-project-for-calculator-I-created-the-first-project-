import tkinter as tk

from tes import calculate

window = tk.Tk()

entry = tk.Entry(window, font=('calibra',10), justify='right', width=20)
entry.grid(row=0, column=0, padx=10, pady=10)

first_numbers1 = None
first_numbers = 0
operator = None


def entryy(new):
    entry.insert(tk.END, new)

def addition():
    global first_numbers, operator
    first_numbers = int(entry.get())
    operator = '+'
    entry.delete(0, tk.END)

def subtraction():
    global first_numbers, operator
    first_numbers = int(entry.get())
    operator = '-'
    entry.delete(0, tk.END)

def multiplication():
    global first_numbers, operator
    first_numbers = int(entry.get())
    operator = '*'
    entry.delete(0, tk.END)

def last():
    global first_numbers, operator
    second_numbers = int(entry.get())

    if operator == '+':
        calculate = first_numbers + second_numbers
        entry.delete(0, tk.END)
        entry.insert(tk.END, str(calculate))

    elif operator == '-':
        calculate = first_numbers - second_numbers
        entry.delete(0, tk.END)
        entry.insert(tk.END, str(calculate))

    elif operator == '*':
        calculate = first_numbers * second_numbers
        entry.delete(0, tk.END)
        entry.insert(tk.END, str(calculate))


button1 = tk.Button(window, text='1', width=5, height=2, command=lambda:entryy('1'))
button1.grid(row=1, column=0)
button2 = tk.Button(window, text='2', width=5, height=2, command=lambda:entryy('2'))
button2.grid(row=1, column=1)
button = tk.Button(window, text='+', width=5, height=2, command=addition).grid(row=2, column=0)
button4 = tk.Button(window, text='-', width=5, height=2, command=subtraction).grid(row=2, column=1)
button5 = tk.Button(window, text='*', width=5, height=2, command=multiplication).grid(row=2, column=2)


button3 = tk.Button(window, text='=', width=5, height=2, command=last)
button3.grid(row=3, column=0)

window.mainloop()