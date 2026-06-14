import tkinter as tk
from tkinter import messagebox, ttk

# Три реализации списка
from list_wrapper import CycledList          # C++ ручная (ctypes)
from stl_wrapper import STLCycledList        # C++ STL (pybind11)
from python_list import PyCycledList         # Python

class ListApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Циклический двусвязный список (3 реализации)")
        self.root.geometry("850x600")
        
        # Переменная для выбора реализации
        self.impl_var = tk.StringVar(value="cpp_manual")
        self.list = None  # будет создан при switch
        
        self.setup_ui()
        self.switch_implementation()
        self.update_display()
    
    def setup_ui(self):
        # Стиль для голубых кнопок
        style = ttk.Style()
        style.theme_use('clam')
        style.configure('Blue.TButton', 
                        background='#4dc3ff',
                        foreground='white',
                        font=('Arial', 10))
        style.map('Blue.TButton',
                  background=[('active', '#2aa0e0')])
        
        # ===== РАМКА ВЫБОРА РЕАЛИЗАЦИИ =====
        impl_frame = tk.LabelFrame(self.root, text="Выбор реализации", padx=10, pady=5)
        impl_frame.pack(pady=10, fill=tk.X, padx=10)
        
        ttk.Radiobutton(impl_frame, text="C++ (ручная реализация, ctypes)", 
                        variable=self.impl_var, value="cpp_manual").pack(anchor=tk.W)
        ttk.Radiobutton(impl_frame, text="C++ (STL: list, алгоритмы, pybind11)", 
                        variable=self.impl_var, value="cpp_stl").pack(anchor=tk.W)
        ttk.Radiobutton(impl_frame, text="Python (чистый Python)", 
                        variable=self.impl_var, value="python").pack(anchor=tk.W)
        
        ttk.Button(impl_frame, text="Применить", command=self.switch_implementation, 
                   style='Blue.TButton').pack(pady=5)
        
        # ===== ПОЛЯ ВВОДА =====
        input_frame = tk.Frame(self.root)
        input_frame.pack(pady=10)
        
        tk.Label(input_frame, text="Значение:").grid(row=0, column=0, padx=5)
        self.value_entry = tk.Entry(input_frame, width=10)
        self.value_entry.grid(row=0, column=1, padx=5)
        
        tk.Label(input_frame, text="Позиция:").grid(row=0, column=2, padx=5)
        self.pos_entry = tk.Entry(input_frame, width=10)
        self.pos_entry.grid(row=0, column=3, padx=5)
        
        # ===== ОСНОВНЫЕ КНОПКИ =====
        btn_frame = tk.Frame(self.root)
        btn_frame.pack(pady=10)
        
        ttk.Button(btn_frame, text="Добавить", command=self.do_insert, style='Blue.TButton').pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Удалить", command=self.do_delete, style='Blue.TButton').pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Получить", command=self.do_get, style='Blue.TButton').pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Очистить", command=self.do_clear, style='Blue.TButton').pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="Сумма/Произведение", command=self.do_calc, style='Blue.TButton').pack(side=tk.LEFT, padx=5)
        
        # ===== STL-СПЕЦИФИЧНЫЕ КНОПКИ (будут видны только для STL) =====
        self.stl_frame = tk.Frame(self.root)
        self.stl_frame.pack(pady=5)
        
        ttk.Button(self.stl_frame, text="Развернуть (reverse)", command=self.do_reverse, style='Blue.TButton').pack(side=tk.LEFT, padx=5)
        ttk.Button(self.stl_frame, text="Сортировать (sort)", command=self.do_sort, style='Blue.TButton').pack(side=tk.LEFT, padx=5)
        
        # ===== ОБЛАСТЬ ДЛЯ РИСОВАНИЯ С ПРОКРУТКОЙ =====
        canvas_frame = tk.Frame(self.root)
        canvas_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        self.canvas = tk.Canvas(canvas_frame, bg="white", relief=tk.SUNKEN, bd=2)
        scrollbar = tk.Scrollbar(canvas_frame, orient=tk.VERTICAL, command=self.canvas.yview)
        self.canvas.configure(yscrollcommand=scrollbar.set)
        
        self.canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.draw_frame = tk.Frame(self.canvas, bg="white")
        self.canvas_window = self.canvas.create_window((0, 0), window=self.draw_frame, anchor="nw")
        
        self.draw_frame.bind("<Configure>", self.on_frame_configure)
        self.canvas.bind("<Configure>", self.on_canvas_configure)
        self.canvas.bind("<MouseWheel>", self.on_mousewheel)
        
        # ===== ИНФОРМАЦИОННАЯ СТРОКА =====
        self.info_label = tk.Label(self.root, text="Готов", font=("Arial", 10))
        self.info_label.pack(pady=5)
    
    def switch_implementation(self):
        """Переключение между тремя реализациями"""
        impl = self.impl_var.get()
        
        if impl == "cpp_manual":
            self.list = CycledList()
            self.show_info("Используется: C++ ручная реализация (ctypes)", "green")
        elif impl == "cpp_stl":
            self.list = STLCycledList()
            self.show_info("Используется: C++ STL (pybind11)", "blue")
        else:
            self.list = PyCycledList()
            self.show_info("Используется: Python реализация", "orange")
        
        self.update_display()
    
    def on_frame_configure(self, event):
        self.canvas.configure(scrollregion=self.canvas.bbox("all"))
    
    def on_canvas_configure(self, event):
        self.canvas.itemconfig(self.canvas_window, width=event.width)
    
    def on_mousewheel(self, event):
        self.canvas.yview_scroll(int(-1*(event.delta/120)), "units")
    
    def update_display(self):
        """Отрисовка списка сеткой 8xN"""
        for widget in self.draw_frame.winfo_children():
            widget.destroy()
        
        if not self.list:
            return
        
        items = self.list.get_all()
        size = self.list.size()
        
        if not items:
            tk.Label(self.draw_frame, text="Список пуст", bg="white", fg="gray", font=("Arial", 14)).pack(pady=50)
            self.info_label.config(text=f"Размер: 0")
            return
        
        # Параметры сетки
        items_per_row = 8
        circle_size = 60
        spacing = 10
        
        grid_frame = tk.Frame(self.draw_frame, bg="white")
        grid_frame.pack(pady=20, padx=20)
        
        for i, val in enumerate(items):
            row = i // items_per_row
            col = i % items_per_row
            
            item_frame = tk.Frame(grid_frame, bg="white", width=circle_size, height=circle_size+20)
            item_frame.grid(row=row, column=col, padx=spacing, pady=spacing)
            item_frame.grid_propagate(False)
            
            # Круг с числом
            circle_canvas = tk.Canvas(item_frame, width=circle_size-10, height=circle_size-10, bg="white", highlightthickness=0)
            circle_canvas.pack()
            circle_canvas.create_oval(5, 5, circle_size-15, circle_size-15, fill="lightblue", outline="blue", width=2)
            circle_canvas.create_text(circle_size//2-5, circle_size//2-5, text=str(val), font=("Arial", 10))
            
            # Номер позиции
            pos_label = tk.Label(item_frame, text=f"[{i}]", font=("Arial", 8), fg="gray", bg="white")
            pos_label.pack()
        
        # Замыкающая надпись
        if size > 0:
            cycle_label = tk.Label(self.draw_frame, text="↺ Циклическая связь (последний → первый)", 
                                   font=("Arial", 10), fg="red", bg="white")
            cycle_label.pack(pady=5)
        
        self.info_label.config(text=f"Размер: {size}")
    
    def do_insert(self):
        try:
            value = int(self.value_entry.get())
            pos_str = self.pos_entry.get().strip()
            pos = int(pos_str) if pos_str else self.list.size()
            
            success, msg = self.list.insert(value, pos)
            if success:
                self.update_display()
                self.show_info(msg, "green")
            else:
                self.show_error(msg)
        except ValueError:
            self.show_error("Введите целые числа!")
    
    def do_delete(self):
        try:
            pos = int(self.pos_entry.get())
            success, msg = self.list.delete(pos)
            if success:
                self.update_display()
                self.show_info(msg, "green")
            else:
                self.show_error(msg)
        except ValueError:
            self.show_error("Введите позицию!")
    
    def do_get(self):
        try:
            pos = int(self.pos_entry.get())
            success, result = self.list.get(pos)
            if success:
                self.show_info(f"Значение на позиции {pos}: {result}", "blue")
            else:
                self.show_error(str(result))
        except ValueError:
            self.show_error("Введите позицию!")
    
    def do_clear(self):
        self.list.clear()
        self.update_display()
        self.show_info("Список очищен", "orange")
    
    def do_reverse(self):
        """STL: разворот списка"""
        if hasattr(self.list, 'reverse'):
            self.list.reverse()
            self.update_display()
            self.show_info("Список развёрнут (reverse)", "purple")
        else:
            self.show_error("Эта операция доступна только для STL-реализации")
    
    def do_sort(self):
        """STL: сортировка списка"""
        if hasattr(self.list, 'sort'):
            self.list.sort()
            self.update_display()
            self.show_info("Список отсортирован (sort)", "purple")
        else:
            self.show_error("Эта операция доступна только для STL-реализации")
    
    def do_calc(self):
        items = self.list.get_all()
        if not items:
            self.show_error("Список пуст!")
            return
        
        # Если есть методы sum/product (STL) — используем их
        if hasattr(self.list, 'sum') and hasattr(self.list, 'product'):
            sum_res = self.list.sum()
            prod_res = self.list.product()
        else:
            sum_res = sum(items)
            prod_res = 1
            for x in items:
                prod_res *= x
        
        calc_window = tk.Toplevel(self.root)
        calc_window.title("Вычисление")
        calc_window.geometry("300x250")
        
        style = ttk.Style(calc_window)
        style.theme_use('clam')
        style.configure('Blue.TButton', background='#4dc3ff', foreground='white')
        
        def insert_result(value, pos):
            success, msg = self.list.insert(value, pos)
            if success:
                self.update_display()
                calc_window.destroy()
                self.show_info(f"Результат {value} вставлен", "green")
            else:
                self.show_error(msg)
        
        def show_calc_window(op):
            if op == 'sum':
                res = sum_res
                op_name = "Сумма"
            else:
                res = prod_res
                op_name = "Произведение"
            
            for widget in calc_window.winfo_children():
                widget.destroy()
            
            tk.Label(calc_window, text=f"{op_name}: {res}", font=("Arial", 14, "bold")).pack(pady=10)
            tk.Label(calc_window, text="Куда вставить результат?").pack(pady=5)
            
            btn_frame = tk.Frame(calc_window)
            btn_frame.pack(pady=10)
            
            for text, pos in [("В начало", 0), ("В середину", self.list.size()//2), ("В конец", self.list.size())]:
                btn = ttk.Button(btn_frame, text=text, command=lambda p=pos: insert_result(res, p), style='Blue.TButton')
                btn.pack(side=tk.LEFT, padx=5)
        
        tk.Label(calc_window, text="Выберите операцию:", font=("Arial", 12)).pack(pady=10)
        ttk.Button(calc_window, text="Сумма", command=lambda: show_calc_window('sum'), style='Blue.TButton').pack(pady=5)
        ttk.Button(calc_window, text="Произведение", command=lambda: show_calc_window('mul'), style='Blue.TButton').pack(pady=5)
    
    def show_error(self, msg):
        messagebox.showerror("Ошибка", msg)
    
    def show_info(self, msg, color="black"):
        self.info_label.config(text=msg, fg=color)
        self.root.after(2000, lambda: self.info_label.config(text="Готов", fg="black"))
    
    def run(self):
        self.root.mainloop()


if __name__ == "__main__":
    app = ListApp()
    app.run()