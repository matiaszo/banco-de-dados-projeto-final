"""
Stored procedures for FITDATA system
"""

def get_stored_procedure_queries():
    """
    Returns list of stored procedure creation queries
    """
    return [
        # Drop procedure if it exists
        "DROP PROCEDURE IF EXISTS ListarTreinosPorAluno",
        
        # Create the stored procedure
        """
        CREATE PROCEDURE ListarTreinosPorAluno(IN aluno_id INT)
        BEGIN
            SELECT 
                A.nome AS Aluno,
                T.nome_treino AS Treino,
                P.nome AS Professor,
                TA.data_ini AS Data_Inicio,
                TA.data_fim AS Data_Fim
            FROM Aluno A
            JOIN Treino_aluno TA ON A.id = TA.fk_Aluno_id
            JOIN Treino T ON TA.fk_Treino_id = T.id
            JOIN Professor P ON T.fk_Professor_id = P.id
            WHERE A.id = aluno_id;
        END
        """
    ]