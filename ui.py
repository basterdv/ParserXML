import tkinter as tk
from tkinter import ttk
import customtkinter as ctk


class AppGui(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Data Engine 2026")
        self.geometry("1100x700")

        # Grid layout 1x2 (Sidebar + Content)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # Sidebar
        self.sidebar = ctk.CTkFrame(self, width=200, corner_radius=0)
        self.sidebar.grid(row=0, column=0, sticky="nsew")

        self.logo_label = ctk.CTkLabel(self.sidebar, text="PARSER PRO", font=ctk.CTkFont(size=20, weight="bold"))
        self.logo_label.pack(pady=20, padx=20)

        self.btn_load = ctk.CTkButton(self.sidebar, text="Import XLSX", compound="left")
        self.btn_load.pack(pady=10, padx=20)

        # Progress Section
        self.progress = ctk.CTkProgressBar(self.sidebar)
        self.progress.pack(pady=20, padx=20)
        self.progress.set(0)

        # Content Area (Table)
        self.main_frame = ctk.CTkFrame(self, corner_radius=15)
        self.main_frame.grid(row=0, column=1, padx=20, pady=20, sticky="nsew")

        # Используем стандартный Treeview для данных (в кастомном контейнере)
        from tkinter import ttk
        style = ttk.Style()
        style.theme_use("default")
        style.configure("Treeview", background="#2b2b2b", foreground="white", fieldbackground="#2b2b2b", borderwidth=0)
        style.map("Treeview", background=[('selected', '#1f538d')])

        self.tree = ttk.Treeview(self.main_frame, show="headings")
        self.tree.pack(expand=True, fill="both", padx=5, pady=5)

    def update_progress(self, value: float):
        """Value от 0 до 1"""
        self.progress.set(value)

    def update_table(self, headers, rows):
        self.tree["columns"] = headers
        for h in headers:
            self.tree.heading(h, text=h.upper())
            self.tree.column(h, width=150, anchor="center")

        self.tree.delete(*self.tree.get_children())
        for row in rows:
            self.tree.insert("", "end", values=row)
