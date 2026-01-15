import tkinter as tk
import math

# Functions
def press(key):
    entry.insert(tk.END, key)

def clear():
    entry.delete(0, tk.END)

def calculate():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, result)
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

def square():
    try:
        value = float(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, value ** 2)
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

def sqrt():
    try:
        value = float(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, math.sqrt(value))
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

# Window
window = tk.Tk()
window.title("Calculator")
window.geometry("320x420")

# Entry
entry = tk.Entry(window, font=("Arial", 18), justify="right")
entry.pack(fill=tk.BOTH, padx=10, pady=10)

# Buttons frame
frame = tk.Frame(window)
frame.pack()

buttons = [
    ("7", lambda: press("7")), ("8", lambda: press("8")), ("9", lambda: press("9")), ("+", lambda: press("+")),
    ("4", lambda: press("4")), ("5", lambda: press("5")), ("6", lambda: press("6")), ("-", lambda: press("-")),
    ("1", lambda: press("1")), ("2", lambda: press("2")), ("3", lambda: press("3")), ("*", lambda: press("*")),
    ("0", lambda: press("0")), (".", lambda: press(".")), ("%", lambda: press("%")), ("=", calculate),
    ("x²", square), ("√x", sqrt)
]

row = col = 0
for (text, action) in buttons:
    tk.Button(frame, text=text, width=6, height=2, command=action)\
        .grid(row=row, column=col, padx=3, pady=3)
    col += 1
    if col == 4:
        col = 0
        row += 1

# Clear button
tk.Button(window, text="Clear", width=25, height=2, command=clear).pack(pady=10)

window.mainloop()
