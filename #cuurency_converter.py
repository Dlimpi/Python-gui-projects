import tkinter as tk
from tkinter import messagebox

# Function to convert currencies
def convert():
    try:
        naira = float(naira_entry.get())
        usd_rate = float(usd_entry.get())
        euro_rate = float(euro_entry.get())
        pound_rate = float(pound_entry.get())
        cedis_rate = float(cedis_entry.get())
        cad_rate = float(cad_entry.get())

        usd = naira / usd_rate
        euro = naira / euro_rate
        pound = naira / pound_rate
        cedis = naira / cedis_rate
        cad = naira / cad_rate

        result_label.config(
            text=(
                f"USD: ${usd:.2f}\n"
                f"Euro: €{euro:.2f}\n"
                f"Pound: £{pound:.2f}\n"
                f"Cedis: ₵{cedis:.2f}\n"
                f"CAD: C${cad:.2f}"
            )
        )

    except ValueError:
        messagebox.showerror("Error", "Please enter valid numbers")

# Create window
window = tk.Tk()
window.title("Naira Currency Converter")
window.geometry("400x450")

# Labels & Entry fields
tk.Label(window, text="Amount in Naira (₦)").pack()
naira_entry = tk.Entry(window)
naira_entry.pack()

tk.Label(window, text="USD Rate (₦ per $1)").pack()
usd_entry = tk.Entry(window)
usd_entry.pack()

tk.Label(window, text="Euro Rate (₦ per €1)").pack()
euro_entry = tk.Entry(window)
euro_entry.pack()

tk.Label(window, text="Pound Rate (₦ per £1)").pack()
pound_entry = tk.Entry(window)
pound_entry.pack()

tk.Label(window, text="Cedis Rate (₦ per ₵1)").pack()
cedis_entry = tk.Entry(window)
cedis_entry.pack()

tk.Label(window, text="CAD Rate (₦ per C$1)").pack()
cad_entry = tk.Entry(window)
cad_entry.pack()

# Convert button
tk.Button(window, text="Convert", command=convert).pack(pady=10)

# Result display
result_label = tk.Label(window, text="", font=("Arial", 12))
result_label.pack()

# Run app
window.mainloop()
