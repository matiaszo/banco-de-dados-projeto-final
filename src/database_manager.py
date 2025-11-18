import mysql.connector
from mysql.connector import Error
import sys
import os

# Add queries to path
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'queries'))
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'schema'))

# Updated imports for new structure
from aggregation_queries import *
from join_queries import *
from stored_procedures import *
from triggers import *
from schema_up import *
from sample_data import *
from schema_down import *

class DatabaseManager:
    def __init__(self, host='localhost', user='root', password='root', database='projeto'):
        self.host = host
        self.user = user
        self.password = password
        self.database = database
        self.connection = None
        self.connect()
    
    def connect(self):
        """Establish connection to MySQL database"""
        try:
            # First connect without database to create it if needed
            self.connection = mysql.connector.connect(
                host=self.host,
                user=self.user,
                password=self.password
            )
            
            if self.connection.is_connected():
                cursor = self.connection.cursor()
                # Create database if it doesn't exist
                cursor.execute(f"CREATE DATABASE IF NOT EXISTS {self.database}")
                cursor.execute(f"USE {self.database}")
                cursor.close()
                
                # Reconnect to the specific database
                self.connection.close()
                self.connection = mysql.connector.connect(
                    host=self.host,
                    user=self.user,
                    password=self.password,
                    database=self.database
                )
                
                print("Successfully connected to MySQL database")
                
        except Error as e:
            print(f"Error connecting to MySQL: {e}")
            raise e
    
    def disconnect(self):
        """Close database connection"""
        if self.connection and self.connection.is_connected():
            self.connection.close()
            print("MySQL connection closed")
    
    def execute_query(self, query, params=None, fetch=True):
        """Execute a query and return results"""
        try:
            cursor = self.connection.cursor(dictionary=True)
            cursor.execute(query, params or ())
            
            if fetch:
                result = cursor.fetchall()
                cursor.close()
                return result
            else:
                self.connection.commit()
                cursor.close()
                return True
                
        except Error as e:
            print(f"Error executing query: {e}")
            print(f"Query: {query}")
            raise e
    
    def execute_multiple_queries(self, queries):
        """Execute multiple queries (for initialization)"""
        try:
            cursor = self.connection.cursor()
            for query in queries:
                if query.strip():  # Skip empty queries
                    cursor.execute(query)
            self.connection.commit()
            cursor.close()
            return True
        except Error as e:
            print(f"Error executing multiple queries: {e}")
            raise e
    
    def initialize_database(self):
        try:
            # Drop existing tables and recreate
            cursor = self.connection.cursor()
            
            # Disable foreign key checks temporarily
            cursor.execute("SET FOREIGN_KEY_CHECKS = 0")
            
            # Get list of tables
            cursor.execute("SHOW TABLES")
            tables = cursor.fetchall()
            
            # Drop all tables
            for table in tables:
                table_name = list(table.values())[0]
                cursor.execute(f"DROP TABLE IF EXISTS {table_name}")
            
            # Re-enable foreign key checks
            cursor.execute("SET FOREIGN_KEY_CHECKS = 1")
            
            cursor.close()
            self.connection.commit()
            
            # Create schema - UPDATED FUNCTION CALL
            self.execute_multiple_queries(get_schema_up_queries())
            
            # Insert sample data
            self.execute_multiple_queries(get_sample_data_queries())
            
            # Create stored procedures
            self.execute_multiple_queries(get_stored_procedure_queries())
            
            # Create triggers
            self.execute_multiple_queries(get_trigger_queries())
            
            print("Database initialized successfully!")
            return True
            
        except Error as e:
            print(f"Error initializing database: {e}")
            raise e
    
    # Aggregation Queries
    def get_students_per_professor(self):
        """Get count of students per professor"""
        query = get_students_per_professor_query()
        results = self.execute_query(query)
        return [(row['professor'], row['total_alunos']) for row in results]
    
    def get_workout_avg_load(self):
        """Get average load per workout"""
        query = get_workout_avg_load_query()
        results = self.execute_query(query)
        return [(row['nome_treino'], row['media_carga']) for row in results]
    
    def get_equipment_status(self):
        """Get equipment count by status"""
        query = get_equipment_status_query()
        results = self.execute_query(query)
        return [(row['status'], row['total_equipamentos']) for row in results]
    
    # Join Queries
    def get_student_workout_professor(self):
        """Get student-workout-professor relationships"""
        query = get_student_workout_professor_query()
        results = self.execute_query(query)
        return [(row['aluno'], row['treino'], row['professor']) for row in results]
    
    def get_workout_exercise_equipment(self):
        """Get workout-exercise-equipment relationships"""
        query = get_workout_exercise_equipment_query()
        results = self.execute_query(query)
        return [(row['treino'], row['exercicio'], row['equipamento']) for row in results]
    
    def get_student_count_per_professor(self):
        """Get distinct student count per professor"""
        query = get_student_count_per_professor_query()
        results = self.execute_query(query)
        return [(row['professor'], row['total_alunos']) for row in results]
    
    # Stored Procedure
    def call_student_workouts_sp(self, student_id):
        """Call stored procedure to get student workouts"""
        try:
            cursor = self.connection.cursor(dictionary=True)
            cursor.callproc('ListarTreinosPorAluno', [student_id])
            
            # Get results from the stored procedure
            results = []
            for result in cursor.stored_results():
                results.extend(result.fetchall())
            
            cursor.close()
            
            if not results:
                return [("Nenhum treino encontrado para este aluno", "", "", "", "")]
            
            return [(row['Aluno'], row['Treino'], row['Professor'], 
                    row['Data_Inicio'], row['Data_Fim']) for row in results]
            
        except Error as e:
            print(f"Error calling stored procedure: {e}")
            raise e
    
    # Trigger Testing
    def test_trigger_insert(self, name, email):
        """Test trigger by inserting a new student"""
        query = """
        INSERT INTO Aluno (nome, email, data_nasc, cpf, telefone, data_matricula, genero)
        VALUES (%s, %s, '1990-01-01', '12345678901', '41999999999', CURDATE(), 'Masculino')
        """
        self.execute_query(query, (name, email), fetch=False)
    
    def test_trigger_update(self):
        """Test trigger by updating the last student"""
        query = """
        UPDATE Aluno 
        SET telefone = '41888888888' 
        WHERE id = (SELECT max_id FROM (SELECT MAX(id) as max_id FROM Aluno) as temp)
        """
        self.execute_query(query, fetch=False)
    
    def test_trigger_delete(self):
        """Test trigger by deleting the last student"""
        query = """
        DELETE FROM Aluno 
        WHERE id = (SELECT max_id FROM (SELECT MAX(id) as max_id FROM Aluno) as temp)
        """
        self.execute_query(query, fetch=False)
    
    def get_audit_log(self):
        """Get audit log from trigger"""
        query = """
        SELECT id, operacao, data_hora, id_aluno, nome_aluno, descricao
        FROM Auditoria_Aluno 
        ORDER BY data_hora DESC
        LIMIT 20
        """
        results = self.execute_query(query)
        return [(row['id'], row['operacao'], row['data_hora'], row['id_aluno'], 
                row['nome_aluno'], row['descricao']) for row in results]
    
    # Utility Methods
    def get_all_tables_data(self):
        """Get data from all tables for viewing"""
        tables = ['Professor', 'Aluno', 'Treino', 'Exercicio', 'Equipamento', 
                 'Treino_aluno', 'Treino_Exercicio']
        
        tables_data = {}
        
        for table in tables:
            try:
                query = f"SELECT * FROM {table}"
                results = self.execute_query(query)
                tables_data[table] = results
            except Error as e:
                print(f"Error getting data from table {table}: {e}")
                tables_data[table] = []
        
        return tables_data
    
    def table_exists(self, table_name):
        """Check if a table exists"""
        query = """
        SELECT COUNT(*) as count
        FROM information_schema.tables 
        WHERE table_schema = %s AND table_name = %s
        """
        result = self.execute_query(query, (self.database, table_name))
        return result[0]['count'] > 0
    
    def get_table_count(self, table_name):
        """Get row count from a table"""
        if self.table_exists(table_name):
            query = f"SELECT COUNT(*) as count FROM {table_name}"
            result = self.execute_query(query)
            return result[0]['count']
        return 0
    
    def __del__(self):
        """Destructor to ensure connection is closed"""
        self.disconnect()

    def teardown_database(self, complete=False):
        """
        Teardown database schema
        
        Args:
            complete (bool): If True, drops entire database. If False, only drops schema.
        """
        try:
            if complete:
                # Complete database deletion
                queries = ["SET FOREIGN_KEY_CHECKS = 0"] + get_drop_tables_queries() + ["SET FOREIGN_KEY_CHECKS = 1"]
                self.execute_multiple_queries(queries)
                
                # Drop database
                cursor = self.connection.cursor()
                cursor.execute(get_drop_database_query())
                cursor.close()
                self.connection.commit()
            else:
                # Just drop schema but keep database
                queries = get_complete_teardown_queries()
                self.execute_multiple_queries(queries)
            
            if complete:
                print("Database completely removed!")
            else:
                print("Database schema teardown completed!")
            return True
            
        except Error as e:
            print(f"Error during teardown: {e}")
            # Continue anyway for complete teardown
            if complete:
                try:
                    cursor = self.connection.cursor()
                    cursor.execute("SET FOREIGN_KEY_CHECKS = 0")
                    cursor.execute(get_drop_database_query())
                    cursor.close()
                    self.connection.commit()
                    print("Database forcefully removed!")
                    return True
                except:
                    pass
            raise e

    def clean_all_data(self, use_truncate=False):
        """
        Remove all data but keep schema structure
        
        Args:
            use_truncate (bool): If True, use TRUNCATE (faster). If False, use DELETE.
        """
        try:
            if use_truncate:
                queries = get_truncate_tables_queries()
            else:
                queries = get_clean_slate_queries()
            
            self.execute_multiple_queries(queries)
            print("All data cleaned successfully!")
            return True
            
        except Error as e:
            print(f"Error cleaning data: {e}")
            raise e

    def backup_current_data(self):
        """Create backup of current data"""
        try:
            queries = get_backup_data_queries()
            self.execute_multiple_queries(queries)
            print("Data backup created successfully!")
            return True
            
        except Error as e:
            print(f"Error creating backup: {e}")
            raise e

    def restore_from_backup(self):
        """Restore data from backup tables"""
        try:
            queries = get_restore_from_backup_queries()
            self.execute_multiple_queries(queries)
            print("Data restored from backup successfully!")
            return True
            
        except Error as e:
            print(f"Error restoring backup: {e}")
            raise e

    def cleanup_backups(self):
        """Remove backup tables"""
        try:
            queries = get_drop_backup_tables_queries()
            self.execute_multiple_queries(queries)
            print("Backup tables cleaned up!")
            return True
            
        except Error as e:
            print(f"Error cleaning backups: {e}")
            raise e

    def reset_database(self, create_backup=True):
        """
        Complete database reset: backup, clean, and reinitialize
        
        Args:
            create_backup (bool): Whether to create backup before reset
        """
        try:
            if create_backup:
                self.backup_current_data()
            
            # Clean all data
            self.clean_all_data(use_truncate=True)
            
            # Reinitialize with sample data
            self.execute_multiple_queries(get_sample_data_queries())
            
            print("Database reset completed!")
            return True
            
        except Error as e:
            print(f"Error during reset: {e}")
            raise e