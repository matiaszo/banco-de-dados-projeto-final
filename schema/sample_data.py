"""
Sample data insertion for FITDATA system
Based on the data shown in the PDF
"""

def get_sample_data_queries():
    """
    Returns list of INSERT queries to populate the database with sample data
    """
    return [
        # Insert Professors
        """
        INSERT INTO Professor (id, nome, cpf, telefone, email, salario, data_nasc) VALUES
        (1, 'Carlos Mendes', '12345678900', '41999990001', 'carlos@academia.com', 4500, '1980-05-10'),
        (2, 'Fernanda Silva', '23456789011', '41999990002', 'fernanda@academia.com', 4700, '1985-07-21'),
        (3, 'João Pereira', '34567890122', '41999990003', 'joao@academia.com', 4400, '1979-02-15'),
        (4, 'Luciana Rocha', '45678901233', '41999990004', 'luciana@academia.com', 4600, '1990-11-09'),
        (5, 'Pedro Lima', '56789012344', '41999990005', 'pedro@academia.com', 4800, '1987-09-22'),
        (6, 'Marina Costa', '67890123455', '41999990006', 'marina@academia.com', 4200, '1992-03-30'),
        (7, 'André Souza', '78901234566', '41999990007', 'andre@academia.com', 5000, '1983-12-12'),
        (8, 'Patricia Gomes', '89012345677', '41999990008', 'patricia@academia.com', 4100, '1991-06-14'),
        (9, 'Rafael Torres', '90123456788', '41999990009', 'rafael@academia.com', 4900, '1986-08-17'),
        (10, 'Beatriz Freitas', '01234567899', '41999990010', 'beatriz@academia.com', 4600, '1993-10-01'),
        (11, 'Marcelo Alves', '98765432100', '41999990011', 'marcelo@academia.com', 4700, '1984-02-05'),
        (12, 'Roberta Dias', '87654321099', '41999990012', 'roberta@academia.com', 4300, '1988-05-25'),
        (13, 'Gustavo Nunes', '76543210988', '41999990013', 'gustavo@academia.com', 5100, '1978-01-19'),
        (14, 'Natália Ribeiro', '65432109877', '41999990014', 'natalia@academia.com', 4550, '1994-04-04'),
        (15, 'Ricardo Moreira', '54321098766', '41999990015', 'ricardo@academia.com', 4950, '1981-09-30')
        """,
        
        # Insert Alunos
        """
        INSERT INTO Aluno (id, nome, data_nasc, cpf, email, telefone, data_matricula, genero) VALUES
        (1, 'Ana Souza', '2000-01-15', '11111111111', 'ana@email.com', '41999991111', '2023-01-10', 'Feminino'),
        (2, 'Bruno Lima', '1998-05-22', '22222222222', 'bruno@email.com', '41999992222', '2023-02-15', 'Masculino'),
        (3, 'Carla Mendes', '2001-09-10', '33333333333', 'carla@email.com', '41999993333', '2023-03-12', 'Feminino'),
        (4, 'Daniel Costa', '1995-12-05', '44444444444', 'daniel@email.com', '41999994444', '2023-04-08', 'Masculino'),
        (5, 'Eduarda Silva', '1999-07-30', '55555555555', 'eduarda@email.com', '41999995555', '2023-05-06', 'Feminino'),
        (6, 'Felipe Rocha', '2002-11-22', '66666666666', 'felipe@email.com', '41999996666', '2023-06-02', 'Masculino'),
        (7, 'Gabriela Torres', '1997-10-17', '77777777777', 'gabriela@email.com', '41999997777', '2023-07-20', 'Feminino'),
        (8, 'Hugo Fernandes', '1996-03-28', '88888888888', 'hugo@email.com', '41999998888', '2023-08-14', 'Masculino'),
        (9, 'Isabela Nunes', '1999-04-01', '99999999999', 'isabela@email.com', '41999999999', '2023-09-05', 'Feminino'),
        (10, 'João Pedro', '1998-02-02', '10101010101', 'joaopedro@email.com', '41988880000', '2023-10-01', 'Masculino'),
        (11, 'Larissa Gomes', '2001-06-16', '12121212121', 'larissa@email.com', '41977770000', '2023-10-15', 'Feminino'),
        (12, 'Mateus Ferreira', '1997-09-09', '13131313131', 'mateus@email.com', '41966660000', '2023-11-01', 'Masculino'),
        (13, 'Nathalia Rocha', '2000-08-08', '14141414141', 'nathalia@email.com', '41955550000', '2023-11-10', 'Feminino'),
        (14, 'Otávio Moreira', '1995-03-03', '15151515151', 'otavio@email.com', '41944440000', '2023-12-01', 'Masculino'),
        (15, 'Paula Ribeiro', '1999-01-01', '16161616161', 'paula@email.com', '41933330000', '2023-12-15', 'Feminino')
        """,
        
        # Insert Equipamentos
        """
        INSERT INTO Equipamento (id, nome_equipamento, status) VALUES
        (1, 'Cadeira Extensora', 'Ativo'),
        (2, 'Cadeira Flexora', 'Ativo'),
        (3, 'Leg Press', 'Ativo'),
        (4, 'Supino Reto', 'Ativo'),
        (5, 'Supino Inclinado', 'Em manutenção'),
        (6, 'Puxada Frontal', 'Ativo'),
        (7, 'Remada Baixa', 'Ativo'),
        (8, 'Crossover', 'Ativo'),
        (9, 'Rosca Direta', 'Ativo'),
        (10, 'Tríceps Corda', 'Ativo'),
        (11, 'Banco Abdutor', 'Ativo'),
        (12, 'Banco Adutor', 'Ativo'),
        (13, 'Esteira', 'Ativo'),
        (14, 'Bicicleta Ergométrica', 'Ativo'),
        (15, 'Elíptico', 'Em manutenção')
        """,
        
        # Insert Exercicios
        """
        INSERT INTO Exercicio (nome_exercicio, grupo_muscular, descricao, id, fk_Equipamento_id) VALUES
        ('Agachamento', 'Pernas', 'Agachamento livre com barra', 1, 3),
        ('Cadeira extensora', 'Pernas', 'Extensão de joelhos', 2, 1),
        ('Cadeira flexora', 'Pernas', 'Flexão de joelhos', 3, 2),
        ('Supino reto', 'Peito', 'Supino com barra', 4, 4),
        ('Supino inclinado', 'Peito', 'Supino com halteres', 5, 5),
        ('Puxada frontal', 'Costas', 'Puxada na polia alta', 6, 6),
        ('Remada baixa', 'Costas', 'Remada sentada', 7, 7),
        ('Crossover', 'Peito', 'Cabo cruzado', 8, 8),
        ('Rosca direta', 'Bíceps', 'Rosca com barra', 9, 9),
        ('Tríceps corda', 'Tríceps', 'Extensão de tríceps', 10, 10),
        ('Abdutora', 'Pernas', 'Máquina abdutora', 11, 11),
        ('Adutora', 'Pernas', 'Máquina adutora', 12, 12),
        ('Corrida', 'Cardio', 'Corrida em esteira', 13, 13),
        ('Bicicleta', 'Cardio', 'Pedalada ergométrica', 14, 14),
        ('Elíptico', 'Cardio', 'Treino aeróbico leve', 15, 15)
        """,
        
        # Insert Treinos
        """
        INSERT INTO Treino (id, nome_treino, dificuldade, tempo_medio, fk_Professor_id) VALUES
        (1, 'Treino A - Pernas', 'Médio', 60, 1),
        (2, 'Treino B - Peito e Tríceps', 'Avançado', 70, 2),
        (3, 'Treino C - Costas e Bíceps', 'Avançado', 65, 3),
        (4, 'Treino D - Ombros', 'Médio', 50, 4),
        (5, 'Treino E - Abdômen', 'Fácil', 40, 5),
        (6, 'Treino F - Full Body', 'Difícil', 80, 6),
        (7, 'Treino G - Cardio', 'Fácil', 45, 7),
        (8, 'Treino H - Glúteos', 'Médio', 55, 8),
        (9, 'Treino I - Potência', 'Difícil', 75, 9),
        (10, 'Treino J - Resistência', 'Médio', 60, 10),
        (11, 'Treino K - Força', 'Avançado', 70, 11),
        (12, 'Treino L - Core', 'Médio', 50, 12),
        (13, 'Treino M - HIIT', 'Difícil', 35, 13),
        (14, 'Treino N - Alongamento', 'Fácil', 30, 14),
        (15, 'Treino O - Funcional', 'Médio', 55, 15)
        """,
        
        # Insert Treino_aluno relationships
        """
        INSERT INTO Treino_aluno (fk_Aluno_id, fk_Treino_id, data_ini, data_fim, id_treino_aluno) VALUES
        (1, 1, '2023-01-10', '2023-03-10', 1),
        (2, 2, '2023-02-15', '2023-04-15', 2),
        (3, 3, '2023-03-12', '2023-05-12', 3),
        (4, 4, '2023-04-08', '2023-06-08', 4),
        (5, 5, '2023-05-06', '2023-07-06', 5),
        (6, 6, '2023-06-02', '2023-08-02', 6),
        (7, 7, '2023-07-20', '2023-09-20', 7),
        (8, 8, '2023-08-14', '2023-10-14', 8),
        (9, 9, '2023-09-05', '2023-11-05', 9),
        (10, 10, '2023-10-01', '2023-12-01', 10),
        (11, 11, '2023-10-15', '2023-12-15', 11),
        (12, 12, '2023-11-01', '2024-01-01', 12),
        (13, 13, '2023-11-10', '2024-01-10', 13),
        (14, 14, '2023-12-01', '2024-02-01', 14),
        (15, 15, '2023-12-15', '2024-02-15', 15)
        """,
        
        # Insert Treino_Exercicio relationships
        """
        INSERT INTO Treino_Exercicio (fk_Treino_id, fk_Exercicio_id, Repeticoes, Carga, id_treino_exercicio, Series) VALUES
        (1, 1, 12, 35, 1, 3),
        (1, 2, 15, 25, 2, 3),
        (2, 4, 10, 50, 3, 4),
        (2, 10, 12, 30, 4, 3),
        (3, 6, 12, 40, 5, 3),
        (3, 9, 15, 20, 6, 3),
        (4, 8, 12, 25, 7, 3),
        (5, 11, 20, 15, 8, 2),
        (6, 1, 10, 45, 9, 4),
        (6, 4, 8, 60, 10, 4),
        (7, 13, 0, 0, 11, 1),
        (7, 14, 0, 0, 12, 1),
        (8, 11, 15, 20, 13, 3),
        (8, 12, 15, 25, 14, 3),
        (9, 1, 6, 55, 15, 5)
        """
    ]