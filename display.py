import tkinter as tk

class BaseWindow:
    def __init__(self, root, width=800, height=600, title="Window"):
        # root is the main Tk instance or parent window
        self.root = tk.Toplevel(root)
        self.root.title(title)
        self.root.geometry(f"{width}x{height}")

        #self.canvas = tk.Canvas(self.root, width=width, height=height, bg="white")
        #self.canvas.pack(fill="both", expand=True)

    def set_title(self, title):
        self.root.title(title)

    #def clear(self):
        #self.canvas.delete("all")

    def mainloop(self):
        self.root.mainloop()

class ControlWindow(BaseWindow):
    def __init__(self, root, update_callback, center_text,scroll_display, start_scroll, stop_scroll,width=800, height=300, title="Teleprompter Control Panel", canvas=None):
        self.update_callback = update_callback
        self.center_text = center_text
        self.scroll_display = scroll_display
        self.start_scroll = start_scroll
        self.stop_scroll = stop_scroll
        self.width = width
        self.height = height
        ########################
        super().__init__(root, width, height, title)

        self.canvas = canvas
        self.scrollbar = tk.Scrollbar(self.root, orient="vertical", command=self.canvas.yview)
        self.scrollbar.grid(row=0, column=4,sticky="ns", padx=10, pady=10)
        self.canvas.configure(yscrollcommand=self.scrollbar.set)


        # Configure grid: two rows, one column
        self.root.grid_rowconfigure(0, weight=1)   # Text row expands
        self.root.grid_rowconfigure(1, weight=0)
        self.root.grid_rowconfigure(2, weight=0)     # Button row stays fixed
        #self.root.grid_columnconfigure(0, weight=1)  # Column expands horizontally

        self.root.grid_columnconfigure(0, weight=1)
        self.root.grid_columnconfigure(1, weight=1)
        self.root.grid_columnconfigure(2, weight=1)

        # Text widget fills top and expands
        self.editor_text = tk.Text(self.root, font=("Arial", 16))
        self.editor_text.grid(row=0, column=0, columnspan=3, sticky="nsew", padx=10, pady=(10, 5))

         # Button at the bottom   
        self.text_button = tk.Button(self.root, text="Stop", command=self.stop_scroll)
        self.text_button.grid(row=1, column=0, sticky="ew", padx=10, pady=(5, 10))

        self.text_button = tk.Button(self.root, text="Play", command=self.start_scroll)
        self.text_button.grid(row=1, column=1, sticky="ew", padx=10, pady=(5, 10))

        self.text_button = tk.Button(self.root, text="Send Text", command=self.send_text)
        self.text_button.grid(row=1, column=2, sticky="ew", padx=10, pady=(5, 10))

        self.text_button = tk.Button(self.root, text="Center Align", command=self.center_text)
        self.text_button.grid(row=2, column=0, sticky="ew", padx=10, pady=(5, 10))

        self.scrollbar = tk.Scrollbar(self.root, orient="vertical", command=self.scroll_display)
        self.scrollbar.grid(row=0, column=4, sticky="ns", padx=(5,0), pady=10)

    def show_text(self, text, font_size=40):
        self.clear()
        self.text_id = self.canvas.create_text(
            self.width//2, self.height//2,
            text=text,
            font=("Arial", font_size),
            fill="black"
        )

    def send_text(self):
        text = self.editor_text.get("1.0", tk.END)
        if text:
            self.update_callback(text.strip())

    def center_text(self):
        self.center_text()

    def scroll_display(self, *args):
        self.scroll_display(*args)

    def start_scroll(self):
        self.start_scroll()

    def stop_scroll(self):
        self.stop_scroll()