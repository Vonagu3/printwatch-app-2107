import tkinter as tk


def create_window() -> tk.Tk:
    root = tk.Tk()
    root.title("Видеоконтроль 3D-печати")
    root.geometry("900x600")
    return root


def main() -> None:
    root = create_window()
    root.mainloop()
