import tkinter as tk
import customtkinter

window = tk.Tk()
window.configure(bg='black')
window.title( 'claculator')


la = tk.Label(window, width=6, font=('Arial', 40), bg='black', fg='white')
la.grid(row=0, column=0, columnspan=3)

entry = tk.Entry(window,font = ('Arial', 40), width=6, justify='right', bg='black', fg='white', bd=0, highlightbackground='black', highlightcolor='black')
entry.grid(row=1, column=0, padx=5, pady=5, sticky='nsew', columnspan=4)

operator = None
add_number = 0
numbers = True

def click(text_input):
    global  numbers
    if numbers:
        entry.delete(0, tk.END)
        numbers = False
    entry.insert(tk.END, text_input)

def clear():
    global operator, add_number, numbers

    entry.delete(0, tk.END)
    operator = None
    add_number = 0
    numbers = True

def calculation(operatos):
    global operator, add_number, numbers
    try:
        second_number = float(entry.get())

    except ValueError:
        entry.delete(0, tk.END)
        return

    if operator is  None:
        entry.delete(0, tk.END)
        add_number = second_number
    else:
        if operator == '+':
            entry.delete(0, tk.END)
            add_number += second_number

        elif operator == '-':
            add_number -= second_number

        elif operator == '*':
            add_number *= second_number

        elif operator == '/':
            if second_number != 0:
                add_number /= second_number

    entry.delete(0, tk.END)
    entry.insert(tk.END, str(int(add_number) if add_number == int(add_number) else add_number))
    operator = operatos
    numbers = True

def equal():
   calculation(None)

def buttons():

    rounded_button0 = customtkinter.CTkButton(window, text='0', font=("Helvetica", 24), text_color='white', width=100, height=50, corner_radius=50, fg_color='gray17', hover_color='gray', command=lambda: click('0'))
    rounded_button0.grid(pady=5, row=7, column=0, columnspan=2, padx=5, sticky='EWNS')
    rounded_button1 = customtkinter.CTkButton(window, text='1', font=("Helvetica", 24),width=20, height=50, corner_radius=50, fg_color='gray17', hover_color='gray', command=lambda: click('1'))
    rounded_button1.grid(pady=5, row=6, column=0, padx=5)
    rounded_button2 = customtkinter.CTkButton(window, text='2', font=("Helvetica", 24), width=20, height=50, corner_radius=50, fg_color='gray17', hover_color='gray', command=lambda: click('2'))
    rounded_button2.grid(pady=5, row=6, column=1, padx=5)
    rounded_button3 = customtkinter.CTkButton(window, text='3', font=("Helvetica", 24), width=20, height=50, corner_radius=50, fg_color='gray17', hover_color='gray', command=lambda: click('3'))
    rounded_button3.grid(pady=5, row=6, column=2, padx=5)
    rounded_button4 = customtkinter.CTkButton(window, text='4', font=("Helvetica", 24), width=20, height=50, corner_radius=50, fg_color='gray17', hover_color='gray', command=lambda: click('4'))
    rounded_button4.grid(pady=5, row=5, column=0, padx=5)
    rounded_button5 = customtkinter.CTkButton(window, text='5', font=("Helvetica", 24), width=20, height=50, corner_radius=50, fg_color='gray17', hover_color='gray', command=lambda: click('5'))
    rounded_button5.grid(pady=5, row=5, column=1, padx=5)
    rounded_button6 = customtkinter.CTkButton(window, text='6', font=("Helvetica", 24), width=20, height=50, corner_radius=50, fg_color='gray17', hover_color='gray', command=lambda: click('6'))
    rounded_button6.grid(pady=5, row=5, column=2, padx=5)
    rounded_button7 = customtkinter.CTkButton(window, text='7', font=("Helvetica", 24), width=20, height=50, corner_radius=50, fg_color='gray17', hover_color='gray', command=lambda: click('7'))
    rounded_button7.grid(pady=5, row=4, column=0, padx=10)
    rounded_button8 = customtkinter.CTkButton(window, text='8', font=("Helvetica", 24), width=20, height=50, corner_radius=50, fg_color='gray17', hover_color='gray', command=lambda: click('8'))
    rounded_button8.grid(pady=5, row=4, column=1, padx=5)
    rounded_button9 = customtkinter.CTkButton(window, text='9', font=("Helvetica", 24), width=20, height=50, corner_radius=50, fg_color='gray17', hover_color='gray', command=lambda: click('9'))
    rounded_button9.grid(pady=5, row=4, column=2, columnspan=1, padx=5)


def click_2():
    print('')

rounded_button_addition = customtkinter.CTkButton(window, text='+', font=("Helvetica", 24), width=20, height=50, corner_radius=50, fg_color='orange', hover_color='burlywood1', command=lambda: calculation('+'))
rounded_button_addition.grid(pady=5, row=6, column=3, padx=5)
rounded_button_subtraction = customtkinter.CTkButton(window, text='-',font=("Helvetica", 24), width=20, height=50, corner_radius=50, fg_color='orange', hover_color='burlywood1', command=lambda: calculation('-'))
rounded_button_subtraction.grid(pady=5, row=5, column=3, padx=5)
rounded_button_subtraction = customtkinter.CTkButton(window, text='x', font=("Helvetica", 24), width=20, height=50, corner_radius=50, fg_color='orange', hover_color='burlywood1', command=lambda: calculation('*'))
rounded_button_subtraction.grid(pady=5, row=4, column=3, padx=5)
rounded_button_division = customtkinter.CTkButton(window, text='/', font=("Helvetica", 24), width=20, height=50, corner_radius=50, fg_color='orange', hover_color='burlywood1', command=lambda: calculation('/'))
rounded_button_division.grid(pady=10, row=3, column=3, padx=5)
rounded_button_doot = customtkinter.CTkButton(window, text='.', font=("Helvetica", 24), width=20, height=50, corner_radius=50, fg_color='orange', hover_color='burlywood1', command=lambda: click('.'))
rounded_button_doot.grid(pady=5, row=7, column=2, padx=5)
rounded_button_equal = customtkinter.CTkButton(window, text='=', font=("Helvetica", 24), width=20, height=50, corner_radius=50, fg_color='orange', hover_color='burlywood1', command=lambda: equal())
rounded_button_equal.grid(pady=5, row=7, column=3, padx=5)
rounded_button_c = customtkinter.CTkButton(window, text='C', font=("Helvetica", 24), text_color='black', width=20, height=50, corner_radius=50, fg_color='gray', hover_color='gray70', command= clear)
rounded_button_c.grid(pady=0, row=3, column=0, padx=5)
rounded_button_threes = customtkinter.CTkButton(window, text='+/-', font=("Helvetica", 24), text_color='black', width=20, height=50, corner_radius=50, fg_color='gray', hover_color='gray70', command=lambda: click_2)
rounded_button_threes.grid(pady=0, row=3, column=1, padx=5)
rounded_button_pesenteg = customtkinter.CTkButton(window, text='%', font=("Helvetica", 24), text_color='black', width=20, height=50, corner_radius=50, fg_color='gray', hover_color='gray70', command=lambda: click_2)
rounded_button_pesenteg.grid(pady=0, row=3, column=2, padx=5)

buttons()
window.mainloop()