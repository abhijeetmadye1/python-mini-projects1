import tkinter as tk

window = tk.Tk()

window.title("Leap Year Detection System")
window.geometry("400x300")


def check_leap_year():

    year = int(year_entry.get())

    if year % 400 == 0:
        result = "Leap Year"

    elif year % 100 == 0:
        result = "Not a Leap Year"

    elif year % 4 == 0:
        result = "Leap Year"

    else:
        result = "Not a Leap Year"

    result_label.config(text=result)


heading = tk.Label(
    window,
    text="LEAP YEAR DETECTOR",
    font=("Arial", 18, "bold")
)

heading.pack(pady=20)


year_entry = tk.Entry(
    window,
    width=25,
    font=("Arial", 12)
)

year_entry.pack(pady=10)


check_button = tk.Button(
    window,
    text="CHECK",
    command=check_leap_year
)

check_button.pack(pady=10)


result_label = tk.Label(
    window,
    text="",
    font=("Arial", 14)
)

result_label.pack(pady=20)


window.mainloop()
