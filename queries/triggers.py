"""
Triggers for FITDATA system
Implements audit functionality for the Aluno table
"""

def get_trigger_queries():
    """
    Returns list of trigger creation queries for audit functionality
    """
    return [
        # Create audit table first
        """
        CREATE TABLE IF NOT EXISTS Auditoria_Aluno (
            id INT AUTO_INCREMENT PRIMARY KEY,
            operacao VARCHAR(10),
            data_hora DATETIME,
            id_aluno INT,
            nome_aluno VARCHAR(100),
            descricao VARCHAR(255)
        )
        """,
        
        # Drop existing triggers if they exist
        "DROP TRIGGER IF EXISTS trg_aluno_insert",
        "DROP TRIGGER IF EXISTS trg_aluno_update", 
        "DROP TRIGGER IF EXISTS trg_aluno_delete",
        
        # INSERT trigger
        """
        CREATE TRIGGER trg_aluno_insert
        AFTER INSERT ON Aluno
        FOR EACH ROW
        BEGIN
            INSERT INTO Auditoria_Aluno (operacao, data_hora, id_aluno, nome_aluno, descricao)
            VALUES ('INSERT', NOW(), NEW.id, NEW.nome, CONCAT('Novo aluno cadastrado: ', NEW.nome));
        END
        """,
        
        # UPDATE trigger
        """
        CREATE TRIGGER trg_aluno_update
        AFTER UPDATE ON Aluno
        FOR EACH ROW
        BEGIN
            INSERT INTO Auditoria_Aluno (operacao, data_hora, id_aluno, nome_aluno, descricao)
            VALUES ('UPDATE', NOW(), NEW.id, NEW.nome, CONCAT('Aluno atualizado: ', NEW.nome));
        END
        """,
        
        # DELETE trigger
        """
        CREATE TRIGGER trg_aluno_delete
        AFTER DELETE ON Aluno
        FOR EACH ROW
        BEGIN
            INSERT INTO Auditoria_Aluno (operacao, data_hora, id_aluno, nome_aluno, descricao)
            VALUES ('DELETE', NOW(), OLD.id, OLD.nome, CONCAT('Aluno excluído: ', OLD.nome));
        END
        """
    ]