import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import psycopg2
from docxtpl import DocxTemplate
import os
import datetime
from typing import Dict, List, Any, Tuple

class DatabaseConnection:
    def __init__(self, host, port, database, user, password):
        self.host = host
        self.port = port
        self.database = database
        self.user = user
        self.password = password
        self.connection = None
    
    def connect(self):
        try:
            self.connection = psycopg2.connect(
                host=self.host,
                port=self.port,
                database=self.database,
                user=self.user,
                password=self.password
            )
            return True, "✓ Подключение успешно установлено"
        except Exception as e:
            return False, f"✗ Не удалось подключиться к БД:\n{str(e)}"
    
    def execute_query(self, query: str, params: tuple = None) -> List[Dict]:
        if not self.connection:
            return []
        
        try:
            with self.connection.cursor() as cursor:
                cursor.execute(query, params if params else ())
                if cursor.description:
                    columns = [desc[0] for desc in cursor.description]
                    results = []
                    for row in cursor.fetchall():
                        results.append(dict(zip(columns, row)))
                    return results
                return []
        except Exception as e:
            messagebox.showerror("Ошибка запроса", f"Ошибка выполнения SQL запроса:\n{str(e)}\nЗапрос: {query}")
            return []
    
    def get_all_fio(self) -> List[str]:
        """Получает список всех ФИО из базы данных"""
        try:
            results = self.execute_query("""SELECT full_name FROM "Practice".practice_summary""")
            if results:
                return [row.get('full_name', '') for row in results if row.get('full_name')]
        except:
            pass
        
        return []
    
    def close(self):
        if self.connection:
            self.connection.close()

