import sqlite3

def conectar():
    return sqlite3.connect('escola.db')

def criar_tabelas():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS estudantes(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT,
            idade INTEGER
        )
    ''')
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS matriculas(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome_disciplina TEXT,
            estudante_id INTEGER,
            FOREIGN KEY (estudante_id) REFERENCES estudantes(id)
        )
    ''')
    conn.commit()
    conn.close()

def criar_estudante(nome, idade):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO estudantes (nome, idade) VALUES (?, ?)", (nome, idade))
    conn.commit()
    conn.close()

def criar_matricula(estudante_id, nome_disciplina):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO matriculas (estudante_id, nome_disciplina) VALUES(?, ?)", (estudante_id, nome_disciplina))
    conn.commit()
    conn.close()

def listar_matriculas():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT matriculas.id, estudantes.nome, matriculas.nome_disciplina
        FROM matriculas
        JOIN estudantes ON matriculas.estudante_id = estudantes.id
    """)
    for linha in cursor.fetchall():
        print(linha)
    conn.close()

criar_tabelas()
criar_estudante("Joana", 16)
criar_matricula(1, "Matemática")
listar_matriculas()
