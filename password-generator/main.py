
import tkinter as tk
from tkinter import messagebox
import secrets
import string

window = tk.Tk()
window.title("Password Generator")
window.geometry("450x350")
window.configure(bg="#F2F4F7")


def generate_password():
    try:
        length = int(length_entry.get())

        if length < 4 or length > 64:
            messagebox.showerror(
                "Error",
                "Enter a length between 4 and 64"
            )
            return

        characters = (
            string.ascii_letters
            + string.digits
            + "!@#$%^&*"
        )

        password = "".join(
            secrets.choice(characters)
            for i in range(length)
        )

        result_entry.config(state="normal")
        result_entry.delete(0, tk.END)
        result_entry.insert(0, password)
        result_entry.config(state="readonly")

    except ValueError:
        messagebox.showerror(
            "Error", "Please enter a valid number"
        )


def copy_password():
    password = result_entry.get()

    if password:
        window.clipboard_clear()
        window.clipboard_append(password)
        messagebox.showinfo(
            "Success", "Password copied successfully"
        )
    else:
        messagebox.showwarning(
            "Warning", "Generate a password first"
        )


heading = tk.Label(
    window,
    text="PASSWORD GENERATOR",
    font=("Arial", 18, "bold"),
    bg="#F2F4F7",
    fg="#243B53"
)
heading.pack(pady=20)

length_label = tk.Label(
    window,
    text="Enter Password Length (4-64):",
    font=("Arial", 11, "bold"),
    bg="#F2F4F7",
    fg="#333333"
)
length_label.pack()

length_entry = tk.Entry(
    window,
    font=("Arial", 12),
    justify="center",
    width=15
)
length_entry.pack(pady=10)
length_entry.insert(0, "12")

generate_button = tk.Button(
    window,
    text="Generate Password",
    command=generate_password,
    font=("Arial", 11, "bold"),
    bg="#357ABD",
    fg="white",
    activebackground="#285F94",
    activeforeground="white",
    relief="flat",
    cursor="hand2"
)
generate_button.pack(pady=12, ipadx=10, ipady=5)

result_entry = tk.Entry(
    window,
    font=("Arial", 12, "bold"),
    justify="center",
    width=30,
    state="readonly"
)
result_entry.pack(pady=10, ipady=4)

copy_button = tk.Button(
    window,
    text="Copy Password",
    command=copy_password,
    font=("Arial", 10, "bold"),
    bg="#D9E8F5",
    fg="#243B53",
    activebackground="#C1D9ED",
    relief="flat",
    cursor="hand2"
)
copy_button.pack(pady=8, ipadx=8, ipady=4)

window.mainloop()


