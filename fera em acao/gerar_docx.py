from docx import Document
from database import connect


def gerar_documento(projeto_id):

    conn = connect()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM projetos WHERE id = ?", (projeto_id,))
    projeto = cursor.fetchone()

    cursor.execute("""
        SELECT h.codigo, h.descricao
        FROM habilidades h
        JOIN projeto_habilidades ph ON h.id = ph.habilidade_id
        WHERE ph.projeto_id = ?
    """, (projeto_id,))
    
    habilidades = cursor.fetchall()

    conn.close()

    doc = Document()

    # Cabeçalho
    doc.add_heading("PROJETO FERA EM AÇÃO", level=1)
    doc.add_paragraph(f"ATIVIDADE: {projeto[2]}")
    doc.add_paragraph(f"DATA: {projeto[3]}")
    doc.add_paragraph(f"TURMA: {projeto[4]}")
    doc.add_paragraph(f"SALA: {projeto[5]}")
    doc.add_paragraph(f"DISCIPLINAS: {projeto[6]}")

    doc.add_heading("COMPETÊNCIAS E HABILIDADES:", level=2)
    for codigo, descricao in habilidades:
        doc.add_paragraph(f"({codigo}) {descricao}")

    doc.add_heading("OBJETIVOS:", level=2)
    doc.add_paragraph(projeto[7])

    doc.add_heading("PROFESSORES:", level=2)
    doc.add_paragraph(projeto[8])

    doc.add_heading("METODOLOGIA ATIVA:", level=2)
    doc.add_paragraph(projeto[9])

    doc.add_heading("MATERIAIS:", level=2)
    doc.add_paragraph(projeto[10])

    doc.add_heading("LINKS:", level=2)
    doc.add_paragraph(projeto[11])

    doc.add_heading("DESCRIÇÃO DA ATIVIDADE:", level=2)
    doc.add_paragraph(projeto[12])

    doc.add_heading("DEVOLUTIVA:", level=2)
    doc.add_paragraph(projeto[13])

    doc.add_heading("AJUSTES:", level=2)
    doc.add_paragraph(projeto[14])

    nome_arquivo = f"Projeto_{projeto_id}.docx"
    doc.save(nome_arquivo)

    print("Documento criado com sucesso 🚀")
