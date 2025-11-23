import tkinter as tk
from display import ControlWindow

def update_text(new_text):
    canvas.delete("all")
    canvas.create_text(
        display_width//2,
        display_height//2,
        text=new_text,
        font=("Arial", 30),
        fill="black"
    )

if __name__ == "__main__":
    root = tk.Tk()

    display_width = 1000
    display_height = 600

    root.title("Teleprompter App")
    root.geometry(f"{display_width}x{display_height}")

    control_height = 200
    control_width = 600

    control_window = ControlWindow(
        root,
        update_text,
        control_width,
        control_height,
        title="Teleprompter Screen",
    )

    canvas_text = "Welcome to the Teleprompter App"

    canvas = tk.Canvas(width=display_width, height=display_height, bg="white")
    canvas.pack(fill="both", expand=True)

    root.mainloop()