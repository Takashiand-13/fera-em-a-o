import flet as ft
from database import create_tables, connect
from gerar_docx import gerar_documento
from importar_api import importar

def main(page: ft.Page):
    page.title = "Sistema BNCC"
    page.window_width = 900
    page.window_height = 800
    page.scroll = ft.ScrollMode.AUTO

    create_tables()

    # =========================
    # 1. DEFINA OS CAMPOS PRIMEIRO
    # =========================
    titulo = ft.TextField(label="Título do Projeto", width=600)
    atividade = ft.TextField(label="Atividade", width=600)
    data = ft.TextField(label="Data", width=600)
    turma = ft.TextField(label="Turma", width=600)
    sala = ft.TextField(label="Sala", width=600)
    disciplinas = ft.TextField(label="Disciplinas", width=600)
    objetivos = ft.TextField(label="Objetivos", multiline=True, width=600)
    professores = ft.TextField(label="Professores", width=600)
    metodologia = ft.TextField(label="Metodologia", multiline=True, width=600)
    materiais = ft.TextField(label="Materiais", multiline=True, width=600)
    links = ft.TextField(label="Links", multiline=True, width=600)
    descricao = ft.TextField(label="Descrição", multiline=True, width=600)
    devolutiva = ft.TextField(label="Devolutiva", multiline=True, width=600)
    ajustes = ft.TextField(label="Ajustes", multiline=True, width=600)

    projeto_id_atual = {"id": None}

    # =========================
    # 2. MONTE O LAYOUT CENTRALIZADO
    # =========================
    # Usamos uma Column com horizontal_alignment para centralizar os itens
    layout_campos = ft.Column(
        controls=[
            ft.Text("CRIAR PROJETO", size=22, weight="bold"),
            titulo, atividade, data, turma, sala,
            disciplinas, objetivos, professores,
            metodologia, materiais, links,
            descricao, devolutiva, ajustes,
            ft.ElevatedButton("Criar Projeto", on_click=lambda e: criar_projeto(e)),
        ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER, # Centraliza horizontalmente
        alignment=ft.MainAxisAlignment.CENTER # Centraliza verticalmente se houver espaço
    )

    # O Container garante que a coluna ocupe a largura total da página
    container_centralizado = ft.Container(
        content=layout_campos,
        alignment=ft.alignment.center,
        padding=20
    )

    # =========================
    # DROPDOWNS BNCC
    # =========================

    habilidade_dropdown = ft.Dropdown(label="Selecionar Habilidade")

    habilidades_selecionadas = ft.Column()

    # =========================
    # FUNÇÕES
    # =========================

    def atualizar_habilidades():
        conn = connect()
        cursor = conn.cursor()
        cursor.execute("SELECT id, codigo FROM habilidades ORDER BY codigo")
        habilidade_dropdown.options = [
            ft.dropdown.Option(str(row[0]), row[1])
            for row in cursor.fetchall()
        ]
        conn.close()
        page.update()

    def importar_bncc(e):
        importar()
        atualizar_habilidades()
        page.snack_bar = ft.SnackBar(ft.Text("BNCC importada com sucesso 🚀"))
        page.snack_bar.open = True
        page.update()

    def criar_projeto(e):
        conn = connect()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO projetos (
                titulo, atividade, data, turma, sala,
                disciplinas, objetivos, professores,
                metodologia, materiais, links,
                descricao, devolutiva, ajustes
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            titulo.value, atividade.value, data.value,
            turma.value, sala.value, disciplinas.value,
            objetivos.value, professores.value,
            metodologia.value, materiais.value,
            links.value, descricao.value,
            devolutiva.value, ajustes.value
        ))

        conn.commit()
        projeto_id_atual["id"] = cursor.lastrowid
        conn.close()

        page.snack_bar = ft.SnackBar(ft.Text(f"Projeto criado ID {projeto_id_atual['id']}"))
        page.snack_bar.open = True
        page.update()

    def adicionar_habilidade(e):
        if not projeto_id_atual["id"]:
            page.snack_bar = ft.SnackBar(ft.Text("Crie o projeto primeiro!"))
            page.snack_bar.open = True
            page.update()
            return

        habilidade_id = habilidade_dropdown.value

        conn = connect()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO projeto_habilidades (projeto_id, habilidade_id)
            VALUES (?, ?)
        """, (projeto_id_atual["id"], habilidade_id))

        conn.commit()

        cursor.execute("SELECT codigo FROM habilidades WHERE id = ?", (habilidade_id,))
        codigo = cursor.fetchone()[0]
        conn.close()

        habilidades_selecionadas.controls.append(ft.Text(codigo))
        page.update()

    def gerar_docx_projeto(e):
        if not projeto_id_atual["id"]:
            page.snack_bar = ft.SnackBar(ft.Text("Crie o projeto primeiro!"))
            page.snack_bar.open = True
            page.update()
            return

        gerar_documento(projeto_id_atual["id"])
        page.snack_bar = ft.SnackBar(ft.Text("DOCX gerado com sucesso 📄"))
        page.snack_bar.open = True
        page.update()

    # =========================
    # LAYOUT
    # =========================

    page.add(
        ft.Text("IMPORTAÇÃO BNCC", size=22, weight="bold"),
        ft.ElevatedButton("Importar BNCC da API", on_click=importar_bncc),

        ft.Divider(),

        ft.Text("CRIAR PROJETO", size=22, weight="bold"),

        titulo, atividade, data, turma, sala,
        disciplinas, objetivos, professores,
        metodologia, materiais, links,
        descricao, devolutiva, ajustes,

        ft.ElevatedButton("Criar Projeto", on_click=criar_projeto),

        ft.Divider(),

        ft.Text("ADICIONAR HABILIDADES", size=22, weight="bold"),
        habilidade_dropdown,
        ft.ElevatedButton("Adicionar Habilidade ao Projeto", on_click=adicionar_habilidade),
        habilidades_selecionadas,

        ft.Divider(),

        ft.ElevatedButton("Gerar DOCX", on_click=gerar_docx_projeto)
    )

    atualizar_habilidades()

ft.app(target=main)
