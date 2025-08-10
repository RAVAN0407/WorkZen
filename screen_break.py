import time
import tkinter as tk
from tkinter import font

def show_alert():
    # Create window
    alert = tk.Tk()
    alert.title("Alert")
    alert.geometry("750x150")
    alert.resizable(False, False)
    alert.configure(bg="white")

    # Remove title bar for cleaner look
    alert.overrideredirect(True)

    # Red header
    header = tk.Frame(alert, bg="#d93025", height=35)
    header.pack(fill="x")
    tk.Label(
        header,
        text="Screen Break Alert!",
        bg="#d93025",
        fg="white",
        font=("Arial", 12, "bold")
    ).pack(side="left", padx=10, pady=5)

    # Main content frame
    body = tk.Frame(alert, bg="white")
    body.pack(expand=True, fill="both", pady=(10, 0))

    # Warning icon (triangle)
    canvas = tk.Canvas(body, width=40, height=40, bg="white", highlightthickness=0)
    canvas.create_polygon(
        20, 0, 40, 35, 0, 35,
        fill="#f4b400", outline="#f4b400"
    )
    canvas.create_text(20, 20, text="!", fill="black", font=("Arial", 18, "bold"))
    canvas.grid(row=0, column=0, padx=10)

    # Alert text
    tk.Label(
        body,
        text="Time to take a short break — you've been at the screen for 20 minutes.\nGive your eyes and mind a quick rest!",
        bg="white",
        fg="black",
        font=("Arial", 14, "bold"),
        justify="left"
    ).grid(row=0, column=1, sticky="w", padx=5)

    # OK button
    button_frame = tk.Frame(alert, bg="white")
    button_frame.pack(pady=10)
    ok_btn = tk.Button(
        button_frame,
        text="OK",
        font=("Arial", 12, "bold"),
        bg="#f0f0f0",
        fg="black",
        relief="flat",
        width=10,
        command=alert.destroy
    )
    ok_btn.pack()

    # Center window on screen
    alert.update_idletasks()
    w = alert.winfo_screenwidth()
    h = alert.winfo_screenheight()
    size = tuple(int(_) for _ in alert.geometry().split('+')[0].split('x'))
    x = w//2 - size[0]//2
    y = h//2 - size[1]//2
    alert.geometry(f"{size[0]}x{size[1]}+{x}+{y}")

    # Auto-close after 5 seconds
    alert.after(5000, alert.destroy)

    alert.mainloop()


if __name__ == "__main__":
    while True:
        time.sleep(20 * 60)  # 20 minutes
        show_alert()
    
