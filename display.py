import tkinter as tk

class BaseWindow:
    def __init__(self, root, width=800, height=600, title="Window"):
        # root is the main Tk instance or parent window
        self.root = tk.Toplevel(root)
        self.root.title(title)
        self.root.geometry(f"{width}x{height}")

        self.canvas = tk.Canvas(self.root, width=width, height=height, bg="white")
        self.canvas.pack(fill="both", expand=True)

    def set_title(self, title):
        self.root.title(title)

    def clear(self):
        self.canvas.delete("all")

    def mainloop(self):
        self.root.mainloop()

class DisplayWindow(BaseWindow):
    def __init__(self, root, width=800, height=600, title="Teleprompter Display"):
        super().__init__(root, width, height, title)
        
        # Example: big text display
        self.text_id = None

    def show_text(self, text, font_size=40):
        self.clear()
        self.text_id = self.canvas.create_text(
            400, 300,
            text=text,
            font=("Arial", font_size),
            fill="black"
        )