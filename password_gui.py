from tkinter import *
from tkinter import messagebox
import random
import string

# -------- PASSWORD GENERATOR FUNCTION -------- #

def generate_password():

    try:
        length = int(length_entry.get())

        if length < 6:
            messagebox.showerror("Error", "Password length must be at least 6")
            return

        characters = ""

        if var_letters.get():
            characters += string.ascii_letters
        if var_numbers.get():
            characters += string.digits
        if var_symbols.get():
            characters += string.punctuation

        if characters == "":
            messagebox.showerror("Error", "Select at least one character type")
            return

        exclude = exclude_entry.get()
        for ch in exclude:
            characters = characters.replace(ch, "")

        if characters == "":
            messagebox.showerror("Error", "No characters left after exclusion")
            return

        password = ''.join(random.choice(characters) for _ in range(length))

        # --- Security Rule: Must contain at least one of each selected type ---
        if var_letters.get() and not any(c in string.ascii_letters for c in password):
            password = password[:-1] + random.choice(string.ascii_letters)

        if var_numbers.get() and not any(c in string.digits for c in password):
            password = password[:-1] + random.choice(string.digits)

        if var_symbols.get() and not any(c in string.punctuation for c in password):
            password = password[:-1] + random.choice(string.punctuation)

        result_var.set(password)

    except:
        messagebox.showerror("Error", "Enter valid numeric length")


def copy_to_clipboard():
    password = result_var.get()

    if password == "":
        messagebox.showerror("Error", "Generate password first")
        return

    root.clipboard_clear()
    root.clipboard_append(password)
    messagebox.showinfo("Copied", "Password copied to clipboard")


# -------- GUI -------- #

root = Tk()
root.title("Advanced Password Generator")
root.geometry("400x420")

Label(root, text="Advanced Password Generator", font=("Arial", 14)).pack(pady=5)

Label(root, text="Password Length").pack()
length_entry = Entry(root)
length_entry.pack()

# Character Type Options
var_letters = IntVar()
var_numbers = IntVar()
var_symbols = IntVar()

Checkbutton(root, text="Include Letters", variable=var_letters).pack()
Checkbutton(root, text="Include Numbers", variable=var_numbers).pack()
Checkbutton(root, text="Include Symbols", variable=var_symbols).pack()

Label(root, text="Exclude Characters (optional)").pack()
exclude_entry = Entry(root)
exclude_entry.pack()

Button(root, text="Generate Password", command=generate_password).pack(pady=10)

result_var = StringVar()
Entry(root, textvariable=result_var, width=35).pack()

Button(root, text="Copy to Clipboard", command=copy_to_clipboard).pack(pady=10)

root.mainloop()
