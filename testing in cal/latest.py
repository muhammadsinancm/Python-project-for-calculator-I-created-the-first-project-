import tkinter as tk

window = tk.Tk()

entry = tk.Entry(window, font=('calibra', 10), justify='right', width=20)
entry.grid(row=0, column=0, columnspan=2, padx=10, pady=10)

new_app = []

def entryy(num):
    entry.insert(tk.END, num)

def store_number(num):
    new_app.append(num)

def add_last_two():
    if len(new_app) >= 2:
        try:
            aa1 = int(new_app[-1])
            aa2 = int(new_app[-2])
            result = aa1 + aa2
            print(result)
            entry.delete(0, tk.END)
            entry.insert(0, str(result))
        except ValueError:
            print("Invalid input for addition")

# Buttons for 1 and 2
button1 = tk.Button(window, text='1', width=5, height=2,
                    command=lambda: [entryy('1'), store_number('1')])
button1.grid(row=1, column=0)

button2 = tk.Button(window, text='2', width=5, height=2,
                    command=lambda: [entryy('2'), store_number('2')])
button2.grid(row=1, column=1)

# '+' Button
add_button = tk.Button(window, text='+', width=5, height=2, command=add_last_two)
add_button.grid(row=2, column=0)

window.mainloop()