class DocumentGenerator:
    def __init__(self, db_conn: DatabaseConnection):
        self.db = db_conn
    
    def get_document_config(self, doc_type: str) -> Dict:
        """Возвращает конфигурацию документа: путь к шаблону и SQL запросы"""
        
        base_dir = os.path.dirname(os.path.abspath(__file__))
        
        configs = {
            "Договор": {
                "template_name": "Договор.docx",
                "queries": {
                    "название_организации": """SELECT organization_name FROM "Practice".practice_summary WHERE full_name=%s""",
                    "должность_отв_организации": """SELECT org_responsible_position FROM "Practice".practice_summary WHERE full_name=%s""",
                    "ФИО_отв_организации": """SELECT org_responsible_name FROM "Practice".practice_summary WHERE full_name=%s""",
                }
            },
            "Приложение 1": {
                "template_name": "Приложение1.docx",
                "queries": {
                    "наименование_модуля": """SELECT module_name FROM "Practice".practice_summary WHERE full_name=%s""",
                    "день_начала_ПП": """SELECT practice_start_day FROM "Practice".practice_summary WHERE full_name=%s""",
                    "месяц_начала_ПП": """SELECT practice_start_month FROM "Practice".practice_summary WHERE full_name=%s""",
                    "год_начала_ПП": """SELECT practice_start_year FROM "Practice".practice_summary WHERE full_name=%s""",
                    "день_конца_ПП": """SELECT practice_end_day FROM "Practice".practice_summary WHERE full_name=%s""",
                    "месяц_конца_ПП": """SELECT practice_end_month FROM "Practice".practice_summary WHERE full_name=%s""",
                    "год_конца_ПП": """SELECT practice_end_year FROM "Practice".practice_summary WHERE full_name=%s""",
                    "код_специальности": """SELECT specialty_code FROM "Practice".practice_summary WHERE full_name=%s""",
                    "наименование_специальности": """SELECT specialty_name FROM "Practice".practice_summary WHERE full_name=%s""",
                    "количество_часов_ПП": """SELECT practice_hours FROM "Practice".practice_summary WHERE full_name=%s""",
                    "ФИО_преподавателя": """SELECT teacher_name FROM "Practice".practice_summary WHERE full_name=%s""",
                    "тел_преподаваттеля": """SELECT teacher_phone FROM "Practice".practice_summary WHERE full_name=%s""",
                    "ФИО_отв_организации": """SELECT org_responsible_name FROM "Practice".practice_summary WHERE full_name=%s""",
                    "должность_отв_организации": """SELECT org_responsible_position FROM "Practice".practice_summary WHERE full_name=%s""",
                    "тел_отв_организации": """SELECT org_responsible_phone FROM "Practice".practice_summary WHERE full_name=%s""",
                    "инициалы_отв_организации": """SELECT org_responsible_initials FROM "Practice".practice_summary WHERE full_name=%s""",
                }
            },
            "Приложение 2": {
                "template_name": "Приложение2.docx",
                "queries": {
                    "адрес_организации": """SELECT organization_address FROM "Practice".practice_summary WHERE full_name=%s""",
                    "день_начала_ПП": """SELECT practice_start_day FROM "Practice".practice_summary WHERE full_name=%s""",
                    "месяц_начала_ПП": """SELECT practice_start_month FROM "Practice".practice_summary WHERE full_name=%s""",
                    "год_начала_ПП": """SELECT practice_start_year FROM "Practice".practice_summary WHERE full_name=%s""",
                    "день_конца_ПП": """SELECT practice_end_day FROM "Practice".practice_summary WHERE full_name=%s""",
                    "месяц_конца_ПП": """SELECT practice_end_month FROM "Practice".practice_summary WHERE full_name=%s""",
                    "год_конца_ПП": """SELECT practice_end_year FROM "Practice".practice_summary WHERE full_name=%s""",
                    "код_специальности": """SELECT specialty_code FROM "Practice".practice_summary WHERE full_name=%s""",
                    "наименование_специальности": """SELECT specialty_name FROM "Practice".practice_summary WHERE full_name=%s""",
                    "инициалы_отв_организации": """SELECT org_responsible_initials FROM "Practice".practice_summary WHERE full_name=%s""",
                }
            }
        }
        
        config = configs.get(doc_type, {"template_name": "", "queries": {}})
        config["template_path"] = os.path.join(base_dir, config["template_name"])
        return config
    
    def generate_document(self, doc_type: str, fio: str, output_dir: str) -> Tuple[bool, str]:
        """Генерирует документ для конкретного ФИО"""
        try:
            config = self.get_document_config(doc_type)
            template_path = config["template_path"]
            queries = config["queries"]
            
            if not os.path.exists(template_path):
                return False, f"Шаблон не найден: {template_path}"
            
            doc = DocxTemplate(template_path)
            
            context = {}
            for variable_name, query in queries.items():
                results = self.db.execute_query(query, (fio,))
                
                if results and len(results) > 0:
                    row = results[0]
                    for key, value in row.items():
                        context[key] = "" if value is None else str(value)
                else:
                    context[variable_name] = ""
            
            context["FIO"] = fio
            
            doc.render(context)
            
            safe_fio = "".join(c for c in fio if c.isalnum() or c in (' ', '-', '_')).strip()
            safe_fio = safe_fio.replace(' ', '_')
            timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"{doc_type}_{safe_fio}_{timestamp}.docx"
            output_path = os.path.join(output_dir, filename)
            
            doc.save(output_path)
            
            return True, output_path
            
        except Exception as e:
            return False, f"Ошибка при генерации документа:\n{str(e)}"
    
    def generate_documents_for_all(self, doc_type: str, output_dir: str) -> List[Tuple[str, bool, str]]:
        """Генерирует документы для всех ФИО"""
        all_fio = self.db.get_all_fio()
        
        if not all_fio:
            messagebox.showwarning("Нет данных", "Не найдены ФИО в базе данных")
            return []
        
        results = []
        
        for fio in all_fio:
            success, message = self.generate_document(doc_type, fio, output_dir)
            results.append((fio, success, message))
        
        return results

class ApplicationGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Генератор документов для практики")
        self.root.geometry("700x600")
        
        # Настройка стилей
        self.setup_styles()
        
        # Переменные
        self.db_connection = None
        self.document_generator = None
        self.fio_list = []
        
        # Создаем интерфейс
        self.create_widgets()
        
        # Центрирование окна
        self.center_window()
    
    def setup_styles(self):
        """Настройка пользовательских стилей"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Цвета
        self.PRIMARY_COLOR = "#2c3e50"
        self.SECONDARY_COLOR = "#3498db"
        self.SUCCESS_COLOR = "#27ae60"
        self.WARNING_COLOR = "#f39c12"
        self.DANGER_COLOR = "#e74c3c"
        self.LIGHT_BG = "#ecf0f1"
        self.DARK_BG = "#34495e"
        
        # Настройка стилей
        style.configure("Primary.TButton", 
                       background=self.SECONDARY_COLOR,
                       foreground="white",
                       font=("Segoe UI", 10, "bold"),
                       padding=10)
        
        style.configure("Success.TButton",
                       background=self.SUCCESS_COLOR,
                       foreground="white",
                       font=("Segoe UI", 10, "bold"),
                       padding=10)
        
        style.configure("Title.TLabel",
                       font=("Segoe UI", 16, "bold"),
                       foreground=self.PRIMARY_COLOR)
        
        style.configure("Subtitle.TLabel",
                       font=("Segoe UI", 11, "bold"),
                       foreground=self.DARK_BG)
        
        style.configure("Section.TFrame",
                       background="white",
                       relief="solid",
                       borderwidth=1)
        
        style.configure("Status.TLabel",
                       font=("Segoe UI", 10))
    
    def center_window(self):
        """Центрирование окна на экране"""
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')
    
    def create_widgets(self):
        # Основной контейнер с прокруткой
        main_container = ttk.Frame(self.root)
        main_container.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Заголовок
        header_frame = ttk.Frame(main_container)
        header_frame.pack(fill="x", pady=(0, 20))
        
        ttk.Label(header_frame, text="📄 Генератор документов", 
                 style="Title.TLabel").pack(side="left")
        
        ttk.Label(header_frame, text="для учебной практики",
                 font=("Segoe UI", 14),
                 foreground="#7f8c8d").pack(side="left", padx=(10, 0))
        
        # Фрейм подключения к БД
        self.create_db_section(main_container)
        
        # Фрейм выбора документа
        self.create_doc_section(main_container)
        
        # Фрейм выбора студента
        self.create_student_section(main_container)
        
        # Кнопки действий
        self.create_action_buttons(main_container)
        
        # Статус бар
        self.create_status_bar(main_container)
        
        # Информационная панель
        self.create_info_panel(main_container)
    
    def create_db_section(self, parent):
        section_frame = ttk.LabelFrame(parent, text="🔌 Подключение к базе данных", 
                                      padding="15", style="Section.TFrame")
        section_frame.pack(fill="x", pady=(0, 15))
        
        # Сетка для полей ввода
        grid_frame = ttk.Frame(section_frame)
        grid_frame.pack(fill="x")
        
        labels = ["Хост:", "Порт:", "База данных:", "Пользователь:", "Пароль:"]
        entries = []
        
        default_values = ["localhost", "5432", "your_database", "your_user", ""]
        
        for i, (label, default) in enumerate(zip(labels, default_values)):
            row = i // 2
            col = (i % 2) * 2
            
            ttk.Label(grid_frame, text=label).grid(row=row, column=col, 
                                                   sticky="w", padx=(0, 5), pady=5)
            
            entry = ttk.Entry(grid_frame, width=25)
            entry.insert(0, default)
            if label == "Пароль:":
                entry.configure(show="•")
            entry.grid(row=row, column=col+1, padx=(0, 15 if col == 0 else 0), pady=5)
            entries.append(entry)
        
        self.host_entry, self.port_entry, self.db_entry, self.user_entry, self.password_entry = entries
        
        # Кнопка подключения
        self.connect_button = ttk.Button(section_frame, text="Подключиться к БД", 
                                        style="Primary.TButton",
                                        command=self.connect_db)
        self.connect_button.pack(pady=(10, 0))
    
    def create_doc_section(self, parent):
        section_frame = ttk.LabelFrame(parent, text="📄 Выбор документа", 
                                      padding="15", style="Section.TFrame")
        section_frame.pack(fill="x", pady=(0, 15))
        
        ttk.Label(section_frame, text="Тип документа:", 
                 style="Subtitle.TLabel").pack(anchor="w", pady=(0, 10))
        
        # Иконки для типов документов
        doc_types = [
            ("📝 Договор", "Договор"),
            ("📋 Приложение 1", "Приложение 1"),
            ("📑 Приложение 2", "Приложение 2")
        ]
        
        # Создаем красивые радиокнопки
        self.doc_var = tk.StringVar()
        
        for display_text, value in doc_types:
            radio = tk.Radiobutton(
                section_frame,
                text=display_text,
                variable=self.doc_var,
                value=value,
                font=("Segoe UI", 10),
                bg="white",
                activebackground="white",
                selectcolor="#e8f4f8",
                indicatoron=1,
                padx=10,
                pady=5
            )
            radio.pack(anchor="w", padx=10, pady=2)
        
        self.doc_var.set("Договор")
    
    def create_student_section(self, parent):
        section_frame = ttk.LabelFrame(parent, text="👨‍🎓 Выбор студента", 
                                      padding="15", style="Section.TFrame")
        section_frame.pack(fill="x", pady=(0, 15))
        
        # Чекбокс "Для всех"
        self.for_all_var = tk.BooleanVar()
        for_all_check = tk.Checkbutton(
            section_frame,
            text="Создать документы для всех студентов",
            variable=self.for_all_var,
            font=("Segoe UI", 10),
            bg="white",
            activebackground="white",
            command=self.on_for_all_toggle
        )
        for_all_check.pack(anchor="w", pady=(0, 15))
        
        # Поле выбора конкретного студента
        student_frame = ttk.Frame(section_frame)
        student_frame.pack(fill="x")
        
        ttk.Label(student_frame, text="Выбрать студента:").pack(side="left", padx=(0, 10))
        
        self.fio_var = tk.StringVar()
        self.fio_combo = ttk.Combobox(student_frame, textvariable=self.fio_var,
                                     state="readonly", width=35, height=20)
        self.fio_combo.pack(side="left", fill="x", expand=True)
        self.fio_combo.configure(state="disabled")
        
        # Кнопка обновления списка
        self.refresh_button = ttk.Button(student_frame, text="🔄",
                                        width=3, command=self.refresh_fio_list,
                                        state="disabled")
        self.refresh_button.pack(side="left", padx=(10, 0))
    
    def create_action_buttons(self, parent):
        button_frame = ttk.Frame(parent)
        button_frame.pack(fill="x", pady=20)
        
        self.generate_button = ttk.Button(button_frame, text="🎯 Создать документ", 
                                         style="Success.TButton",
                                         command=self.generate_document, 
                                         state="disabled")
        self.generate_button.pack(side="left", padx=(0, 10))
        
        ttk.Button(button_frame, text="❌ Выход",
                  command=self.root.quit).pack(side="right")
    
    def create_status_bar(self, parent):
        status_frame = ttk.Frame(parent)
        status_frame.pack(fill="x", pady=(0, 15))
        
        self.status_label = ttk.Label(status_frame, text="⚠️ Подключитесь к базе данных", 
                                     style="Status.TLabel",
                                     foreground=self.WARNING_COLOR,
                                     font=("Segoe UI", 10, "bold"))
        self.status_label.pack(side="left")
        
        # Индикатор подключения
        self.connection_indicator = tk.Canvas(status_frame, width=20, height=20, 
                                             bg=self.LIGHT_BG, highlightthickness=0)
        self.connection_indicator.pack(side="right")
        self.draw_indicator(False)
    
    def create_info_panel(self, parent):
        info_frame = ttk.LabelFrame(parent, text="ℹ️ Информация", padding="10")
        info_frame.pack(fill="x")
        
        info_text = """Для работы программы необходимо:
