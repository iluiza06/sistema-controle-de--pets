import tkinter as tk
from tkinter import ttk

COLORS = {
    "bg": "#f6fbfc",
    "fg": "#10384a",
    "primary": "#0fb4c6",
    "primary_dark": "#0c93a2",
    "white": "#ffffff",
}

FONTS = {
    "h1": ("Segoe UI", 26, "bold"),
    "h2": ("Segoe UI", 18, "bold"),
    "p": ("Segoe UI", 11),
    "btn": ("Segoe UI", 11, "bold"),
}

def apply_style(root):
    root.configure(bg=COLORS["bg"])
    style = ttk.Style()
    try:
        style.theme_use("clam")
    except tk.TclError:
        pass
    style.configure("TFrame", background=COLORS["bg"])
    style.configure("Primary.TButton", background=COLORS["primary"], foreground="white", font=FONTS["btn"], padding=(14,9))
    style.map("Primary.TButton", background=[("active", COLORS["primary_dark"])])
    return style
