import json
import tkinter as tk
import os


HISTORY_FILE = "reports/history.json"


def load_history():

    if not os.path.exists(
        HISTORY_FILE
    ):
        return []

    with open(
        HISTORY_FILE,
        "r"
    ) as file:

        return json.load(file)


def save_history(entry):

    history = load_history()

    history.append(entry)

    with open(
        HISTORY_FILE,
        "w"
    ) as file:

        json.dump(
            history,
            file,
            indent=4
        )


def open_history_window(parent):

    window = tk.Toplevel(parent)

    window.title(
        "Scan History"
    )

    window.geometry(
        "900x500"
    )

    text = tk.Text(
        window
    )

    text.pack(
        fill="both",
        expand=True
    )

    # Color tags
    text.tag_config(
        "safe",
        foreground="green"
    )

    text.tag_config(
        "malware",
        foreground="red"
    )

    history = load_history()

    for item in reversed(history):

        text.insert(
            tk.END,
            "=" * 60 + "\n"
        )

        text.insert(
            tk.END,
            item["time"] + "\n"
        )

        report = item["report"]

        if "SAFE" in report:

            text.insert(
                tk.END,
                report,
                "safe"
            )

        elif "MALICIOUS" in report:

            text.insert(
                tk.END,
                report,
                "malware"
            )

        else:

            text.insert(
                tk.END,
                report
            )

        text.insert(
            tk.END,
            "\nPDF:\n"
        )

        text.insert(
            tk.END,
            item["pdf"] + "\n\n"
        )