import tkinter as tk
from tkinter import messagebox
from datetime import datetime
import calendar

def show_calendar():
    date_input = entry.get()
    try:
        # Parse the date
        date_obj = datetime.strptime(date_input, "%Y-%m-%d")
        year = date_obj.year
        month = date_obj.month

        # Get calendar
        cal = calendar.month(year, month)

        # Show in a new window
        result_window = tk.Toplevel(root)
        result_window.title(f"Calendar - {year}-{month}")
        result_label = tk.Label(result_window, text=cal, font=("Courier", 12), justify="left")
        result_label.pack(padx=10, pady=10)
    except ValueError:
        messagebox.showerror("Invalid Date", "Please enter date in YYYY-MM-DD format.")

# Create main window
root = tk.Tk()
root.title("Calendar Viewer")

label = tk.Label(root, text="Enter date (YYYY-MM-DD):")
label.pack(pady=5)

entry = tk.Entry(root, width=20)
entry.pack(pady=5)

button = tk.Button(root, text="Show Calendar", command=show_calendar)
button.pack(pady=10)

root.mainloop()
 # pyright: ignore[reportShadowedImports]