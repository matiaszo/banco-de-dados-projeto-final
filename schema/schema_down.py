"""
Database schema teardown for FITDATA system
Provides utilities to clean up and remove the database schema
"""

def get_drop_constraints_queries():
    """
    Returns list of SQL queries to drop all foreign key constraints
    Must be run before dropping tables to avoid constraint violations
    """
    return [
        "SET FOREIGN_KEY_CHECKS = 0",
        
        # Drop foreign key constraints (without IF EXISTS since it's not always supported)
        """
        ALTER TABLE Treino 
        DROP FOREIGN KEY FK_Treino_2
        """,
        
        """
        ALTER TABLE Exercicio 
        DROP FOREIGN KEY FK_Exercicio_2
        """,
        
        """
        ALTER TABLE Treino_aluno 
        DROP FOREIGN KEY FK_Treino_aluno_2
        """,
        
        """
        ALTER TABLE Treino_aluno 
        DROP FOREIGN KEY FK_Treino_aluno_3
        """,
        
        """
        ALTER TABLE Treino_Exercicio 
        DROP FOREIGN KEY FK_Treino_Exercicio_2
        """,
        
        """
        ALTER TABLE Treino_Exercicio 
        DROP FOREIGN KEY FK_Treino_Exercicio_3
        """,
        
        "SET FOREIGN_KEY_CHECKS = 1"
    ]

def get_drop_triggers_queries():
    """
    Returns list of SQL queries to drop all triggers
    """
    return [
        "DROP TRIGGER IF EXISTS trg_aluno_insert",
        "DROP TRIGGER IF EXISTS trg_aluno_update", 
        "DROP TRIGGER IF EXISTS trg_aluno_delete"
    ]

def get_drop_procedures_queries():
    """
    Returns list of SQL queries to drop all stored procedures
    """
    return [
        "DROP PROCEDURE IF EXISTS ListarTreinosPorAluno"
    ]

def get_drop_tables_queries():
    """
    Returns list of SQL queries to drop all tables in correct order
    Order matters due to foreign key relationships
    """
    return [
        # Drop relationship tables first
        "DROP TABLE IF EXISTS Treino_Exercicio",
        "DROP TABLE IF EXISTS Treino_aluno",
        
        # Drop main entity tables
        "DROP TABLE IF EXISTS Treino",
        "DROP TABLE IF EXISTS Exercicio", 
        "DROP TABLE IF EXISTS Equipamento",
        "DROP TABLE IF EXISTS Aluno",
        "DROP TABLE IF EXISTS Professor",
        
        # Drop audit table
        "DROP TABLE IF EXISTS Auditoria_Aluno"
    ]

def get_drop_database_query():
    """
    Returns SQL query to completely drop the database
    WARNING: This will delete all data permanently
    """
    return "DROP DATABASE IF EXISTS projeto"

def get_complete_teardown_queries():
    """
    Returns complete list of queries for full database teardown
    Includes procedures, triggers, constraints, tables, and optionally database
    """
    queries = []
    
    # Drop stored procedures first
    queries.extend(get_drop_procedures_queries())
    
    # Drop triggers
    queries.extend(get_drop_triggers_queries())
    
    # Disable foreign key checks and drop tables directly
    queries.append("SET FOREIGN_KEY_CHECKS = 0")
    queries.extend(get_drop_tables_queries())
    queries.append("SET FOREIGN_KEY_CHECKS = 1")
    
    return queries

def get_clean_slate_queries():
    """
    Returns queries to clean all data but keep structure
    Useful for resetting data without recreating schema
    """
    return [
        "SET FOREIGN_KEY_CHECKS = 0",
        
        # Clear all data from tables (order matters)
        "DELETE FROM Treino_Exercicio",
        "DELETE FROM Treino_aluno", 
        "DELETE FROM Treino",
        "DELETE FROM Exercicio",
        "DELETE FROM Equipamento", 
        "DELETE FROM Aluno",
        "DELETE FROM Professor",
        "DELETE FROM Auditoria_Aluno",
        
        # Reset auto-increment counters if needed
        "ALTER TABLE Auditoria_Aluno AUTO_INCREMENT = 1",
        
        "SET FOREIGN_KEY_CHECKS = 1"
    ]

def get_truncate_tables_queries():
    """
    Returns queries to truncate all tables (faster than DELETE)
    WARNING: This will delete all data but is faster than DELETE
    """
    return [
        "SET FOREIGN_KEY_CHECKS = 0",
        
        # Truncate all tables (faster than DELETE)
        "TRUNCATE TABLE Treino_Exercicio",
        "TRUNCATE TABLE Treino_aluno",
        "TRUNCATE TABLE Treino", 
        "TRUNCATE TABLE Exercicio",
        "TRUNCATE TABLE Equipamento",
        "TRUNCATE TABLE Aluno",
        "TRUNCATE TABLE Professor",
        "TRUNCATE TABLE Auditoria_Aluno",
        
        "SET FOREIGN_KEY_CHECKS = 1"
    ]