1. Установить соединение с базой данных PostgreSQL
2. Выбрать тип документа для генерации
3. Выбрать студентов (одного или всех)
4. Нажать "Создать документ" и выбрать папку для сохранения

Шаблоны документов должны находиться в папке с программой."""
        
        ttk.Label(info_frame, text=info_text, 
                 wraplength=650,
                 justify="left",
                 font=("Segoe UI", 9)).pack(anchor="w")
    
    def draw_indicator(self, connected):
        """Рисует индикатор статуса подключения"""
        self.connection_indicator.delete("all")
        
        if connected:
            color = self.SUCCESS_COLOR
            text = "✓"
        else:
            color = self.DANGER_COLOR
            text = "✗"
        
        self.connection_indicator.create_oval(2, 2, 18, 18, fill=color, outline="")
        self.connection_indicator.create_text(10, 10, text=text, 
                                            fill="white", font=("Arial", 10, "bold"))
    
    def connect_db(self):
        """Подключение к базе данных"""
        host = self.host_entry.get()
        port = self.port_entry.get()
        database = self.db_entry.get()
        user = self.user_entry.get()
        password = self.password_entry.get()
        
        if not all([host, port, database, user]):
            messagebox.showerror("Ошибка", "Заполните все поля для подключения")
            return
        
        self.connect_button.config(state="disabled", text="Подключение...")
        self.status_label.config(text="🔄 Подключение к базе данных...", 
                               foreground=self.SECONDARY_COLOR)
        self.root.update()
        
        self.db_connection = DatabaseConnection(host, port, database, user, password)
        success, message = self.db_connection.connect()
        
        self.connect_button.config(state="normal", text="Подключиться к БД")
        
        if success:
            self.document_generator = DocumentGenerator(self.db_connection)
            self.status_label.config(text=f"✓ {message}", foreground=self.SUCCESS_COLOR)
            self.draw_indicator(True)
            
            # Активируем элементы
            self.refresh_button.configure(state="normal")
            self.generate_button.configure(state="normal")
            self.fio_combo.configure(state="readonly")
            
            # Загружаем список ФИО
            self.refresh_fio_list()
            
        else:
            self.status_label.config(text=f"✗ {message}", foreground=self.DANGER_COLOR)
            self.draw_indicator(False)
            messagebox.showerror("Ошибка подключения", message)
    
    def refresh_fio_list(self):
        """Обновление списка ФИО"""
        if self.db_connection:
            self.refresh_button.config(state="disabled", text="🔄")
            self.status_label.config(text="🔄 Загрузка списка студентов...", 
                                   foreground=self.SECONDARY_COLOR)
            self.root.update()
            
            self.fio_list = self.db_connection.get_all_fio()
            self.refresh_button.config(state="normal", text="🔄")
            
            if self.fio_list:
                self.fio_combo.configure(values=self.fio_list)
                if self.fio_list:
                    self.fio_combo.set(self.fio_list[0])
                self.status_label.config(text=f"✓ Загружено {len(self.fio_list)} студентов", 
                                       foreground=self.SUCCESS_COLOR)
            else:
                self.fio_combo.configure(values=[])
                self.status_label.config(text="⚠️ Не найдены студенты в базе данных", 
                                       foreground=self.WARNING_COLOR)
    
    def on_for_all_toggle(self):
        """Обработка переключения чекбокса 'Для всех'"""
        if self.for_all_var.get():
            self.fio_combo.configure(state="disabled")
            self.refresh_button.configure(state="disabled")
        else:
            self.fio_combo.configure(state="readonly")
            self.refresh_button.configure(state="normal")
    
    def generate_document(self):
        """Генерация документа"""
        doc_type = self.doc_var.get()
        
        if not doc_type:
            messagebox.showerror("Ошибка", "Выберите тип документа")
            return
        
        if not self.db_connection or not self.document_generator:
            messagebox.showerror("Ошибка", "Сначала подключитесь к базе данных")
            return
        
        output_dir = filedialog.askdirectory(title="Выберите папку для сохранения документов")
        if not output_dir:
            return
        
        generate_for_all = self.for_all_var.get()
        
        if generate_for_all:
            self.status_label.config(text="🔄 Генерация документов для всех студентов...", 
                                   foreground=self.SECONDARY_COLOR)
            self.generate_button.config(state="disabled", text="Генерация...")
            self.root.update()
            
            results = self.document_generator.generate_documents_for_all(doc_type, output_dir)
            
            success_count = sum(1 for _, success, _ in results if success)
            total_count = len(results)
            
            self.generate_button.config(state="normal", text="🎯 Создать документ")
            
            if total_count > 0:
                if success_count == total_count:
                    self.status_label.config(text=f"✓ Успешно создано {success_count} документов", 
                                           foreground=self.SUCCESS_COLOR)
                    messagebox.showinfo("Успех", f"✅ Успешно создано {success_count} документов\n\nСохранено в папку:\n{output_dir}")
                else:
                    self.status_label.config(text=f"⚠️ Создано {success_count} из {total_count} документов", 
                                           foreground=self.WARNING_COLOR)
                    messagebox.showwarning("Результат", f"Создано {success_count} из {total_count} документов\n\nПапка: {output_dir}")
            else:
                self.status_label.config(text="⚠️ Нет данных для генерации", 
                                       foreground=self.WARNING_COLOR)
        
        else:
            selected_fio = self.fio_var.get()
            if not selected_fio:
                messagebox.showerror("Ошибка", "Выберите студента из списка")
                return
            
            self.status_label.config(text=f"🔄 Генерация документа для {selected_fio}...", 
                                   foreground=self.SECONDARY_COLOR)
            self.generate_button.config(state="disabled", text="Генерация...")
            self.root.update()
            
            success, message = self.document_generator.generate_document(doc_type, selected_fio, output_dir)
            
            self.generate_button.config(state="normal", text="🎯 Создать документ")
            
            if success:
                self.status_label.config(text="✓ Документ успешно создан", foreground=self.SUCCESS_COLOR)
                messagebox.showinfo("Успех", f"✅ Документ успешно создан!\n\nФайл: {message}\n\nПапка: {output_dir}")
            else:
                self.status_label.config(text="✗ Ошибка создания документа", 
                                       foreground=self.DANGER_COLOR)
                messagebox.showerror("Ошибка", message)

def main():
    root = tk.Tk()
    app = ApplicationGUI(root)
    
    try:
        root.mainloop()
    finally:
        if app.db_connection:
            app.db_connection.close()

if __name__ == "__main__":
    print("Запуск генератора документов...")
    main()