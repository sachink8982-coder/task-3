"""
-----------------------------------------------
 PROFESSIONAL RANDOM PASSWORD GENERATOR (GUI)
 With: Tkinter UI + Character Control + Clipboard
-----------------------------------------------
"""

import tkinter as tk
from tkinter import messagebox
import string
import random

# ------------------------------------------
# PASSWORD GENERATION FUNCTION
# ------------------------------------------
def generate_password():
    length = password_length.get()

    chars = ""
    if var_letters.get():
        chars += string.ascii_letters
    if var_numbers.get():
        chars += string.digits
    if var_symbols.get():
        chars += string.punctuation

    if not chars:
        messagebox.showerror("Error", "Select at least one character type!")
        return

    if length <= 0:
        messagebox.showerror("Error", "Password length must be greater than 0!")
        return

    password = "".join(random.choice(chars) for _ in range(length))
    output_entry.delete(0, tk.END)
    output_entry.insert(0, password)


# ------------------------------------------
# COPY PASSWORD TO CLIPBOARD
# ------------------------------------------
def copy_to_clipboard():
    password = output_entry.get()
    if password:
        root.clipboard_clear()
        root.clipboard_append(password)
        messagebox.showinfo("Copied", "Password copied to clipboard!")
    else:
        messagebox.showerror("Error", "No password to copy!")


# ------------------------------------------
# GUI DESIGN
# ------------------------------------------
root = tk.Tk()
root.title("Advanced Password Generator")
root.geometry("420x360")
root.resizable(False, False)

title = tk.Label(root, text="🔐 Random Password Generator", font=("Arial", 16, "bold"), fg="#0A79DF")
title.pack(pady=10)

# Password Length
tk.Label(root, text="Select Password Length:", font=("Arial", 11)).pack()
password_length = tk.IntVar(value=12)
length_slider = tk.Scale(root, from_=4, to=50, orient="horizontal", variable=password_length)
length_slider.pack(pady=5)

# Character Type Selection
var_letters = tk.BooleanVar(value=True)
var_numbers = tk.BooleanVar(value=True)
var_symbols = tk.BooleanVar(value=True)

tk.Checkbutton(root, text="Include Letters (A-Z, a-z)", variable=var_letters, font=("Arial", 10)).pack(anchor="w", padx=30)
tk.Checkbutton(root, text="Include Numbers (0-9)", variable=var_numbers, font=("Arial", 10)).pack(anchor="w", padx=30)
tk.Checkbutton(root, text="Include Symbols (!,@,#,$...)", variable=var_symbols, font=("Arial", 10)).pack(anchor="w", padx=30)

# Generate Button
generate_btn = tk.Button(root, text="Generate Password", bg="#22A6B3", fg="white",
                         font=("Arial", 12, "bold"), width=20, command=generate_password)
generate_btn.pack(pady=15)

# Output Field
output_entry = tk.Entry(root, font=("Arial", 12), width=30, justify="center")
output_entry.pack(pady=5)

# Copy Button
copy_btn = tk.Button(root, text="Copy to Clipboard", bg="#6AB04A", fg="white",
                     font=("Arial", 11, "bold"), command=copy_to_clipboard)
copy_btn.pack(pady=10)

root.mainloop()
