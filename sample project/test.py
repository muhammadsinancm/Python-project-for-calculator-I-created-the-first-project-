import tkinter as tk

window = tk.Tk()

entry = tk.Entry(window, width=10, justify='right')
entry.grid(row=0, column
=0)
def clicks(num):
    entry.delete(0, tk.END)
    entry.insert(tk.END, num)

button = tk.Button(window, text='1', width=5, height=2, command=lambda: clicks('1')).grid(row=0, column=0)

window.mainloop()