import tkinter as tk
from tkinter import filedialog, messagebox

class Notepad:
    def __init__(self, root):
        self.root = root
        self.root.title("Notepad Python")
        self.root.geometry("600x400")

        self.text_area = tk.Text(root, wrap="word", undo=True)
        self.text_area.pack(fill="both", expand=1)

        # Menu
        menu_bar = tk.Menu(root)
        root.config(menu=menu_bar)

        file_menu = tk.Menu(menu_bar, tearoff=0)
        menu_bar.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="Open", command=self.open_file)
        file_menu.add_command(label="Save", command=self.save_file)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=root.quit)

        edit_menu = tk.Menu(menu_bar, tearoff=0)
        menu_bar.add_cascade(label="Edit", menu=edit_menu)
        edit_menu.add_command(label="Search", command=self.search_text)

    def open_file(self):
        file_path = filedialog.askopenfilename(filetypes=[("Text Files", "*.txt")])
        if file_path:
            with open(file_path, "r") as file:
                self.text_area.delete(1.0, tk.END)
                self.text_area.insert(tk.END, file.read())

    def save_file(self):
        file_path = filedialog.asksaveasfilename(defaultextension=".txt",
                                                 filetypes=[("Text Files", "*.txt")])
        if file_path:
            with open(file_path, "w") as file:
                file.write(self.text_area.get(1.0, tk.END))

    def search_text(self):
        target = tk.simpledialog.askstring("Search", "Enter text to find:")
        self.text_area.tag_remove("highlight", "1.0", tk.END)
        if target:
            idx = "1.0"
            while True:
                idx = self.text_area.search(target, idx, nocase=1, stopindex=tk.END)
                if not idx:
                    break
                lastidx = f"{idx}+{len(target)}c"
                self.text_area.tag_add("highlight", idx, lastidx)
                self.text_area.tag_config("highlight", background="yellow")
                idx = lastidx

if __name__ == "__main__":
    root = tk.Tk()
    Notepad(root)
    root.mainloop()
