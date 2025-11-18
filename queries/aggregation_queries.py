"""
Aggregation queries for FITDATA system
These queries use GROUP BY with aggregation functions like COUNT, AVG, SUM
"""

def get_students_per_professor_query():
    """
    Query 1: Count of students per professor
    Shows how many students each professor is training
    """
    return """
    SELECT 
        P.nome AS professor,
        COUNT(A.id) AS total_alunos
    FROM Professor P
    JOIN Treino T ON P.id = T.fk_Professor_id
    JOIN Treino_aluno TA ON T.id = TA.fk_Treino_id
    JOIN Aluno A ON TA.fk_Aluno_id = A.id
    GROUP BY P.nome
    ORDER BY total_alunos DESC
    """

def get_workout_avg_load_query():
    """
    Query 2: Average load (weight) per workout
    Shows the average intensity of exercises in each workout
    """
    return """
    SELECT 
        T.nome_treino,
        ROUND(AVG(TE.Carga), 2) AS media_carga
    FROM Treino T
    JOIN Treino_Exercicio TE ON T.id = TE.fk_Treino_id
    GROUP BY T.nome_treino
    ORDER BY media_carga DESC
    """

def get_equipment_status_query():
    """
    Query 3: Count of equipment by status
    Shows how many pieces of equipment are active, in maintenance, etc.
    """
    return """
    SELECT 
        Eq.status,
        COUNT(Eq.id) AS total_equipamentos
    FROM Equipamento Eq
    JOIN Exercicio Ex ON Eq.id = Ex.fk_Equipamento_id
    GROUP BY Eq.status
    ORDER BY total_equipamentos DESC
    """