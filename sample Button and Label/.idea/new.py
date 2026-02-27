import tkinter as tk

root = tk.Tk()
root.title("Button Grid Below Entry")

# Entry widget
entry = tk.Entry(root, width=10, justify=tk.LEFT, font=('Arial', 20))
entry.grid(row=0, column=0, columnspan=3, padx=10, pady=10)

buttons = [
    ('1', 1, 0),
    ('2', 1, 1),
    ('3', 1, 2),
    ('4', 2, 0),
    ('5', 2, 1),
    ('6', 2, 2),
    ('7', 3, 0),
]

for (text, row, col) in buttons:
    btn = tk.Button(root, text=text, width=5, height=2, font=('Arial', 10))
    btn.grid(row=row, column=col, padx=5, pady=5)

root.mainloop()