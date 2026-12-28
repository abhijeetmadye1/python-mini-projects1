import tkinter as tk
from tkinter import messagebox
import pyttsx3

window = tk.Tk()
window.title("Text To Speech")
window.geometry("500x400")

engine = pyttsx3.init()


def speak():
    text = text_box.get("1.0", tk.END).strip()

    if text:
        engine.say(text)
        engine.runAndWait()
    else:
        messagebox.showwarning(
            "Warning", "Please enter some text"
        )


def clear_text():
    text_box.delete("1.0", tk.END)


heading = tk.Label(
    window,
    text="TEXT TO SPEECH",
    font=("Arial", 20, "bold")
)
heading.pack(pady=20)

instruction = tk.Label(
    window,
    text="Enter the text you want the computer to speak:"
)
instruction.pack(pady=5)

text_box = tk.Text(
    window,
    height=10,
    width=50,
    font=("Arial", 11)
)
text_box.pack(pady=10)

speak_button = tk.Button(
    window,
    text="SPEAK",
    command=speak
)
speak_button.pack(pady=5)

clear_button = tk.Button(
    window,
    text="CLEAR",
    command=clear_text
)
clear_button.pack(pady=5)

window.mainloop()
