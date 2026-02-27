import tkinter as tk

window = tk.Tk()
entry = tk.Entry(window, width=20)
entry.grid(row=0, column=0, columnspan=4)

# Shared list to store clicked values
clicked_values = []

# Click function: store the value and update entry
def click(text_input):
    clicked_values.append(text_input)
    entry.insert(tk.END, text_input)

# Addition function: access stored values
def addition():
    result = 0
    for val in clicked_values:
        try:
            result += int(val)
        except ValueError:
            pass
    print(f"Sum: {result}")
    clicked_values.clear()  # Clear for next calculation
    entry.delete(0, tk.END)
    entry.insert(0, str(result))

# Buttons
button1 = tk.Button(window, text='1', width=7, height=3, command=lambda: click('1'), font=('Arial', 9))
button1.grid(row=4, column=0, padx=1, pady=1)

button_addition = tk.Button(window, text='+', width=7, height=3, command=addition)
button_addition.grid(row=4, column=1, padx=1, pady=1)

window.mainloop()
