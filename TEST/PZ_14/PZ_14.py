"""Задание 1. Создать прототип формы регистрации (Sign Up).
Задание 2. Создать окно с программой из PZ 2–9 (PZ_2: определить
сколько полных килобайт содержит файл размером N байт).
Вариант 8"""

import tkinter as tk
from tkinter import ttk, messagebox


# ─── Цветовая схема формы Sign Up ────────────────────────────────────────────
HEADER_BG = "#E0922E"
BODY_BG = "#262B40"
LABEL_FG = "#F5DC42"
ENTRY_BG = "#FFFFFF"
PLACEHOLDER_FG = "#9A9A9A"
TEXT_FG = "#1E1E1E"
GREEN_BTN = "#5CB85C"
RED_BTN = "#D9534F"


# ─── Задание 1: форма Sign Up ────────────────────────────────────────────────

def open_signup():
    win = tk.Toplevel(root)
    win.title("Sign Up")
    win.geometry("580x700")
    win.resizable(False, False)
    win.configure(bg=BODY_BG)

    style = ttk.Style(win)
    style.theme_use("clam")
    style.configure("White.TCombobox", fieldbackground=ENTRY_BG,
                     background=ENTRY_BG, foreground=TEXT_FG,
                     arrowcolor=TEXT_FG)

    # шапка
    header = tk.Frame(win, bg=HEADER_BG, height=50)
    header.pack(fill="x", side="top")
    header.pack_propagate(False)
    tk.Label(header, text="Sign Up", bg=HEADER_BG, fg="white",
             font=("Arial", 16, "bold")).pack(side="left", padx=20)

    # тело формы
    body = tk.Frame(win, bg=BODY_BG)
    body.pack(fill="both", expand=True, padx=24, pady=18)
    body.columnconfigure(1, weight=1)

    def add_label(row, text):
        tk.Label(body, text=text, bg=BODY_BG, fg=LABEL_FG,
                 font=("Arial", 10, "bold")).grid(
            row=row, column=0, sticky="w", padx=(0, 18), pady=9)

    def add_placeholder_entry(row, placeholder):
        entry = tk.Entry(body, font=("Arial", 10, "italic"), bg=ENTRY_BG,
                          fg=PLACEHOLDER_FG, relief="flat", bd=0,
                          insertbackground=TEXT_FG)
        entry.insert(0, placeholder)

        def on_focus_in(_event):
            if entry.get() == placeholder:
                entry.delete(0, tk.END)
                entry.config(fg=TEXT_FG, font=("Arial", 10))

        def on_focus_out(_event):
            if not entry.get():
                entry.insert(0, placeholder)
                entry.config(fg=PLACEHOLDER_FG, font=("Arial", 10, "italic"))

        entry.bind("<FocusIn>", on_focus_in)
        entry.bind("<FocusOut>", on_focus_out)
        entry.grid(row=row, column=1, sticky="ew", ipady=6, pady=9)
        return entry

    def add_password_entry(row):
        entry = tk.Entry(body, font=("Arial", 10), bg=ENTRY_BG, fg=TEXT_FG,
                          relief="flat", bd=0, show="*",
                          insertbackground=TEXT_FG)
        entry.grid(row=row, column=1, sticky="ew", ipady=6, pady=9)
        return entry

    # First Name
    add_label(0, "First Name")
    entry_first = add_placeholder_entry(0, "Enter First Name...")

    # Last Name
    add_label(1, "Last Name")
    entry_last = add_placeholder_entry(1, "Enter Last Name...")

    # Screen Name
    add_label(2, "Screen Name")
    entry_screen = add_placeholder_entry(2, "Enter Screen Name...")

    # Date of Birth
    add_label(3, "Date of Birth")
    dob_frame = tk.Frame(body, bg=BODY_BG)
    dob_frame.grid(row=3, column=1, sticky="w", pady=9)

    months = ["January", "February", "March", "April", "May", "June",
              "July", "August", "September", "October", "November", "December"]
    days = [str(d) for d in range(1, 32)]
    years = [str(y) for y in range(1950, 2011)]

    cmb_month = ttk.Combobox(dob_frame, values=months, state="readonly",
                              width=10, style="White.TCombobox")
    cmb_month.set("May")
    cmb_month.pack(side="left", padx=(0, 6), ipady=2)

    cmb_day = ttk.Combobox(dob_frame, values=days, state="readonly",
                            width=4, style="White.TCombobox")
    cmb_day.set("5")
    cmb_day.pack(side="left", padx=(0, 6), ipady=2)

    cmb_year = ttk.Combobox(dob_frame, values=years, state="readonly",
                             width=7, style="White.TCombobox")
    cmb_year.set("1985")
    cmb_year.pack(side="left", ipady=2)

    # Gender
    add_label(4, "Gender")
    gender_frame = tk.Frame(body, bg=BODY_BG)
    gender_frame.grid(row=4, column=1, sticky="w", pady=9)

    gender_var = tk.StringVar(value="M")
    tk.Radiobutton(gender_frame, text="Male", variable=gender_var, value="M",
                    bg=BODY_BG, fg=LABEL_FG, selectcolor="#E74C3C",
                    activebackground=BODY_BG, activeforeground=LABEL_FG,
                    font=("Arial", 10, "bold")).pack(side="left", padx=(0, 16))
    tk.Radiobutton(gender_frame, text="Female", variable=gender_var, value="F",
                    bg=BODY_BG, fg=LABEL_FG, selectcolor="#3DB1E0",
                    activebackground=BODY_BG, activeforeground=LABEL_FG,
                    font=("Arial", 10, "bold")).pack(side="left")

    # Country
    add_label(5, "Country")
    countries = ["USA", "Canada", "United Kingdom", "Germany", "France",
                  "Russia", "China", "Japan", "Belarus", "Ukraine"]
    cmb_country = ttk.Combobox(body, values=countries, state="readonly",
                                style="White.TCombobox")
    cmb_country.set("USA")
    cmb_country.grid(row=5, column=1, sticky="ew", ipady=4, pady=9)

    # E-mail
    add_label(6, "E-mail")
    entry_email = add_placeholder_entry(6, "Enter E-mail......")

    # Phone
    add_label(7, "Phone")
    entry_phone = add_placeholder_entry(7, "Enter Phone......")

    # Password
    add_label(8, "Password")
    entry_pass = add_password_entry(8)

    # Confirm Password
    add_label(9, "Confirm Password")
    entry_confirm = add_password_entry(9)

    # Чекбокс с условиями
    agree_var = tk.IntVar(value=0)
    tk.Checkbutton(body, text="I agree to the Terms of Use",
                    variable=agree_var, bg=BODY_BG, fg=LABEL_FG,
                    selectcolor=ENTRY_BG, activebackground=BODY_BG,
                    activeforeground=LABEL_FG,
                    font=("Arial", 9, "bold")).grid(
        row=10, column=1, sticky="w", pady=(12, 0))

    # подвал с кнопками
    footer = tk.Frame(win, bg=HEADER_BG, height=64)
    footer.pack(fill="x", side="bottom")
    footer.pack_propagate(False)

    def on_submit():
        if not agree_var.get():
            messagebox.showwarning("Sign Up",
                                    "Необходимо согласиться с условиями использования",
                                    parent=win)
            return
        messagebox.showinfo(
            "Sign Up",
            f"Регистрация выполнена!\n\n"
            f"Имя: {entry_first.get()}\n"
            f"Фамилия: {entry_last.get()}\n"
            f"Дата рождения: {cmb_day.get()} {cmb_month.get()} {cmb_year.get()}\n"
            f"Пол: {'Male' if gender_var.get() == 'M' else 'Female'}\n"
            f"Страна: {cmb_country.get()}",
            parent=win)

    tk.Button(footer, text="submit", font=("Arial", 11, "bold"), fg="white",
              bg=GREEN_BTN, relief="flat", padx=18, pady=6,
              command=on_submit).pack(side="right", padx=(8, 24), pady=14)
    tk.Button(footer, text="Cancel", font=("Arial", 11, "bold"), fg="white",
              bg=RED_BTN, relief="flat", padx=18, pady=6,
              command=win.destroy).pack(side="right", pady=14)


