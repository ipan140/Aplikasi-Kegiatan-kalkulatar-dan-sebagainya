import tkinter as tk
from tkinter import messagebox
import os

class ToDoList:
    def __init__(self, root):
        self.root = root
        self.root.title("To-Do List")
        self.tasks_file = "tasks.txt"

        self.tasks = []
        self.load_tasks()

        self.task_var = tk.StringVar()
        tk.Entry(root, textvariable=self.task_var, width=40).pack(side="left", padx=5)
        tk.Button(root, text="Add Task", command=self.add_task).pack(side="left")

        self.listbox = tk.Listbox(root, selectmode="multiple", width=50)
        self.listbox.pack(pady=10)

        tk.Button(root, text="Mark Done", command=self.mark_done).pack(side="left")
        tk.Button(root, text="Delete", command=self.delete_task).pack(side="left")

        self.refresh_list()

    def load_tasks(self):
        if os.path.exists(self.tasks_file):
            with open(self.tasks_file, "r") as file:
                self.tasks = [line.strip() for line in file.readlines()]

    def save_tasks(self):
        with open(self.tasks_file, "w") as file:
            for task in self.tasks:
                file.write(task + "\n")

    def add_task(self):
        task = self.task_var.get()
        if task:
            self.tasks.append(task)
            self.task_var.set("")
            self.save_tasks()
            self.refresh_list()

    def mark_done(self):
        selected = self.listbox.curselection()
        for i in selected:
            if not self.tasks[i].startswith("[Done] "):
                self.tasks[i] = "[Done] " + self.tasks[i]
        self.save_tasks()
        self.refresh_list()

    def delete_task(self):
        selected = list(self.listbox.curselection())
        for i in reversed(selected):
            self.tasks.pop(i)
        self.save_tasks()
        self.refresh_list()

    def refresh_list(self):
        self.listbox.delete(0, tk.END)
        for task in self.tasks:
            self.listbox.insert(tk.END, task)

if __name__ == "__main__":
    root = tk.Tk()
    ToDoList(root)
    root.mainloop()
