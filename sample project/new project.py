import tkinter as tk

window = tk.Tk()

window.title( 'claculator')
#window.geometry('400x200')
entry = tk.Entry(window,font=('calibra',25), width=15, justify='right')
entry.grid(row=0, column=0,columnspan=4, padx=3, pady=3)

numbers = 0
operator = None
cal = True
new_numbers = 0
def click(text_input):
    global cal, new_numbers
    #cal = False
    entry.delete(0, tk.END)
    entry.insert(tk.END, text_input)
    new_numbers = str(text_input)

def clear():
    global numbers, operator
    entry.delete(0, tk.END)
    numbers = 0
    operator = None

def calculation(operatos):
    global numbers, operator
    try:
        second_number = float(entry.get())
    except ValueError:
        entry.delete(0, tk.END)
        return

    if operator is None:
        numbers = second_number

    else:
        if operator == '+':
            numbers += second_number

        elif operator == '-':
            numbers -= second_number

        elif operator == '*':
            numbers *= second_number

        elif operator == '/':
            if second_number !=0:
                numbers /= second_number

    entry.delete(0, tk.END)
    entry.insert(tk.END, str(int(numbers) if numbers == int(numbers) else numbers))
    operator = operatos

def equal():
    calculation(None)

def buttons():

    button1 = tk.Button(window, text='1', width=7, height=3, command=lambda: [click('1')], font=('Arial',9))
    button2 = tk.Button(window, text='2', width=7, height=3, command=lambda: [click('2')])
    button3 = tk.Button(window, text='3', width=7, height=3, command=lambda: click('3'))
    button4 = tk.Button(window, text='4', width=7, height=3, command=lambda: click('4'))
    button5 = tk.Button(window, text='5', width=7, height=3, command=lambda: click('5'))
    button6 = tk.Button(window, text='6', width=7, height=3, command=lambda: click('6'))
    button7 = tk.Button(window, text='7', width=7, height=3, command=lambda: click('7'),font=('calibra', 9))
    button8 = tk.Button(window, text='8', width=7, height=3, command=lambda: click('8'))
    button9 = tk.Button(window, text='9', width=7, height=3, command=lambda: click('9'))
    button0 = tk.Button(window, text='0', width=17, height=3, command=lambda: click('0'), font=('calibra',9))

    button0.grid(row=5, column=0, padx=1, pady=1, columnspan=2)
    button1.grid(row=4, column=0, padx=1, pady=1)
    button2.grid(row=4, column=1, padx=1, pady=1)
    button3.grid(row=4, column=2, padx=1, pady=1)
    button4.grid(row=3, column=0, padx=1, pady=1)
    button5.grid(row=3, column=1, padx=1, pady=1)
    button6.grid(row=3, column=2, padx=1, pady=1)
    button7.grid(row=2, column=0, padx=1, pady=1)
    button8.grid(row=2, column=1, padx=1, pady=1)
    button9.grid(row=2, column=2, padx=1, pady=1)

def click_2():
    print('')

button_addition = tk.Button(window, text='+', width=7 ,height=3, command=lambda:[calculation('+')])
button_subtraction = tk.Button(window, text='-', width=7, height=3, command=lambda:calculation('-'))
button_multiplication = tk.Button(window, text='x', width=7, height=3, command=lambda:calculation('*'))
button_division = tk.Button(window,text='/', width=7, height=3, command=lambda:calculation('/'))
button_doot = tk.Button(window, text='.', width=7, height=3, command=click_2)
button_equal = tk.Button(window, text='=', width=7,height=3, command=equal)
button_c = tk.Button(window, text='c', width=7, height=3, command=clear)
button_threes = tk.Button(window, text='+/-', width=7, height=3, command=click_2)
button_pesenteg = tk.Button(window, text='%', width=7, height=3, command=click_2)

button_addition.grid(row=4, column=3, padx=1, pady=1)
button_subtraction.grid(row=3, column=3, padx=1, pady=1)
button_multiplication.grid(row=2, column=3, padx=1, pady=1)
button_division.grid(row=1, column=3, padx=1, pady=1)
button_doot.grid(row=5, column=2, padx=1, pady=1)
button_equal.grid(row=5, column=3, padx=1, pady=1)
button_c.grid(row=1, column=0, padx=1, pady=1)
button_threes.grid(row=1, column=1, padx=1, pady=1)
button_pesenteg.grid(row=1, column=2, padx=1, pady=1)

buttons()
#addition(button_values_return)
window.mainloop()
