import tkinter as tk
window  = tk.Tk()
window.title("Calculator")
window.geometry("400x160")

for i in range(8):
    window.grid_columnconfigure(i, weight=1)

display = tk.Entry(window, font=("Arial", 16), justify="right")
display.grid(row=0, column =0, columnspan=8, sticky="snew")

def press_7():
    display.insert(tk.END, "7")

btn_7 = tk.Button(window, text="7", font=("Arial", 16), command=press_7)
btn_7.grid(row=1, column=0, columnspan=2, sticky="snew")

def press_8():
    display.insert(tk.END, "8")

btn_8 = tk.Button(window, text="8", font=("Arial", 16), command=press_8)
btn_8.grid(row=1, column=2, columnspan=2, sticky="snew")

def press_9():
    display.insert(tk.END, "9")

btn_9 = tk.Button(window, text="9", font=("Arial", 16), command=press_9)
btn_9.grid(row=1, column=4, columnspan=2, sticky="snew")

def press_div():
    display.insert(tk.END, "/")

btn_div = tk.Button(window, text="/", font=("Arial", 16), command=press_div)
btn_div.grid(row=1, column=6, columnspan=2, sticky="snew")

def press_4():
    display.insert(tk.END, "4")

btn_4 = tk.Button(window, text="4", font=("Arial", 16), command=press_4)
btn_4.grid(row=2, column=0, columnspan=2, sticky="snew")

def press_5():
    display.insert(tk.END, "5")

btn_5 = tk.Button(window, text="5", font=("Arial", 16), command=press_5)
btn_5.grid(row=2, column=2, columnspan=2, sticky="snew")

def press_6():
    display.insert(tk.END, "6")

btn_6 = tk.Button(window, text="6", font=("Arial", 16), command=press_6)
btn_6.grid(row=2, column=4, columnspan=2, sticky="snew")

def press_mul():
    display.insert(tk.END, "*")

btn_mul = tk.Button(window, text="*", font=("Arial", 16), command=press_mul)
btn_mul.grid(row=2, column=6, columnspan=2, sticky="snew")

def press_1():
    display.insert(tk.END, "1")

btn_1 = tk.Button(window, text="1", font=("Arial", 16), command=press_1)
btn_1.grid(row=3, column=0, columnspan=2, sticky="snew")

def press_2():
    display.insert(tk.END, "2")

btn_2 = tk.Button(window, text="2", font=("Arial", 16), command=press_2)
btn_2.grid(row=3, column=2, columnspan=2, sticky="snew")

def press_3():
    display.insert(tk.END, "3")

btn_3 = tk.Button(window, text="3", font=("Arial", 16), command=press_3)
btn_3.grid(row=3, column=4, columnspan=2, sticky="snew")

def press_sub():
    display.insert(tk.END, "-")

btn_sub = tk.Button(window, text="-", font=("Arial", 16), command=press_sub)
btn_sub.grid(row=3, column=6, columnspan=2, sticky="snew")

def press_0():
    display.insert(tk.END, "0")

btn_0 = tk.Button(window, text="0", font=("Arial", 16), command=press_0)
btn_0.grid(row=4, column=0, columnspan=2, sticky="snew")

def press_dec():
    display.insert(tk.END, ".")

btn_dec = tk.Button(window, text=".", font=("Arial", 16), command=press_dec)
btn_dec.grid(row=4, column=2, columnspan=2, sticky="snew")

def press_eq():
    try:
        result = eval(display.get())
        display.delete(0, tk.END)
        display.insert(0, result)
    except ZeroDivisionError:
        display.delete(0, tk.END)
        display.insert(0, "Can't divide by 0")
    except SyntaxError:
        display.delete(0, tk.END)
        display.insert(0, "Syntax Error")
    except:
        display.delete(0, tk.END)
        display.insert(0, "Error")

btn_eq = tk.Button(window, text="=", font=("Arial", 16), command=press_eq)
btn_eq.grid(row=4, column=4, columnspan=1, sticky="snew")

def press_clear():
    display.delete(0, tk.END)

btn_clear = tk.Button(window, text="C", font=("Arial", 16), command=press_clear)
btn_clear.grid(row=4, column=5, columnspan=1, sticky="snew")

def press_plus():
    display.insert(tk.END, "+")

btn_plus = tk.Button(window, text="+", font=("Arial", 16), command=press_plus)
btn_plus.grid(row=4, column=6, columnspan=2, sticky="snew")

def key_pressed(event):
    char = event.char
    if char == "7":
        press_7()
    elif char == "8":
        press_8()
    elif char == "9":
        press_9()
    elif char == "/":
        press_div()
    elif char == "4":
        press_4()
    elif char == "5":
        press_5()
    elif char == "6":
        press_6()
    elif char == "*":
        press_mul()
    elif char == "1":
        press_1()
    elif char == "2":
        press_2()
    elif char == "3":
        press_3()
    elif char == "-":
        press_sub()
    elif char == "0":
        press_0()
    elif char == ".":
        press_dec()
    elif char == "+":
        press_plus()
    elif char == "=":
        press_eq()

window.bind("<keys>", key_pressed)

window.mainloop()