def get_backup_data_queries():
    """
    Returns queries to create backup tables before teardown
    Useful for preserving data before major changes
    """
    return [
        # Create backup tables with current timestamp
        """
        CREATE TABLE IF NOT EXISTS backup_Professor AS 
        SELECT *, NOW() as backup_date FROM Professor
        """,
        
        """
        CREATE TABLE IF NOT EXISTS backup_Aluno AS 
        SELECT *, NOW() as backup_date FROM Aluno
        """,
        
        """
        CREATE TABLE IF NOT EXISTS backup_Treino AS 
        SELECT *, NOW() as backup_date FROM Treino
        """,
        
        """
        CREATE TABLE IF NOT EXISTS backup_Exercicio AS 
        SELECT *, NOW() as backup_date FROM Exercicio
        """,
        
        """
        CREATE TABLE IF NOT EXISTS backup_Equipamento AS 
        SELECT *, NOW() as backup_date FROM Equipamento
        """,
        
        """
        CREATE TABLE IF NOT EXISTS backup_Treino_aluno AS 
        SELECT *, NOW() as backup_date FROM Treino_aluno
        """,
        
        """
        CREATE TABLE IF NOT EXISTS backup_Treino_Exercicio AS 
        SELECT *, NOW() as backup_date FROM Treino_Exercicio
        """,
        
        """
        CREATE TABLE IF NOT EXISTS backup_Auditoria_Aluno AS 
        SELECT *, NOW() as backup_date FROM Auditoria_Aluno
        """
    ]

def get_restore_from_backup_queries():
    """
    Returns queries to restore data from backup tables
    Use after get_backup_data_queries() to restore previous state
    """
    return [
        "SET FOREIGN_KEY_CHECKS = 0",
        
        # Clear current data
        "DELETE FROM Treino_Exercicio",
        "DELETE FROM Treino_aluno",
        "DELETE FROM Treino",
        "DELETE FROM Exercicio", 
        "DELETE FROM Equipamento",
        "DELETE FROM Aluno",
        "DELETE FROM Professor",
        "DELETE FROM Auditoria_Aluno",
        
        # Restore from backup (excluding backup_date column)
        """
        INSERT INTO Professor (id, nome, cpf, telefone, email, salario, data_nasc)
        SELECT id, nome, cpf, telefone, email, salario, data_nasc FROM backup_Professor
        """,
        
        """
        INSERT INTO Aluno (id, nome, data_nasc, cpf, email, telefone, data_matricula, genero)
        SELECT id, nome, data_nasc, cpf, email, telefone, data_matricula, genero FROM backup_Aluno
        """,
        
        """
        INSERT INTO Equipamento (id, nome_equipamento, status)
        SELECT id, nome_equipamento, status FROM backup_Equipamento
        """,
        
        """
        INSERT INTO Exercicio (nome_exercicio, grupo_muscular, descricao, id, fk_Equipamento_id)
        SELECT nome_exercicio, grupo_muscular, descricao, id, fk_Equipamento_id FROM backup_Exercicio
        """,
        
        """
        INSERT INTO Treino (id, nome_treino, dificuldade, tempo_medio, fk_Professor_id)
        SELECT id, nome_treino, dificuldade, tempo_medio, fk_Professor_id FROM backup_Treino
        """,
        
        """
        INSERT INTO Treino_aluno (fk_Aluno_id, fk_Treino_id, data_ini, data_fim, id_treino_aluno)
        SELECT fk_Aluno_id, fk_Treino_id, data_ini, data_fim, id_treino_aluno FROM backup_Treino_aluno
        """,
        
        """
        INSERT INTO Treino_Exercicio (fk_Treino_id, fk_Exercicio_id, Repeticoes, Carga, id_treino_exercicio, Series)
        SELECT fk_Treino_id, fk_Exercicio_id, Repeticoes, Carga, id_treino_exercicio, Series FROM backup_Treino_Exercicio
        """,
        
        """
        INSERT INTO Auditoria_Aluno (id, operacao, data_hora, id_aluno, nome_aluno, descricao)
        SELECT id, operacao, data_hora, id_aluno, nome_aluno, descricao FROM backup_Auditoria_Aluno
        """,
        
        "SET FOREIGN_KEY_CHECKS = 1"
    ]

def get_drop_backup_tables_queries():
    """
    Returns queries to clean up backup tables
    """
    return [
        "DROP TABLE IF EXISTS backup_Professor",
        "DROP TABLE IF EXISTS backup_Aluno", 
        "DROP TABLE IF EXISTS backup_Treino",
        "DROP TABLE IF EXISTS backup_Exercicio",
        "DROP TABLE IF EXISTS backup_Equipamento",
        "DROP TABLE IF EXISTS backup_Treino_aluno",
        "DROP TABLE IF EXISTS backup_Treino_Exercicio", 
        "DROP TABLE IF EXISTS backup_Auditoria_Aluno"
    ]