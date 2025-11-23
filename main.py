import tkinter as tk
from display import ControlWindow

scroll_speed = 1  # pixels per step (adjust for speed)
scroll_delay = 1000  # milliseconds between scroll steps
scrolling = False  # flag to start/stop scrolling

def start_scroll():
    global scrolling
    scrolling = True
    scroll_step()

def scroll_step():
    global scrolling
    if scrolling:
        # Scroll the canvas down 1 unit
        canvas.yview_scroll(1, "units")
        # Schedule the next scroll step
        canvas.after(scroll_delay, scroll_step)

def stop_scroll():
    global scrolling
    scrolling = False

def update_text(new_text):
    canvas.delete("all")
    canvas.create_text(
        display_width // 2,
        0,#display_height // 2,
        text=new_text,
        font=("Arial", 30),
        fill="black",
        width=display_width - 40,   # wrap text within this width
        justify="center",           # center-align wrapped lines
        anchor="n"#"center"
    )

    # Update scroll region
    canvas.update_idletasks()  # ensures bbox is calculated
    canvas.config(scrollregion=canvas.bbox("all"))

def center_existing_text():
    items = canvas.find_all()
    if not items:
        return  # nothing on canvas

    canvas_width = canvas.winfo_width()
    canvas_height = canvas.winfo_height()

    for item in items:
        # Move the text to the center
        canvas.coords(item, canvas_width // 2, canvas_height // 2)
        # Update wrap width
        canvas.itemconfig(item, width=canvas_width - 40)

def scroll_display(self, *args):
    # 'args' are the parameters passed by the scrollbar (like "moveto" or "scroll")
    canvas.yview(*args)  # control the main canvas

if __name__ == "__main__":
    root = tk.Tk()

    display_width = 1000
    display_height = 600

    root.title("Teleprompter App")
    root.geometry(f"{display_width}x{display_height}")

    frame = tk.Frame(root)
    frame.pack(fill="both", expand=True)

    # Configure grid
    frame.grid_rowconfigure(0, weight=1)
    frame.grid_columnconfigure(0, weight=1)

    canvas = tk.Canvas(frame, width=display_width, height=display_height, bg="white")
    #canvas.pack(fill="both", expand=True)
    canvas.grid(row=0, column=0, sticky="nsew")

    scrollbar = tk.Scrollbar(frame, orient="vertical", command=canvas.yview)
    #scrollbar.pack(side="right", fill="y")
    scrollbar.grid(row=0, column=1, sticky="ns")

    canvas.configure(yscrollcommand=scrollbar.set)

    control_height = 200
    control_width = 600

    control_window = ControlWindow(
        root,
        update_text,
        center_existing_text,
        scroll_display,
        start_scroll,
        stop_scroll,
        control_width,
        control_height,
        title="Teleprompter Screen",
        canvas=canvas,        
    )

    root.mainloop()