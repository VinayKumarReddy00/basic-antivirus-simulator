import tkinter as tk
from tkinter import ttk


class ScanProgress:

    def __init__(self, parent):

        self.window = tk.Toplevel(parent)

        self.window.title("Scanning")

        self.window.geometry("400x120")

        self.label = tk.Label(
            self.window,
            text="Scanning..."
        )

        self.label.pack(pady=10)

        self.progress = ttk.Progressbar(
            self.window,
            orient="horizontal",
            length=300,
            mode="determinate"
        )

        self.progress.pack(pady=10)

    def update_progress(
        self,
        value,
        maximum
    ):

        self.progress["maximum"] = maximum
        self.progress["value"] = value

        self.window.update()

    def close(self):

        self.window.destroy()