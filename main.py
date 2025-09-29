import tkinter as tk
from gui.invoice_gui import show_invoice_window
from gui.gst_gui import show_gst_calc
from gui.si_gui import show_si_calc


def main():
    root = tk.Tk()
    root.title("V_CALC – Home")
    root.geometry("500x400")

    welcome_label = tk.Label(root, text="Welcome to V_CALC!", font=("Arial", 16, "bold"))
    welcome_label.pack(pady=30)

    open_invoice_btn = tk.Button(root, text="Open Invoice Builder", command=show_invoice_window)
    open_invoice_btn.pack(pady=20)

    gst_btn = tk.Button(root, text="GST Calculator", command=show_gst_calc)
    gst_btn.pack(pady=10)


    root.mainloop()

if __name__ == "__main__":
    main()
