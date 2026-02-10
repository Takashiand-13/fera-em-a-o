import sqlite3

DB_NAME = "bncc.db"


def connect():
    conn = sqlite3.connect(DB_NAME)
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def create_tables():
    conn = connect()
    cursor = conn.cursor()

    # =========================
    # TABELAS BNCC
    # =========================

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS anos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT UNIQUE NOT NULL
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS componentes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT UNIQUE NOT NULL
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS habilidades (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        codigo TEXT UNIQUE NOT NULL,
        descricao TEXT NOT NULL
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS relacoes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        habilidade_id INTEGER NOT NULL,
        ano_id INTEGER NOT NULL,
        componente_id INTEGER NOT NULL,
        FOREIGN KEY (habilidade_id) REFERENCES habilidades(id) ON DELETE CASCADE,
        FOREIGN KEY (ano_id) REFERENCES anos(id) ON DELETE CASCADE,
        FOREIGN KEY (componente_id) REFERENCES componentes(id) ON DELETE CASCADE,
        UNIQUE (habilidade_id, ano_id, componente_id)
    )
    """)

    # =========================
    # TABELAS PROJETOS
    # =========================

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS projetos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        titulo TEXT NOT NULL,
        atividade TEXT,
        data TEXT,
        turma TEXT,
        sala TEXT,
        disciplinas TEXT,
        objetivos TEXT,
        professores TEXT,
        metodologia TEXT,
        materiais TEXT,
        links TEXT,
        descricao TEXT,
        devolutiva TEXT,
        ajustes TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS projeto_habilidades (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        projeto_id INTEGER NOT NULL,
        habilidade_id INTEGER NOT NULL,
        FOREIGN KEY (projeto_id) REFERENCES projetos(id) ON DELETE CASCADE,
        FOREIGN KEY (habilidade_id) REFERENCES habilidades(id) ON DELETE CASCADE,
        UNIQUE (projeto_id, habilidade_id)
    )
    """)

    # =========================
    # ÍNDICES (Performance)
    # =========================

    cursor.execute("CREATE INDEX IF NOT EXISTS idx_habilidade_codigo ON habilidades(codigo)")
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_relacoes_ano ON relacoes(ano_id)")
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_relacoes_componente ON relacoes(componente_id)")
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_proj_hab_projeto ON projeto_habilidades(projeto_id)")

    conn.commit()
    conn.close()
