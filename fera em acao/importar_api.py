import requests
import re
from database import connect

API_URL = "https://cientificar1992.pythonanywhere.com/bncc_fundamental/"


def extrair_codigo(texto):
    match = re.search(r"\((.*?)\)", texto)
    return match.group(1) if match else None


def importar():
    response = requests.get(API_URL)
    dados = response.json()

    conn = connect()
    cursor = conn.cursor()

    for disciplina_key, disciplina_val in dados.items():

        nome_disciplina = disciplina_val["nome_disciplina"]

        # Inserir componente
        cursor.execute(
            "INSERT OR IGNORE INTO componentes (nome) VALUES (?)",
            (nome_disciplina,)
        )

        cursor.execute(
            "SELECT id FROM componentes WHERE nome = ?",
            (nome_disciplina,)
        )
        componente_id = cursor.fetchone()[0]

        # Percorrer anos
        for ano in disciplina_val["ano"]:

            nome_ano = ano["nome_ano"]

            # Se vier lista
            if isinstance(nome_ano, list):
                nome_ano = nome_ano[0]

            # Inserir ano
            cursor.execute(
                "INSERT OR IGNORE INTO anos (nome) VALUES (?)",
                (nome_ano,)
            )

            cursor.execute(
                "SELECT id FROM anos WHERE nome = ?",
                (nome_ano,)
            )
            ano_id = cursor.fetchone()[0]

            # Percorrer unidades
            for unidade in ano["unidades_tematicas"]:
                for objeto in unidade["objeto_conhecimento"]:
                    for habilidade in objeto["habilidades"]:

                        texto_habilidade = habilidade["nome_habilidade"]
                        codigo = extrair_codigo(texto_habilidade)

                        # Inserir habilidade
                        cursor.execute(
                            "INSERT OR IGNORE INTO habilidades (codigo, descricao) VALUES (?, ?)",
                            (codigo, texto_habilidade)
                        )

                        cursor.execute(
                            "SELECT id FROM habilidades WHERE codigo = ?",
                            (codigo,)
                        )
                        habilidade_id = cursor.fetchone()[0]

                        # Criar relação
                        cursor.execute("""
                            INSERT OR IGNORE INTO relacoes 
                            (habilidade_id, ano_id, componente_id)
                            VALUES (?, ?, ?)
                        """, (habilidade_id, ano_id, componente_id))

    conn.commit()
    conn.close()
    print("Importação finalizada 🚀")


if __name__ == "__main__":
    importar()
