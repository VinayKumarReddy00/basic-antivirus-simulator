import os
import tkinter as tk
from datetime import datetime
from tkinter import filedialog
from tkinter import messagebox

from scanner.file_scanner import scan_file
from scanner.quarantine import quarantine_file
from scanner.pdf_report import generate_pdf_report

from gui.hash_window import open_hash_window

from gui.history_window import (
    open_history_window,
    save_history
)

selected_path = ""
safe_count = 0
malware_count = 0

def choose_file():

    global selected_path

    selected_path = filedialog.askopenfilename()

    path_label.config(
        text=selected_path
    )


def choose_folder():

    global selected_path

    selected_path = filedialog.askdirectory()

    path_label.config(
        text=selected_path
    )


def scan_target():

    if selected_path == "":

        messagebox.showwarning(
            "Warning",
            "Select a File or Folder First"
        )

        return

    if os.path.isfile(
        selected_path
    ):

        scan_single_file(
            selected_path
        )

    else:

        scan_folder(
            selected_path
        )


def scan_single_file(filepath):

    global safe_count
    global malware_count
    global safe_label
    global malware_label

    infected, file_hash = scan_file(
        filepath
    )

    filename = os.path.basename(
        filepath
    )

    if infected:

        malware_count += 1

        malware_label.config(
            text=f"Malware Files: {malware_count}"
        )

        new_location = quarantine_file(
            filepath
        )

        result = (
            f"{filename} -> MALICIOUS\n"
            f"Hash:\n{file_hash}\n"
            f"Moved To:\n{new_location}\n"
        )

    else:

        safe_count += 1

        safe_label.config(
            text=f"Safe Files: {safe_count}"
        )

        result = (
            f"{filename} -> SAFE\n"
            f"Hash:\n{file_hash}\n"
        )

    pdf_path = generate_pdf_report(
        result
    )

    save_history(
        {
            "time":
            datetime.now().strftime(
                "%d-%m-%Y %H:%M:%S"
            ),

            "report":
            result,

            "pdf":
            pdf_path
        }
    )

    choice = messagebox.askyesno(
        "Scan Complete",
        "Open PDF Report?"
    )

    if choice:

        os.startfile(
            pdf_path
        )

def scan_folder(folder):

    result_text = ""

    safe_count = 0
    malicious_count = 0

    for root, dirs, files in os.walk(folder):

        for filename in files:

            filepath = os.path.join(
                root,
                filename
            )

            try:

                infected, file_hash = (
                    scan_file(filepath)
                )

                if infected:

                    malicious_count += 1

                    new_location = (
                        quarantine_file(
                            filepath
                        )
                    )

                    result_text += (
                        f"{filename}"
                        f" -> MALICIOUS\n"
                        f"Moved To:"
                        f"\n{new_location}\n\n"
                    )

                else:

                    safe_count += 1

                    result_text += (
                        f"{filename}"
                        f" -> SAFE\n\n"
                    )

            except Exception as e:

                result_text += (
                    f"ERROR: {e}\n"
                )

    summary = (
        f"\n\n"
        f"SAFE FILES: {safe_count}\n"
        f"MALICIOUS FILES: {malicious_count}\n"
    )

    result_text += summary

    pdf_path = generate_pdf_report(
        result_text
    )

    save_history(
        {
            "time":
            datetime.now().strftime(
                "%d-%m-%Y %H:%M:%S"
            ),

            "report":
            result_text,

            "pdf":
            pdf_path
        }
    )

    choice = messagebox.askyesno(
        "Scan Complete",
        "Open PDF Report?"
    )

    if choice:

        os.startfile(
            pdf_path
        )
def show_about():

    messagebox.showinfo(
        "About",
        "Basic Antivirus Simulator\n"
        "Version 4.0\n"
        "Developed Using Python\n"
        "Devoloper: Vinay"
    )

def run_gui():

    global path_label
    global safe_label
    global malware_label

    window = tk.Tk()

    window.iconbitmap(
    "assets/app_icon.ico"
    )

    window.title(
        "Basic Antivirus Simulator"
    )

    window.geometry(
        "1000x650"
    )

    window.configure(
        bg="#1E1E1E"
    )

    stats_frame = tk.Frame(
        window,
        bg="#1E1E1E"
    )

    stats_frame.pack(
        pady=10
    )

    safe_label = tk.Label(
        stats_frame,
        text="Safe Files: 0",
        fg="lightgreen",
        bg="#1E1E1E",
        font=("Segoe UI", 12, "bold")
    )

    safe_label.grid(
        row=0,
        column=0,
        padx=40
    )

    malware_label = tk.Label(
        stats_frame,
        text="Malware Files: 0",
        fg="red",
        bg="#1E1E1E",
        font=("Segoe UI", 12, "bold")
    )

    malware_label.grid(
        row=0,
        column=1,
        padx=40
    )


    button_style = {

    "font":
    ("Segoe UI", 11, "bold"),

    "bg":
    "#0078D7",

    "fg":
    "white",

    "activebackground":
    "#005A9E",

    "activeforeground":
    "white",

    "relief":
    "flat",

    "bd":
    0,

    "width":
    20,

    "height":
    2
}

    header = tk.Frame(
    window,
    bg="#121212",
    height=80
   )

    header.pack(
    fill="x"
)

    title = tk.Label(
    header,
    text="🛡 Basic Antivirus Simulator",
    font=("Segoe UI",24,"bold"),
    fg="white",
    bg="#121212"
)

    title.pack(
    pady=20
    )
    button_frame = tk.Frame(
        window,
        bg="#1E1E1E"
    )

    button_frame.pack(
        pady=20
    )

    tk.Button(
        button_frame,
        text="Select File",
        command=choose_file,
        **button_style
    ).grid(
        row=0,
        column=0,
        padx=20
    )

    path_label = tk.Label(
        window,
        text="No Selection",
        wraplength=850,
        bg="#1E1E1E",
        fg="white",
        font=("Segoe UI", 10)
    )

    path_label.pack(
        pady=15
    )

    tk.Button(
        window,
        text="SCAN",
        command=scan_target,
        **button_style
    ).pack(
        pady=25
    )

    tk.Button(
        window,
        text="Add Malware Hash",
        command=lambda:
        open_hash_window(window),
        **button_style
    ).pack(
        pady=10
    )

    tk.Button(
        window,
        text="Recent Scans",
        command=lambda:
        open_history_window(window),
        **button_style
    ).pack(
        pady=10
    )

    tk.Button(
    window,
    text="About",
    command=show_about,
    **button_style
    ).pack(
    pady=10
)

    footer = tk.Label(
        window,
        text="Developed by Vinay....",
        bg="#1E1E1E",
        fg="gray"
    )

    footer.pack(
        side="bottom",
        pady=10
    )

    window.mainloop()
    