# ─── Задание 2: перевод байт → килобайты ─────────────────────────────────────

def open_kilobytes():
    win = tk.Toplevel(root)
    win.title("Байты → Килобайты")
    win.geometry("380x200")
    win.resizable(False, False)
    win.configure(bg="#1e1e2e")

    tk.Label(win, text="Перевод байт в килобайты", font=("Arial", 14, "bold"),
             bg="#1e1e2e", fg="#cdd6f4").pack(pady=14)

    frame = tk.Frame(win, bg="#1e1e2e")
    frame.pack(padx=30, fill="x")

    tk.Label(frame, text="Размер файла (байт):", bg="#1e1e2e", fg="#cdd6f4",
             font=("Arial", 11)).grid(row=0, column=0, sticky="w", pady=6)
    entry_bytes = tk.Entry(frame, font=("Arial", 11), bg="#313244",
                           fg="#cdd6f4", insertbackground="#cdd6f4",
                           relief="flat", bd=4)
    entry_bytes.grid(row=0, column=1, padx=8, pady=6, sticky="ew")
    frame.columnconfigure(1, weight=1)

    lbl_result = tk.Label(win, text="", font=("Arial", 12),
                          bg="#1e1e2e", fg="#a6e3a1")
    lbl_result.pack(pady=4)

    def calculate():
        try:
            n = int(entry_bytes.get())
            kb = n // 1024
            lbl_result.config(text=f"{n} байт = {kb} полных килобайт")
        except ValueError:
            lbl_result.config(text="Ошибка: введите целое число", fg="#f38ba8")

    tk.Button(win, text="Вычислить", font=("Arial", 11, "bold"),
              bg="#89b4fa", fg="#1e1e2e", relief="flat", padx=10, pady=6,
              command=calculate).pack(pady=6)


# ─── Главное окно ─────────────────────────────────────────────────────────────

root = tk.Tk()
root.title("Практическая работа 14 — Вариант 8")
root.geometry("320x200")
root.resizable(False, False)
root.configure(bg="#1e1e2e")

tk.Label(root, text="Практическая работа 14", font=("Arial", 14, "bold"),
         bg="#1e1e2e", fg="#cdd6f4").pack(pady=20)

tk.Button(root, text="Задание 1: Регистрация (Sign Up)",
          font=("Arial", 11), bg="#89b4fa", fg="#1e1e2e",
          relief="flat", padx=10, pady=6, width=26,
          command=open_signup).pack(pady=6)

tk.Button(root, text="Задание 2: Байты → Килобайты",
          font=("Arial", 11), bg="#a6e3a1", fg="#1e1e2e",
          relief="flat", padx=10, pady=6, width=26,
          command=open_kilobytes).pack(pady=6)

root.mainloop()
