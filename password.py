import random
import string
import tkinter as tk
from tkinter import messagebox


def generate_password(length):
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for _ in range(length))
    return password


def on_generate():
    try:
        length = int(entry_length.get())
        if length < 4:
            messagebox.showwarning("Warning", "Password length should be at least 4!")
            return
        password = generate_password(length)
        entry_result.delete(0, tk.END)
        entry_result.insert(0, password)
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number!")


def copy_password():
    root.clipboard_clear()
    root.clipboard_append(entry_result.get())
    messagebox.showinfo("Copied", "Password copied to clipboard!")


root = tk.Tk()
root.title("Password Generator")
root.geometry("400x250")
root.resizable(False, False)
root.configure(bg="#222222")

title_label = tk.Label(root, text="🔐 Password Generator", font=("Arial", 16, "bold"), fg="white", bg="#222222")
title_label.pack(pady=10)


tk.Label(root, text="Enter Password Length:", font=("Arial", 12), fg="white", bg="#222222").pack(pady=5)
entry_length = tk.Entry(root, font=("Arial", 12), width=10, justify="center")
entry_length.pack()


tk.Button(root, text="Generate", font=("Arial", 12, "bold"), bg="#4CAF50", fg="white", command=on_generate).pack(pady=10)


entry_result = tk.Entry(root, font=("Arial", 12), width=30, justify="center")
entry_result.pack(pady=5)


tk.Button(root, text="Copy", font=("Arial", 12, "bold"), bg="#2196F3", fg="white", command=copy_password).pack(pady=5)

root.mainloop()
