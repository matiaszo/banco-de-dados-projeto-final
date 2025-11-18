import tkinter as tk
from tkinter import ttk, messagebox
import sys
import os

# Add src to path for imports
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from database_manager import DatabaseManager

class FitDataApp:
    def __init__(self, root):
        self.root = root
        self.root.title("FITDATA - Sistema de Gerenciamento de Academia")
        self.root.geometry("1200x800")
        
        # Initialize database manager
        try:
            self.db_manager = DatabaseManager()
        except Exception as e:
            messagebox.showerror("Erro de Conexão", f"Não foi possível conectar ao banco de dados: {str(e)}")
            self.root.destroy()
            return
        
        self.create_widgets()
        
    def create_widgets(self):
        # Main frame
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(1, weight=1)
        
        # Title
        title_label = ttk.Label(main_frame, text="FITDATA", font=("Arial", 24, "bold"))
        title_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))
        
        # Left panel for buttons
        button_frame = ttk.LabelFrame(main_frame, text="Operações", padding="10")
        button_frame.grid(row=1, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), padx=(0, 10))
        
        # Right panel for results
        self.result_frame = ttk.LabelFrame(main_frame, text="Resultados", padding="10")
        self.result_frame.grid(row=1, column=1, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Buttons for different operations
        self.create_buttons(button_frame)
        
        # Result area
        self.create_result_area()
        
    def create_buttons(self, parent):
        # Aggregation Queries Section
        agg_label = ttk.Label(parent, text="Consultas com Agregação", font=("Arial", 12, "bold"))
        agg_label.grid(row=0, column=0, sticky=tk.W, pady=(0, 10))
        
        ttk.Button(parent, text="Alunos por Professor", 
                  command=self.show_students_per_professor).grid(row=1, column=0, sticky=(tk.W, tk.E), pady=2)
        
        ttk.Button(parent, text="Média de Carga dos Treinos", 
                  command=self.show_workout_avg_load).grid(row=2, column=0, sticky=(tk.W, tk.E), pady=2)
        
        ttk.Button(parent, text="Status dos Equipamentos", 
                  command=self.show_equipment_status).grid(row=3, column=0, sticky=(tk.W, tk.E), pady=2)
        
        # Separator
        ttk.Separator(parent, orient='horizontal').grid(row=4, column=0, sticky=(tk.W, tk.E), pady=15)
        
        # Join Queries Section
        join_label = ttk.Label(parent, text="Consultas com JOIN", font=("Arial", 12, "bold"))
        join_label.grid(row=5, column=0, sticky=tk.W, pady=(0, 10))
        
        ttk.Button(parent, text="Aluno-Treino-Professor", 
                  command=self.show_student_workout_professor).grid(row=6, column=0, sticky=(tk.W, tk.E), pady=2)
        
        ttk.Button(parent, text="Treino-Exercício-Equipamento", 
                  command=self.show_workout_exercise_equipment).grid(row=7, column=0, sticky=(tk.W, tk.E), pady=2)
        
        ttk.Button(parent, text="Contagem Alunos por Professor", 
                  command=self.show_student_count_per_professor).grid(row=8, column=0, sticky=(tk.W, tk.E), pady=2)
        
        # Separator
        ttk.Separator(parent, orient='horizontal').grid(row=9, column=0, sticky=(tk.W, tk.E), pady=15)
        
        # Special Operations Section
        special_label = ttk.Label(parent, text="Operações Especiais", font=("Arial", 12, "bold"))
        special_label.grid(row=10, column=0, sticky=tk.W, pady=(0, 10))
        
        # Stored Procedure
        sp_frame = ttk.Frame(parent)
        sp_frame.grid(row=11, column=0, sticky=(tk.W, tk.E), pady=2)
        
        ttk.Label(sp_frame, text="ID do Aluno:").grid(row=0, column=0, sticky=tk.W)
        self.student_id_entry = ttk.Entry(sp_frame, width=10)
        self.student_id_entry.grid(row=0, column=1, padx=(5, 0))
        
        ttk.Button(parent, text="Buscar Treinos do Aluno (SP)", 
                  command=self.show_student_workouts_sp).grid(row=12, column=0, sticky=(tk.W, tk.E), pady=2)
        
        # Trigger Test
        ttk.Button(parent, text="Testar Trigger (Auditoria)", 
                  command=self.test_trigger).grid(row=13, column=0, sticky=(tk.W, tk.E), pady=2)
        
        # Separator
        ttk.Separator(parent, orient='horizontal').grid(row=14, column=0, sticky=(tk.W, tk.E), pady=15)
        
        # Database Operations
        db_label = ttk.Label(parent, text="Base de Dados", font=("Arial", 12, "bold"))
        db_label.grid(row=15, column=0, sticky=tk.W, pady=(0, 10))
        
        ttk.Button(parent, text="Inicializar BD", 
                  command=self.initialize_database).grid(row=16, column=0, sticky=(tk.W, tk.E), pady=2)
        
        ttk.Button(parent, text="Mostrar Tabelas", 
                  command=self.show_all_tables).grid(row=17, column=0, sticky=(tk.W, tk.E), pady=2)
        
        # Separator - MOVED THIS TO THE CORRECT PLACE
        ttk.Separator(parent, orient='horizontal').grid(row=18, column=0, sticky=(tk.W, tk.E), pady=15)
        
        # Advanced Database Operations - MOVED THIS TO THE CORRECT PLACE
        advanced_label = ttk.Label(parent, text="Operações Avançadas", font=("Arial", 12, "bold"))
        advanced_label.grid(row=19, column=0, sticky=tk.W, pady=(0, 10))
        
        ttk.Button(parent, text="Limpar Todos os Dados", 
                  command=self.clean_all_data).grid(row=20, column=0, sticky=(tk.W, tk.E), pady=2)
        
        ttk.Button(parent, text="Fazer Backup", 
                  command=self.backup_data).grid(row=21, column=0, sticky=(tk.W, tk.E), pady=2)
        
        ttk.Button(parent, text="Restaurar Backup", 
                  command=self.restore_backup).grid(row=22, column=0, sticky=(tk.W, tk.E), pady=2)
        
        ttk.Button(parent, text="Reset Completo", 
                  command=self.reset_database).grid(row=23, column=0, sticky=(tk.W, tk.E), pady=2)
        
        ttk.Button(parent, text="Destruir BD", 
                  command=self.teardown_database).grid(row=24, column=0, sticky=(tk.W, tk.E), pady=2)
        
        # Configure button frame column
        parent.columnconfigure(0, weight=1)
        
    def create_result_area(self):
        # Create notebook for tabbed results
        self.notebook = ttk.Notebook(self.result_frame)
        self.notebook.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure result frame
        self.result_frame.columnconfigure(0, weight=1)
        self.result_frame.rowconfigure(0, weight=1)
        
        # Welcome tab
        welcome_frame = ttk.Frame(self.notebook)
        self.notebook.add(welcome_frame, text="Bem-vindo")
        
        welcome_text = """
        Bem-vindo ao Sistema FITDATA!
        
        Este sistema permite gerenciar:
        • Professores e Alunos
        • Treinos e Exercícios
        • Equipamentos da academia
        
        Use os botões à esquerda para executar consultas.
        """
        
        welcome_label = ttk.Label(welcome_frame, text=welcome_text, justify=tk.LEFT, font=("Arial", 11))
        welcome_label.grid(row=0, column=0, padx=20, pady=20, sticky=tk.W)
    
    # Query Methods
    def show_students_per_professor(self):
        try:
            results = self.db_manager.get_students_per_professor()
            self.display_results("Alunos por Professor", results, 
                               ["Professor", "Total de Alunos"])
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao executar consulta: {str(e)}")
    
    def show_workout_avg_load(self):
        try:
            results = self.db_manager.get_workout_avg_load()
            self.display_results("Média de Carga dos Treinos", results, 
                               ["Nome do Treino", "Média de Carga"])
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao executar consulta: {str(e)}")
    
    def show_equipment_status(self):
        try:
            results = self.db_manager.get_equipment_status()
            self.display_results("Status dos Equipamentos", results, 
                               ["Status", "Total de Equipamentos"])
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao executar consulta: {str(e)}")
    
    def show_student_workout_professor(self):
        try:
            results = self.db_manager.get_student_workout_professor()
            self.display_results("Aluno-Treino-Professor", results, 
                               ["Aluno", "Treino", "Professor"])
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao executar consulta: {str(e)}")
    
    def show_workout_exercise_equipment(self):
        try:
            results = self.db_manager.get_workout_exercise_equipment()
            self.display_results("Treino-Exercício-Equipamento", results, 
                               ["Treino", "Exercício", "Equipamento"])
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao executar consulta: {str(e)}")
    
    def show_student_count_per_professor(self):
        try:
            results = self.db_manager.get_student_count_per_professor()
            self.display_results("Contagem de Alunos por Professor", results, 
                               ["Professor", "Total de Alunos"])
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao executar consulta: {str(e)}")
    
    def show_student_workouts_sp(self):
        try:
            student_id = self.student_id_entry.get().strip()
            if not student_id:
                messagebox.showwarning("Aviso", "Por favor, insira um ID de aluno válido.")
                return
            
            results = self.db_manager.call_student_workouts_sp(int(student_id))
            self.display_results(f"Treinos do Aluno (ID: {student_id})", results, 
                               ["Aluno", "Treino", "Professor", "Data Início", "Data Fim"])
        except ValueError:
            messagebox.showerror("Erro", "ID do aluno deve ser um número inteiro.")
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao executar stored procedure: {str(e)}")
    
    def test_trigger(self):
        try:
            # Show trigger test window
            self.show_trigger_window()
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao testar trigger: {str(e)}")
    
    def initialize_database(self):
        try:
            result = messagebox.askyesno("Confirmar", 
                                       "Isso irá recriar todo o banco de dados. Continuar?")
            if result:
                self.db_manager.initialize_database()
                messagebox.showinfo("Sucesso", "Banco de dados inicializado com sucesso!")
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao inicializar banco: {str(e)}")
    
    def show_all_tables(self):
        try:
            # Create a new window to show all tables
            self.show_tables_window()
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao mostrar tabelas: {str(e)}")
    
    def display_results(self, title, results, columns):
        # Create new tab for results
        result_tab = ttk.Frame(self.notebook)
        self.notebook.add(result_tab, text=title)
        self.notebook.select(result_tab)
        
        # Create treeview for results
        tree_frame = ttk.Frame(result_tab)
        tree_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), padx=5, pady=5)
        
        # Configure grid
        result_tab.columnconfigure(0, weight=1)
        result_tab.rowconfigure(0, weight=1)
        tree_frame.columnconfigure(0, weight=1)
        tree_frame.rowconfigure(0, weight=1)
        
        # Create treeview with scrollbars
        tree = ttk.Treeview(tree_frame, columns=columns, show='headings')
        
        # Configure columns
        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, width=150)
        
        # Add scrollbars
        v_scrollbar = ttk.Scrollbar(tree_frame, orient="vertical", command=tree.yview)
        h_scrollbar = ttk.Scrollbar(tree_frame, orient="horizontal", command=tree.xview)
        tree.configure(yscrollcommand=v_scrollbar.set, xscrollcommand=h_scrollbar.set)
        
        # Grid everything
        tree.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        v_scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        h_scrollbar.grid(row=1, column=0, sticky=(tk.W, tk.E))
        
        # Insert data
        for row in results:
            tree.insert('', tk.END, values=row)
        
        # Add close button
        close_btn = ttk.Button(result_tab, text="Fechar Aba", 
                              command=lambda: self.notebook.forget(result_tab))
        close_btn.grid(row=1, column=0, pady=5)
    
    def show_trigger_window(self):
        # Create trigger test window
        trigger_window = tk.Toplevel(self.root)
        trigger_window.title("Teste de Trigger - Auditoria")
        trigger_window.geometry("600x400")
        
        # Trigger operations frame
        ops_frame = ttk.LabelFrame(trigger_window, text="Operações de Teste", padding="10")
        ops_frame.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E), padx=10, pady=5)
        
        # Test data entry
        ttk.Label(ops_frame, text="Nome:").grid(row=0, column=0, sticky=tk.W)
        name_entry = ttk.Entry(ops_frame, width=20)
        name_entry.grid(row=0, column=1, padx=5)
        
        ttk.Label(ops_frame, text="Email:").grid(row=0, column=2, sticky=tk.W, padx=(10, 0))
        email_entry = ttk.Entry(ops_frame, width=20)
        email_entry.grid(row=0, column=3, padx=5)
        
        # Buttons
        ttk.Button(ops_frame, text="Inserir Aluno", 
                  command=lambda: self.trigger_insert(name_entry.get(), email_entry.get(), audit_tree)).grid(row=1, column=0, pady=10)
        
        ttk.Button(ops_frame, text="Atualizar Último", 
                  command=lambda: self.trigger_update(audit_tree)).grid(row=1, column=1, pady=10)
        
        ttk.Button(ops_frame, text="Deletar Último", 
                  command=lambda: self.trigger_delete(audit_tree)).grid(row=1, column=2, pady=10)
        
        # Audit results frame
        audit_frame = ttk.LabelFrame(trigger_window, text="Log de Auditoria", padding="10")
        audit_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), padx=10, pady=5)
        
        # Configure window grid
        trigger_window.columnconfigure(0, weight=1)
        trigger_window.rowconfigure(1, weight=1)
        audit_frame.columnconfigure(0, weight=1)
        audit_frame.rowconfigure(0, weight=1)
        
        # Audit log treeview
        columns = ["ID", "Operação", "Data/Hora", "ID Aluno", "Nome", "Descrição"]
        audit_tree = ttk.Treeview(audit_frame, columns=columns, show='headings')
        
        for col in columns:
            audit_tree.heading(col, text=col)
            audit_tree.column(col, width=100)
        
        # Scrollbar for audit tree
        audit_scroll = ttk.Scrollbar(audit_frame, orient="vertical", command=audit_tree.yview)
        audit_tree.configure(yscrollcommand=audit_scroll.set)
        
        audit_tree.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        audit_scroll.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        # Refresh button
        ttk.Button(audit_frame, text="Atualizar Log", 
                  command=lambda: self.refresh_audit_log(audit_tree)).grid(row=1, column=0, pady=5)
        
        # Load initial audit log
        self.refresh_audit_log(audit_tree)
    
    def trigger_insert(self, name, email, audit_tree):
        if not name or not email:
            messagebox.showwarning("Aviso", "Por favor, preencha nome e email.")
            return
        
        try:
            self.db_manager.test_trigger_insert(name, email)
            self.refresh_audit_log(audit_tree)
            messagebox.showinfo("Sucesso", "Aluno inserido com sucesso!")
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao inserir aluno: {str(e)}")
    
    def trigger_update(self, audit_tree):
        try:
            self.db_manager.test_trigger_update()
            self.refresh_audit_log(audit_tree)
            messagebox.showinfo("Sucesso", "Último aluno atualizado!")
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao atualizar aluno: {str(e)}")
    
    def trigger_delete(self, audit_tree):
        try:
            self.db_manager.test_trigger_delete()
            self.refresh_audit_log(audit_tree)
            messagebox.showinfo("Sucesso", "Último aluno deletado!")
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao deletar aluno: {str(e)}")
    
    def refresh_audit_log(self, tree):
        try:
            # Clear existing items
            for item in tree.get_children():
                tree.delete(item)
            
            # Get audit log
            results = self.db_manager.get_audit_log()
            
            # Insert new data
            for row in results:
                tree.insert('', tk.END, values=row)
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao atualizar log: {str(e)}")
    
    def show_tables_window(self):
        # Create tables window
        tables_window = tk.Toplevel(self.root)
        tables_window.title("Visualizar Tabelas")
        tables_window.geometry("800x600")
        
        # Create notebook for tables
        tables_notebook = ttk.Notebook(tables_window)
        tables_notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Get all table data
        tables_data = self.db_manager.get_all_tables_data()
        
        for table_name, data in tables_data.items():
            if data:  # Only show tables with data
                # Create tab for each table
                table_frame = ttk.Frame(tables_notebook)
                tables_notebook.add(table_frame, text=table_name)
                
                # Get columns from first row keys
                columns = list(data[0].keys()) if data else []
                
                # Create treeview
                tree = ttk.Treeview(table_frame, columns=columns, show='headings')
                
                # Configure columns
                for col in columns:
                    tree.heading(col, text=col)
                    tree.column(col, width=120)
                
                # Add scrollbars
                v_scroll = ttk.Scrollbar(table_frame, orient="vertical", command=tree.yview)
                h_scroll = ttk.Scrollbar(table_frame, orient="horizontal", command=tree.xview)
                tree.configure(yscrollcommand=v_scroll.set, xscrollcommand=h_scroll.set)
                
                # Pack everything
                tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
                v_scroll.pack(side=tk.RIGHT, fill=tk.Y)
                h_scroll.pack(side=tk.BOTTOM, fill=tk.X)
                
                # Insert data
                for row in data:
                    values = [str(row.get(col, '')) for col in columns]
                    tree.insert('', tk.END, values=values)

    # Advanced Database Operations Methods
    def clean_all_data(self):
        try:
            result = messagebox.askyesno("Confirmar", 
                                       "Isso irá apagar TODOS os dados. Continuar?")
            if result:
                self.db_manager.clean_all_data()
                messagebox.showinfo("Sucesso", "Dados limpos com sucesso!")
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao limpar dados: {str(e)}")

    def backup_data(self):
        try:
            self.db_manager.backup_current_data()
            messagebox.showinfo("Sucesso", "Backup criado com sucesso!")
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao criar backup: {str(e)}")

    def restore_backup(self):
        try:
            result = messagebox.askyesno("Confirmar", 
                                       "Isso irá restaurar dados do backup. Continuar?")
            if result:
                self.db_manager.restore_from_backup()
                messagebox.showinfo("Sucesso", "Dados restaurados do backup!")
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao restaurar backup: {str(e)}")

    def reset_database(self):
        try:
            result = messagebox.askyesno("Confirmar", 
                                       "Isso irá resetar completamente o banco. Continuar?")
            if result:
                self.db_manager.reset_database()
                messagebox.showinfo("Sucesso", "Banco resetado com sucesso!")
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao resetar banco: {str(e)}")

    def teardown_database(self):
        try:
            result = messagebox.askyesno("PERIGO", 
                                       "ISSO IRÁ DESTRUIR TODO O BANCO DE DADOS!\n\n" +
                                       "Esta operação é IRREVERSÍVEL!\n\n" +
                                       "Tem certeza absoluta?")
            if result:
                # Double confirmation
                result2 = messagebox.askyesno("ÚLTIMA CHANCE", 
                                            "ÚLTIMA CONFIRMAÇÃO!\n\n" +
                                            "Destruir banco de dados permanentemente?")
                if result2:
                    self.db_manager.teardown_database(complete=True)
                    messagebox.showinfo("Concluído", "Banco de dados destruído!")
                    # Close application after complete teardown
                    self.root.destroy()
        except Exception as e:
            messagebox.showerror("Erro", f"Erro ao destruir banco: {str(e)}")

def main():
    root = tk.Tk()
    app = FitDataApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()