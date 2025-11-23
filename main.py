import tkinter as tk
from display import DisplayWindow

if __name__ == "__main__":
    root = tk.Tk()
    root.title("Teleprompter App")
    root.geometry("300x200")

    display = DisplayWindow(
        root,
        width=1000,
        height=600,
        title="Teleprompter Screen"
    )

    text2 = "Hello World"
    display.show_text(text2,40)
    root.mainloop()