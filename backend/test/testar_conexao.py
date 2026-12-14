import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.conexao_banco_dados import ConexaoBancoDados


def testar_conexao():
    try:
        with ConexaoBancoDados() as banco:
            resultado = banco.executar_consulta("SELECT 1")
    except Exception as erro:
        print("Falha ao conectar no banco:")
        print(erro)
        return

    print("Conexão com o banco estabelecida com sucesso.")
    print(f"Resultado do teste: {resultado}")


if __name__ == "__main__":
    testar_conexao()
