import sqlite3
from datetime import datetime

DB_NAME = "suporte.db"


def conectar():
    return sqlite3.connect(DB_NAME)


def inicializar_bd():
    with conectar() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS utilizadores (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL,
                role TEXT NOT NULL CHECK(role IN ('admin', 'tecnico', 'normal'))
            )
        """)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS tickets (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                titulo TEXT NOT NULL,
                descricao TEXT NOT NULL,
                prioridade TEXT NOT NULL DEFAULT 'Média',
                estado TEXT NOT NULL DEFAULT 'Aberto',
                criado_por TEXT NOT NULL,
                data_criacao TEXT NOT NULL
            )
        """)
        cursor.execute(
            "INSERT OR IGNORE INTO utilizadores (username, password, role) VALUES (?, ?, ?)",
            ("admin", "admin123", "admin"),
        )
        conn.commit()


def criar_utilizador(username, password, role="normal"):
    username = username.strip()
    password = password.strip()
    if not username or not password:
        return False, "Preenche o utilizador e a palavra-passe."
    try:
        with conectar() as conn:
            conn.execute(
                "INSERT INTO utilizadores (username, password, role) VALUES (?, ?, ?)",
                (username, password, role),
            )
            conn.commit()
        return True, f"Conta ({role}) criada com sucesso."
    except sqlite3.IntegrityError:
        return False, "Esse nome de utilizador já existe."


def autenticar(username, password):
    with conectar() as conn:
        cursor = conn.cursor()
        cursor.execute(
            "SELECT id, username, role FROM utilizadores WHERE username = ? AND password = ?",
            (username.strip(), password.strip()),
        )
        return cursor.fetchone()


def listar_tecnicos():
    with conectar() as conn:
        cursor = conn.cursor()
        cursor.execute(
            "SELECT id, username FROM utilizadores WHERE role = 'tecnico' ORDER BY id DESC"
        )
        return cursor.fetchall()


def criar_ticket(titulo, descricao, prioridade, criado_por):
    titulo = titulo.strip()
    descricao = descricao.strip()
    if not titulo or not descricao:
        return False, "Preenche o título e a descrição do ticket."
    data_atual = datetime.now().strftime("%Y-%m-%d %H:%M")
    with conectar() as conn:
        conn.execute(
            """
            INSERT INTO tickets (titulo, descricao, prioridade, estado, criado_por, data_criacao)
            VALUES (?, ?, ?, 'Aberto', ?, ?)
            """,
            (titulo, descricao, prioridade, criado_por, data_atual),
        )
        conn.commit()
    return True, "Ticket criado com sucesso."


def listar_tickets(username, role):
    with conectar() as conn:
        cursor = conn.cursor()
        if role == "normal":
            cursor.execute(
                """
                SELECT id, titulo, prioridade, estado, criado_por, data_criacao, descricao
                FROM tickets WHERE criado_por = ? ORDER BY id DESC
                """,
                (username,),
            )
        else:
            cursor.execute(
                """
                SELECT id, titulo, prioridade, estado, criado_por, data_criacao, descricao
                FROM tickets ORDER BY id DESC
                """
            )
        return cursor.fetchall()


def atualizar_estado_ticket(ticket_id, novo_estado):
    with conectar() as conn:
        conn.execute(
            "UPDATE tickets SET estado = ? WHERE id = ?",
            (novo_estado, ticket_id),
        )
        conn.commit()