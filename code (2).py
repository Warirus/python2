
import tkinter as tk
from tkinter import ttk, messagebox
import json
import os
import re

class InsuranceApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Система учета страховых договоров")
        self.root.geometry("850x600")

        self.file_path = "contracts.json"
        self.contracts = self.load_data()

        self.setup_ui()
        self.update_treeview(self.contracts)

    def setup_ui(self):
        """Настройка элементов интерфейса"""
        # --- Фрейм ввода данных ---
        input_frame = tk.LabelFrame(self.root, text="Новый договор", padx=10, pady=10)
        input_frame.pack(fill="x", padx=20, pady=10)

        # Поля ввода
        tk.Label(input_frame, text="Дата (ГГГГ-ММ-ДД):").grid(row=0, column=0, sticky="w")
        self.date_entry = tk.Entry(input_frame)
        self.date_entry.grid(row=0, column=1, padx=5, pady=2)

        tk.Label(input_frame, text="Сумма:").grid(row=0, column=2, sticky="w")
        self.amount_entry = tk.Entry(input_frame)
        self.amount_entry.grid(row=0, column=3, padx=5, pady=2)

        tk.Label(input_frame, text="Вид страхования:").grid(row=1, column=0, sticky="w")
        self.type_cb = ttk.Combobox(input_frame, values=["Авто", "Имущество", "ДМС", "Жизнь"])
        self.type_cb.grid(row=1, column=1, padx=5, pady=2)

        tk.Label(input_frame, text="Тариф (%):").grid(row=1, column=2, sticky="w")
        self.rate_entry = tk.Entry(input_frame)
        self.rate_entry.grid(row=1, column=3, padx=5, pady=2)

        tk.Label(input_frame, text="Филиал:").grid(row=2, column=0, sticky="w")
        self.branch_entry = tk.Entry(input_frame)
        self.branch_entry.grid(row=2, column=1, padx=5, pady=2)

        # Кнопки
        btn_frame = tk.Frame(self.root)
        btn_frame.pack(pady=5)

        tk.Button(btn_frame, text="Добавить договор", bg="#4CAF50", fg="white", 
                  command=self.add_contract).pack(side="left", padx=10)
        tk.Button(btn_frame, text="Очистить поля", command=self.clear_fields).pack(side="left", padx=10)

        # --- Фрейм фильтрации ---
        filter_frame = tk.Frame(self.root)
        filter_frame.pack(fill="x", padx=20, pady=5)
        
        tk.Label(filter_frame, text="Фильтр по филиалу:").pack(side="left")
        self.filter_entry = tk.Entry(filter_frame)
        self.filter_entry.pack(side="left", padx=5)
        tk.Button(filter_frame, text="Применить", command=self.apply_filter).pack(side="left")
        tk.Button(filter_frame, text="Сброс", command=lambda: self.update_treeview(self.contracts)).pack(side="left", padx=5)

        # --- Таблица (Treeview) ---
        columns = ("date", "amount", "type", "rate", "branch")
        self.tree = ttk.Treeview(self.root, columns=columns, show="headings")
        
        self.tree.heading("date", text="Дата")
        self.tree.heading("amount", text="Сумма")
        self.tree.heading("type", text="Вид")
        self.tree.heading("rate", text="Тариф")
        self.tree.heading("branch", text="Филиал")
        
        self.tree.pack(fill="both", expand=True, padx=20, pady=10)

    def validate(self):
        """Валидация введенных данных"""
        date = self.date_entry.get()
        amount = self.amount_entry.get()
        rate = self.rate_entry.get()
        branch = self.branch_entry.get()
        ins_type = self.type_cb.get()

        if not all([date, amount, rate, branch, ins_type]):
            messagebox.showerror("Ошибка", "Все поля должны быть заполнены!")
            return False

        # Проверка даты (формат ГГГГ-ММ-ДД)
        if not re.match(r"^\d{4}-\d{2}-\d{2}$", date):
            messagebox.showerror("Ошибка", "Неверный формат даты! Используйте ГГГГ-ММ-ДД")
            return False

        # Проверка чисел
        try:
            float(amount)
            float(rate)
        except ValueError:
            messagebox.showerror("Ошибка", "Сумма и Тариф должны быть числами!")
            return False

        return True

    def add_contract(self):
        """Добавление нового договора"""
        if self.validate():
            new_contract = {
                "date": self.date_entry.get(),
                "amount": self.amount_entry.get(),
                "type": self.type_cb.get(),
                "rate": self.rate_entry.get(),
                "branch": self.branch_entry.get()
            }
            self.contracts.append(new_contract)
            self.save_data()
            self.update_treeview(self.contracts)
            self.clear_fields()
            messagebox.showinfo("Успех", "Договор успешно добавлен!")

    def apply_filter(self):
        """Фильтрация данных по филиалу"""
        query = self.filter_entry.get().lower()
        filtered = [c for c in self.contracts if query in c['branch'].lower()]
        self.update_treeview(filtered)

    def update_treeview(self, data_list):
        """Обновление таблицы на экране"""
        for i in self.tree.get_children():
            self.tree.delete(i)
        for item in data_list:
            self.tree.insert("", "end", values=(item['date'], item['amount'], 
                                              item['type'], item['rate'], item['branch']))

    def clear_fields(self):
        self.date_entry.delete(0, tk.END)
        self.amount_entry.delete(0, tk.END)
        self.rate_entry.delete(0, tk.END)
        self.branch_entry.delete(0, tk.END)
        self.type_cb.set('')

    def load_data(self):
        """Загрузка из JSON"""
        if os.path.exists(self.file_path):
            with open(self.file_path, "r", encoding="utf-8") as f:
                return json.load(f)
        return []

    def save_data(self):
        """Сохранение в JSON"""
        with open(self.file_path, "w", encoding="utf-8") as f:
            json.dump(self.contracts, f, ensure_ascii=False, indent=4)

if __name__ == "__main__":
    root = tk.Tk()
    app = InsuranceApp(root)
    root.mainloop()
