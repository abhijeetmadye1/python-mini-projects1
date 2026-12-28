
import tkinter as tk
from tkinter import messagebox
import phonenumbers
from phonenumbers import geocoder, carrier


window = tk.Tk()
window.title("Phone Number Details Finder")
window.geometry("450x420")
window.configure(bg="#F2F4F7")
window.resizable(False, False)


def find_details():
    number = phone_entry.get().strip()

    if not number:
        messagebox.showerror(
            "Error", "Please enter a phone number"
        )
        return

    try:
        phone_number = phonenumbers.parse(number, None)

        if not phonenumbers.is_valid_number(phone_number):
            messagebox.showerror(
                "Invalid Number",
                "Please enter a valid phone number with country code"
            )
            return

        country = geocoder.description_for_number(
            phone_number, "en"
        )

        sim_provider = carrier.name_for_number(
            phone_number, "en"
        )

        number_type = phonenumbers.number_type(phone_number)

        if number_type == phonenumbers.PhoneNumberType.MOBILE:
            phone_type = "Mobile"
        elif number_type == phonenumbers.PhoneNumberType.FIXED_LINE:
            phone_type = "Fixed Line"
        else:
            phone_type = "Other / Unknown"

        country_code = phone_number.country_code
        formatted_number = phonenumbers.format_number(
            phone_number,
            phonenumbers.PhoneNumberFormat.INTERNATIONAL
        )

        country_label.config(
            text="Country/Region: " + (country or "Unknown")
        )

        code_label.config(
            text="Country Code: +" + str(country_code)
        )

        carrier_label.config(
            text="SIM Provider: " + (sim_provider or "Unavailable")
        )

        type_label.config(
            text="Number Type: " + phone_type
        )

        formatted_label.config(
            text="Formatted Number: " + formatted_number
        )

        location_label.config(
            text="Live Location: Not available from phone number"
        )

    except phonenumbers.NumberParseException:
        messagebox.showerror(
            "Error",
            "Invalid format. Enter the number with country code, e.g. +919876543210"
        )


def clear_fields():
    phone_entry.delete(0, tk.END)

    country_label.config(text="Country/Region:")
    code_label.config(text="Country Code:")
    carrier_label.config(text="SIM Provider:")
    type_label.config(text="Number Type:")
    formatted_label.config(text="Formatted Number:")
    location_label.config(text="Live Location:")


heading = tk.Label(
    window,
    text="PHONE NUMBER DETAILS",
    font=("Arial", 17, "bold"),
    bg="#F2F4F7",
    fg="#243B53"
)
heading.pack(pady=18)

instruction = tk.Label(
    window,
    text="Enter number with country code (e.g. +91)",
    font=("Arial", 10),
    bg="#F2F4F7",
    fg="#333333"
)
instruction.pack()

phone_entry = tk.Entry(
    window,
    font=("Arial", 12),
    width=28,
    justify="center"
)
phone_entry.pack(pady=12)

find_button = tk.Button(
    window,
    text="Find Details",
    command=find_details,
    font=("Arial", 11, "bold"),
    bg="#357ABD",
    fg="white",
    relief="flat",
    cursor="hand2"
)
find_button.pack(pady=5, ipadx=12, ipady=4)

country_label = tk.Label(
    window, text="Country/Region:",
    font=("Arial", 10), bg="#F2F4F7"
)
country_label.pack(pady=4)

code_label = tk.Label(
    window, text="Country Code:",
    font=("Arial", 10), bg="#F2F4F7"
)
code_label.pack(pady=4)

carrier_label = tk.Label(
    window, text="SIM Provider:",
    font=("Arial", 10), bg="#F2F4F7"
)
carrier_label.pack(pady=4)

type_label = tk.Label(
    window, text="Number Type:",
    font=("Arial", 10), bg="#F2F4F7"
)
type_label.pack(pady=4)

formatted_label = tk.Label(
    window, text="Formatted Number:",
    font=("Arial", 10), bg="#F2F4F7"
)
formatted_label.pack(pady=4)

location_label = tk.Label(
    window, text="Live Location:",
    font=("Arial", 10), bg="#F2F4F7"
)
location_label.pack(pady=4)

clear_button = tk.Button(
    window,
    text="Clear",
    command=clear_fields,
    font=("Arial", 10, "bold"),
    bg="#D9E8F5",
    fg="#243B53",
    relief="flat",
    cursor="hand2"
)
clear_button.pack(pady=12, ipadx=12, ipady=3)

window.mainloop()
