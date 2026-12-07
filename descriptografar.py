from pathlib import Path
import sys

from cryptography.fernet import Fernet, InvalidToken


def main():
    pasta = Path(__file__).resolve().parent
    amostra = pasta / "amostras" / "dados_ficticios.fernet"
    chave = pasta / "amostras" / "chave_demonstracao.key"
    destino = pasta / "dados_restaurados.txt"

    try:
        dados = Fernet(chave.read_bytes()).decrypt(amostra.read_bytes())
        with destino.open("xb") as arquivo:
            arquivo.write(dados)
    except InvalidToken:
        print("InvalidToken: a chave não corresponde à amostra ou a amostra foi alterada.")
        return 1
    except FileExistsError:
        print(f"A cópia restaurada já existe: {destino}")
        return 1
    except (OSError, ValueError) as erro:
        print(f"Falha na recuperação: {erro}")
        return 1

    print(f"Arquivo restaurado com sucesso: {destino}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
