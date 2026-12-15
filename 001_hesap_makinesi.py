import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("001 - Hesap Makinesi")
root.geometry("320x220")
ent = tk.Entry(root, width=20, font=("Arial", 16), justify="right")
ent.pack(pady=15)

def hesapla():
    try:
        res = eval(ent.get())
        ent.delete(0, tk.END)
        ent.insert(0, str(res))
    except Exception:
        messagebox.showerror("Hata", "Geçersiz işlem!")

tk.Button(root, text="Hesapla (=)", command=hesapla, bg="#4CAF50", fg="white", width=15).pack(pady=10)
root.mainloop()