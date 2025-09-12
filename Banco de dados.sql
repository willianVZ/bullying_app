create database projetoescolar;

CREATE TABLE aluno (
    RA VARCHAR(20) PRIMARY KEY,       -- RA do aluno (identificador único)
    nome_aluno VARCHAR(255) NOT NULL,  -- Nome do aluno
    senha VARCHAR(255) NOT NULL,       -- Senha do aluno
    ultimo_login TIMESTAMP DEFAULT CURRENT_TIMESTAMP -- Data e hora do último login
);

CREATE TABLE administrador (
    id_admin INT AUTO_INCREMENT PRIMARY KEY,  -- Chave primária com incremento automático
    nome_admin VARCHAR(255) NOT NULL,         -- Nome do administrador
    senha VARCHAR(255) NOT NULL               -- Senha do administrador
);


CREATE TABLE relato (
    id_relato INT AUTO_INCREMENT PRIMARY KEY,   -- ID do relato como chave primária
    RA_aluno VARCHAR(20),                       -- RA do aluno (relacionado ao aluno que fez o relato)
    conteudo TEXT NOT NULL,                     -- Conteúdo do relato
    anonimo BOOLEAN DEFAULT FALSE,              -- Se o relato é anônimo ou não
    status ENUM('pendente', 'resolvido') DEFAULT 'pendente',  -- Status do relato
    data_envio TIMESTAMP DEFAULT CURRENT_TIMESTAMP, -- Data e hora do envio do relato
    FOREIGN KEY (RA_aluno) REFERENCES aluno(RA) ON DELETE CASCADE -- Chave estrangeira que referencia a tabela 'aluno'
);


CREATE TABLE log_acesso (
    id_log INT AUTO_INCREMENT PRIMARY KEY,         -- ID do log como chave primária
    RA_aluno VARCHAR(20),                           -- RA do aluno
    id_admin INT,                                   -- id do administrador
    tipo_usuario ENUM('aluno', 'administrador') NOT NULL,  -- Tipo de usuário que fez login
    data_login TIMESTAMP DEFAULT CURRENT_TIMESTAMP,  -- Data e hora do login
    FOREIGN KEY (RA_aluno) REFERENCES aluno(RA) ON DELETE CASCADE,  -- Referência à tabela de aluno
    FOREIGN KEY (id_admin) REFERENCES administrador(id_admin) ON DELETE CASCADE, -- Referência à tabela de administrador
    CONSTRAINT chk_usuario CHECK (
        (RA_aluno IS NOT NULL AND id_admin IS NULL) OR 
        (RA_aluno IS NULL AND id_admin IS NOT NULL)
    ) -- Garante que apenas uma das colunas será preenchida
);













