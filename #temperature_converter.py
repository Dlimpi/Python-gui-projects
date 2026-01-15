import tkinter as tk
from tkinter import messagebox

def convert_temp():
    try:
        temp = float(temp_entry.get())
        choice = option.get()

        if choice == "C to F":
            result = (temp * 9/5) + 32
            result_label.config(text=f"Result: {result:.2f} °F")
        elif choice == "F to C":
            result = (temp - 32) * 5/9
            result_label.config(text=f"Result: {result:.2f} °C")
        else:
            messagebox.showerror("Error", "Select conversion type")

    except ValueError:
        messagebox.showerror("Error", "Enter a valid number")

# Window
window = tk.Tk()
window.title("Temperature Converter")
window.geometry("300x250")

# Widgets
tk.Label(window, text="Enter Temperature").pack()
temp_entry = tk.Entry(window)
temp_entry.pack()

option = tk.StringVar()
option.set("C to F")

tk.Radiobutton(window, text="Celsius to Fahrenheit", variable=option, value="C to F").pack()
tk.Radiobutton(window, text="Fahrenheit to Celsius", variable=option, value="F to C").pack()

tk.Button(window, text="Convert", command=convert_temp).pack(pady=10)

result_label = tk.Label(window, text="", font=("Arial", 12))
result_label.pack()

window.mainloop()
