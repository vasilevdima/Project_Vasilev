"""Задание 1. Создать прототип формы Входа в систему (Sign In).
Задание 2. Создать окно с программой из PZ 2–9 (PZ_2: определить
сколько полных килобайт содержит файл размером N байт).
Вариант 8"""

import tkinter as tk
from tkinter import messagebox


# ─── Задание 1: форма Sign In ────────────────────────────────────────────────

def open_signin():
    win = tk.Toplevel(root)
    win.title("Вход в систему")
    win.geometry("360x260")
    win.resizable(False, False)
    win.configure(bg="#1e1e2e")

    tk.Label(win, text="Вход в систему", font=("Arial", 16, "bold"),
             bg="#1e1e2e", fg="#cdd6f4").pack(pady=18)

    frame = tk.Frame(win, bg="#1e1e2e")
    frame.pack(padx=30, fill="x")

    tk.Label(frame, text="Логин:", bg="#1e1e2e", fg="#cdd6f4",
             font=("Arial", 11)).grid(row=0, column=0, sticky="w", pady=5)
    entry_login = tk.Entry(frame, font=("Arial", 11), bg="#313244",
                           fg="#cdd6f4", insertbackground="#cdd6f4",
                           relief="flat", bd=4)
    entry_login.grid(row=0, column=1, padx=8, pady=5, sticky="ew")

    tk.Label(frame, text="Пароль:", bg="#1e1e2e", fg="#cdd6f4",
             font=("Arial", 11)).grid(row=1, column=0, sticky="w", pady=5)
    entry_pass = tk.Entry(frame, font=("Arial", 11), bg="#313244",
                          fg="#cdd6f4", insertbackground="#cdd6f4",
                          show="*", relief="flat", bd=4)
    entry_pass.grid(row=1, column=1, padx=8, pady=5, sticky="ew")
    frame.columnconfigure(1, weight=1)

    def signin():
        login = entry_login.get().strip()
        pwd = entry_pass.get().strip()
        if not login or not pwd:
            messagebox.showwarning("Предупреждение", "Заполните все поля",
                                   parent=win)
        elif login == "admin" and pwd == "1234":
            messagebox.showinfo("Успех", f"Добро пожаловать, {login}!",
                                parent=win)
            win.destroy()
        else:
            messagebox.showerror("Ошибка", "Неверный логин или пароль",
                                 parent=win)

    tk.Button(win, text="Войти", font=("Arial", 11, "bold"),
              bg="#89b4fa", fg="#1e1e2e", relief="flat", padx=10, pady=6,
              command=signin).pack(pady=16)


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

tk.Button(root, text="Задание 1: Вход в систему",
          font=("Arial", 11), bg="#89b4fa", fg="#1e1e2e",
          relief="flat", padx=10, pady=6, width=26,
          command=open_signin).pack(pady=6)

tk.Button(root, text="Задание 2: Байты → Килобайты",
          font=("Arial", 11), bg="#a6e3a1", fg="#1e1e2e",
          relief="flat", padx=10, pady=6, width=26,
          command=open_kilobytes).pack(pady=6)

root.mainloop()
