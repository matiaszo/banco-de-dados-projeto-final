"""
Database schema creation for FITDATA system
Based on the logical model from the PDF
"""

def get_schema_up_queries():
    """
    Returns list of SQL queries to create the complete database schema
    """
    return [
        # Create Professor table
        """
        CREATE TABLE Professor (
            id INT AUTO_INCREMENT PRIMARY KEY,
            nome VARCHAR(50),
            cpf VARCHAR(50),
            telefone VARCHAR(50),
            email VARCHAR(50),
            salario FLOAT,
            data_nasc DATE
        )
        """,
        
        # Create Aluno table
        """
        CREATE TABLE Aluno (
            id INT AUTO_INCREMENT PRIMARY KEY,
            nome VARCHAR(50),
            data_nasc DATE,
            cpf VARCHAR(50),
            email VARCHAR(50),
            telefone VARCHAR(50),
            data_matricula DATE,
            genero ENUM('Masculino', 'Feminino', 'Outro') NOT NULL
        )
        """,
        
        # Create Equipamento table
        """
        CREATE TABLE Equipamento (
            id INT AUTO_INCREMENT PRIMARY KEY,
            nome_equipamento VARCHAR(50),
            status VARCHAR(50)
        )
        """,
        
        # Create Exercicio table
        """
        CREATE TABLE Exercicio (
            id INT AUTO_INCREMENT PRIMARY KEY,
            nome_exercicio VARCHAR(50),
            grupo_muscular VARCHAR(50),
            descricao VARCHAR(50),
            fk_Equipamento_id INT
        )
        """,
        
        # Create Treino table
        """
        CREATE TABLE Treino (
            id INT AUTO_INCREMENT PRIMARY KEY,
            nome_treino VARCHAR(50),
            dificuldade VARCHAR(50),
            tempo_medio INT,
            fk_Professor_id INT
        )
        """,
        
        # Create Treino_aluno table
        """
        CREATE TABLE Treino_aluno (
            id_treino_aluno INT AUTO_INCREMENT PRIMARY KEY,
            fk_Aluno_id INT,
            fk_Treino_id INT,
            data_ini DATE,
            data_fim DATE
        )
        """,
        
        # Create Treino_Exercicio table
        """
        CREATE TABLE Treino_Exercicio (
            id_treino_exercicio INT AUTO_INCREMENT PRIMARY KEY,
            fk_Treino_id INT,
            fk_Exercicio_id INT,
            Repeticoes INT,
            Carga INT,
            Series INT
        )
        """,
        
        # Add foreign key constraints
        """
        ALTER TABLE Treino ADD CONSTRAINT FK_Treino_2
        FOREIGN KEY (fk_Professor_id)
        REFERENCES Professor (id)
        ON DELETE CASCADE
        """,
        
        """
        ALTER TABLE Exercicio ADD CONSTRAINT FK_Exercicio_2
        FOREIGN KEY (fk_Equipamento_id)
        REFERENCES Equipamento (id)
        ON DELETE SET NULL
        """,
        
        """
        ALTER TABLE Treino_aluno ADD CONSTRAINT FK_Treino_aluno_2
        FOREIGN KEY (fk_Aluno_id)
        REFERENCES Aluno (id)
        ON DELETE SET NULL
        """,
        
        """
        ALTER TABLE Treino_aluno ADD CONSTRAINT FK_Treino_aluno_3
        FOREIGN KEY (fk_Treino_id)
        REFERENCES Treino (id)
        ON DELETE SET NULL
        """,
        
        """
        ALTER TABLE Treino_Exercicio ADD CONSTRAINT FK_Treino_Exercicio_2
        FOREIGN KEY (fk_Treino_id)
        REFERENCES Treino (id)
        ON DELETE SET NULL
        """,
        
        """
        ALTER TABLE Treino_Exercicio ADD CONSTRAINT FK_Treino_Exercicio_3
        FOREIGN KEY (fk_Exercicio_id)
        REFERENCES Exercicio (id)
        ON DELETE SET NULL
        """
    ]