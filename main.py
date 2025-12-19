import tkinter as tk
from application import App


def main():
    # Initialize Tk root widget
    root = tk.Tk()

    # Getting width and height (pixels)
    w, h = root.winfo_screenwidth(), root.winfo_screenheight()

    # Window at full screen
    root.geometry(f"{w}x{h}+0+0")
    root.title("IoT App")

    app = App(root)

    # Closing window event
    root.protocol("WM_DELETE_WINDOW", root.destroy)

    app.mainloop()


if __name__ == "__main__":
    main()

