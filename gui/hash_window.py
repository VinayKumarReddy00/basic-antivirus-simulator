import tkinter as tk
from tkinter import messagebox

from scanner.signature_db import add_signature


def open_hash_window(parent):

    window = tk.Toplevel(parent)

    window.title("Add Malware Hash")

    window.geometry("500x200")

    tk.Label(
        window,
        text="Enter Malware SHA256 Hash",
        font=("Arial", 12)
    ).pack(pady=10)

    hash_entry = tk.Entry(
        window,
        width=70
    )

    hash_entry.pack(pady=10)

    def save_hash():

        malware_hash = hash_entry.get().strip()

        if malware_hash == "":
            return

        add_signature(
            malware_hash
        )

        messagebox.showinfo(
            "Success",
            "Hash Added Successfully"
        )

        window.destroy()

    tk.Button(
        window,
        text="Add",
        command=save_hash
    ).pack(pady=15)