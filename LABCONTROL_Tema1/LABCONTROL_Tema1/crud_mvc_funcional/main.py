"""Ponto de entrada do LABCONTROL."""
import model
import controller
import view

def main():
    try:
        dados = model.carregar_dados()
    except RuntimeError as erro:
        view.mensagem(str(erro), "erro")
        return
    view.mensagem("Base de dados carregada. Bem-vindo ao LABCONTROL!", "sucesso")
    controller.executar(dados)

if __name__ == "__main__":
    main()
