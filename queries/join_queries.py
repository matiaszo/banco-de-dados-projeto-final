"""
Join queries for FITDATA system
These queries use JOINs to relate data between multiple tables
"""

def get_student_workout_professor_query():
    """
    Query 1: Student-Workout-Professor relationships
    Shows which students are doing which workouts and who their instructor is
    """
    return """
    SELECT 
        A.nome AS aluno,
        T.nome_treino AS treino,
        P.nome AS professor
    FROM Aluno A
    JOIN Treino_aluno TA ON A.id = TA.fk_Aluno_id
    JOIN Treino T ON TA.fk_Treino_id = T.id
    JOIN Professor P ON T.fk_Professor_id = P.id
    ORDER BY A.nome
    """

def get_workout_exercise_equipment_query():
    """
    Query 2: Workout-Exercise-Equipment relationships
    Shows which exercises are in each workout and what equipment is needed
    """
    return """
    SELECT 
        T.nome_treino AS treino,
        E.nome_exercicio AS exercicio,
        Eq.nome_equipamento AS equipamento
    FROM Treino T
    JOIN Treino_Exercicio TE ON T.id = TE.fk_Treino_id
    JOIN Exercicio E ON TE.fk_Exercicio_id = E.id
    JOIN Equipamento Eq ON E.fk_Equipamento_id = Eq.id
    ORDER BY T.nome_treino
    """

def get_student_count_per_professor_query():
    """
    Query 3: Distinct student count per professor
    Management view showing workload distribution among instructors
    """
    return """
    SELECT 
        P.nome AS professor,
        COUNT(DISTINCT A.id) AS total_alunos
    FROM Professor P
    JOIN Treino T ON P.id = T.fk_Professor_id
    JOIN Treino_aluno TA ON T.id = TA.fk_Treino_id
    JOIN Aluno A ON TA.fk_Aluno_id = A.id
    GROUP BY P.nome
    ORDER BY total_alunos DESC
    """