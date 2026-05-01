import tkinter as tk
from tkinter import ttk

def check_password_strength(event=None):
    password = password_entry.get()
    length = len(password)

    if length == 0:
        strength_label.config(text="Enter your password", background="SystemButtonFace")
    elif length <= 5:
        strength_label.config(text="Strength: Weak", background="red")
    elif 6 <= length <= 8:
        strength_label.config(text="Strength: Medium", background="yellow")
    elif length > 8 and length <= 12:
        strength_label.config(text="Strength: Strong", background="#90EE90")
    else:
        strength_label.config(text="Strength: Very Strong", background="#006400", foreground="white")

root = tk.Tk()
root.title("Password Strength Checker")
root.geometry("400x400")
root.resizable(False, False)

main_frame = ttk.Frame(root, padding="20")
main_frame.pack(expand=True, fill="both")

instruction_label = ttk.Label(main_frame, text="Enter your password:", font=("Arial", 12))
instruction_label.pack(pady=(0, 10))

password_entry = ttk.Entry(main_frame, show="*", width=30, font=("Arial", 12))
password_entry.pack(pady=(0, 10))
password_entry.bind("<KeyRelease>", check_password_strength)

strength_label = tk.Label(main_frame, text="Enter your password", font=("Arial", 14, "bold"), 
                          relief="solid", borderwidth=1, padx=10, pady=5)
strength_label.pack(pady=(20, 0))

check_password_strength()

root.mainloop()