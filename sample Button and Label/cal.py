import tkinter as tk

# Global variables
first_number = None
operator = None


def calculation(new_operator):
    global first_number, operator

    try:
        second_number = float(entry.get())

        if operator is not None and first_number is not None:
            # Perform the operation based on the operator
            if operator == '+':
                result = first_number + second_number
            elif operator == '-':
                result = first_number - second_number
            elif operator == '*':
                result = first_number * second_number
            elif operator == '/':
                if second_number == 0:
                    raise ZeroDivisionError  # Handle division by zero
                result = first_number / second_number

            # Convert result to integer if it has no decimal part
            if result == int(result):
                result = int(result)

            # Update the entry field with the result
            entry.delete(0, tk.END)
            entry.insert(tk.END, str(result))
            first_number = result  # Use the result for the next calculation base

        else:
            # If no operator yet, store the first number
            first_number = second_number

        # Set the new operator
        operator = new_operator
        entry.delete(0, tk.END)  # Clear the entry for the next number input

    except ValueError:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Error")  # Handle invalid input
    except ZeroDivisionError:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Cannot divide by 0")  # Handle division by zero error


# GUI Setup
root = tk.Tk()
root.title("Calculator")

entry = tk.Entry(root, width=16, font=('Arial', 24), borderwidth=2, relief='solid')
entry.grid(row=0, column=0, columnspan=4)

# Add buttons for numbers and operators (simplified example)
button_1 = tk.Button(root, text="1", command=lambda: entry.insert(tk.END, "1"))
button_1.grid(row=1, column=0)
button_2 = tk.Button(root, text="2", command=lambda: entry.insert(tk.END, "2"))
button_2.grid(row=1, column=1)
button_plus = tk.Button(root, text="+", command=lambda: calculation('+'))
button_plus.grid(row=1, column=2)

# Add more buttons and functionality as needed

root.mainloop()
