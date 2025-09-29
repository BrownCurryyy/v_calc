import tkinter as tk

def show_gst_calc():
    window = tk.Toplevel()
    window.title("GST Calculator")
    window.geometry("475x400")
    window.resizable(False, False)

    title_label = tk.Label(window, text="GST Calculator", font=("Arial", 14, "bold"))
    title_label.pack(pady=15)

    gst_percent_label = tk.Label(window, text="Select GST Percentage")
    gst_percent_label.pack()

    selected_option = tk.StringVar()
    selected_option.set("18")  
    options = ["0", "0.1", "0.25", "1", "1.5", "3", "5", "6", "7.5", "12", "18", "28"]
    dropdown = tk.OptionMenu(window, selected_option, *options)
    dropdown.pack(pady=10)

    gst_label = tk.Label(window, text="Enter Amount:")
    gst_label.pack(pady=10)
    gst_amount_entry = tk.Entry(window)
    gst_amount_entry.pack()

    result_label = tk.Label(window, text="", font=("Arial", 12))
    result_label.pack(pady=10)

    def calculate_gst():
        try:
            amount = float(gst_amount_entry.get())
            gst_percent = float(selected_option.get())

            gst_value = amount * (gst_percent / 100)
            total = amount + gst_value

            cgst = gst_value / 2
            sgst = gst_value / 2


            result_text = f"Principal: ₹{amount:.2f}\n\nGST: ₹{gst_value:.2f}\nCGST: ₹{cgst:.2f} | SGST: ₹{sgst:.2f}\n\nTotal: ₹{total:.2f}"
            result_label.config(text=result_text)
        except ValueError:
            result_label.config(text="Please enter valid numbers.")
    
    
    res_btn = tk.Button(window, text="Calculate GST", command=calculate_gst)
    res_btn.pack(pady=10)

    window.mainloop()