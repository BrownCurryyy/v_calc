import tkinter as tk

def show_invoice_window():
    window = tk.Toplevel()
    window.title("Invoice Builder")
    window.geometry("500x500")

    # Title
    title_label = tk.Label(window, text="V_CALC Invoice Builder", font=("Arial", 16, "bold"))
    title_label.pack(pady=10)

    # Client Name
    client_label = tk.Label(window, text="Client Name:")
    client_label.pack()
    client_entry = tk.Entry(window, width=40)
    client_entry.pack(pady=5)

    # Item Name
    item_label = tk.Label(window, text="Item Name:")
    item_label.pack()
    item_entry = tk.Entry(window, width=40)
    item_entry.pack(pady=5)

    # Quantity
    qty_label = tk.Label(window, text="Quantity:")
    qty_label.pack()
    qty_entry = tk.Entry(window, width=20)
    qty_entry.pack(pady=5)

    # Price per Item
    price_label = tk.Label(window, text="Price per Item:")
    price_label.pack()
    price_entry = tk.Entry(window, width=20)
    price_entry.pack(pady=5)

    # Result Label (empty for now)
    result_label = tk.Label(window, text="")
    result_label.pack(pady=10)

    # Button to Calculate Total
    def calculate_total():
        try:
            qty = int(qty_entry.get())
            price = float(price_entry.get())
            total = qty * price
            result_label.config(text=f"Total: ₹{total:.2f}")
        except:
            result_label.config(text="Enter valid numbers.")

    calc_button = tk.Button(window, text="Calculate Total", command=calculate_total)
    calc_button.pack(pady=15)

    window.mainloop()
