"""Camada View: menus, entradas e apresentação no terminal."""

def colorir(texto, cor="branco", fundo=None, estilo=None):
    cores = {"preto": 30, "vermelho": 31, "verde": 32, "amarelo": 33,
             "azul": 34, "magenta": 35, "ciano": 36, "branco": 37}
    fundos = {"preto": 40, "vermelho": 41, "verde": 42, "amarelo": 43,
              "azul": 44, "magenta": 45, "ciano": 46, "branco": 47}
    estilos = {"normal": 0, "negrito": 1, "sublinhado": 4}
    codigos = []
    if estilo in estilos:
        codigos.append(str(estilos[estilo]))
    if cor in cores:
        codigos.append(str(cores[cor]))
    if fundo in fundos:
        codigos.append(str(fundos[fundo]))
    sequencia = ";".join(codigos)
    return f"\033[{sequencia}m{texto}\033[0m" if sequencia else texto

def cabecalho():
    print("\\n" + colorir("╔══════════════════════════════════════════════════════════════╗", "ciano"))
    print(colorir("║                 LABCONTROL • IF BAIANO                       ║", "ciano", estilo="negrito"))
    print(colorir("║       Gestão de Equipamentos e Empréstimos                    ║", "ciano"))
    print(colorir("╚══════════════════════════════════════════════════════════════╝", "ciano"))

def menu_principal():
    cabecalho()
    print(colorir("  PAINEL PRINCIPAL", "amarelo", estilo="negrito"))
    opcoes = [
        ("1", "Cadastrar equipamento"), ("2", "Consultar/listar equipamentos"),
        ("3", "Atualizar equipamento"), ("4", "Excluir equipamento"),
        ("5", "Registrar empréstimo"), ("6", "Registrar devolução"),
        ("7", "Consultar empréstimos e histórico"), ("8", "Criar reserva"),
        ("9", "Consultar reservas"), ("10", "Relatórios do laboratório"),
        ("0", "Sair do sistema")
    ]
    for numero, descricao in opcoes:
        print(f"  {colorir(numero.rjust(2), 'ciano')}  {descricao}")
    return input("\\nEscolha uma opção: ").strip()

def pedir_equipamento():
    print(colorir("\\n--- NOVO EQUIPAMENTO ---", "azul", estilo="negrito"))
    return {
        "nome": input("Nome do equipamento: ").strip(),
        "categoria": input("Categoria (Notebook/Projetor/Cabo/Robótica/Outro): ").strip(),
        "patrimonio": input("Número de patrimônio: ").strip().upper(),
        "marca": input("Marca: ").strip(),
        "modelo": input("Modelo: ").strip(),
        "numero_serie": input("Número de série (opcional): ").strip(),
        "localizacao": input("Localização no laboratório: ").strip(),
        "condicao": input("Condição (Bom/Regular): ").strip().title(),
        "observacoes": input("Observações (opcional): ").strip(),
        "responsavel_atual": ""
    }

def pedir_id(mensagem="Informe o ID: "):
    return input(mensagem).strip()

def mostrar_equipamentos(equipamentos):
    if not equipamentos:
        print(colorir("Nenhum equipamento encontrado.", "amarelo")); return
    print("\\n" + colorir("ID | PATRIMÔNIO | EQUIPAMENTO | CATEGORIA | STATUS | CONDIÇÃO", "ciano", estilo="negrito"))
    print("-" * 82)
    for e in equipamentos:
        status = e["status"]
        cor = "verde" if status == "Disponível" else ("vermelho" if status == "Emprestado" else "amarelo")
        print(f'{e["id"]:>2} | {e["patrimonio"]:<10} | {e["nome"][:20]:<20} | {e["categoria"][:12]:<12} | {colorir(status, cor):<20} | {e["condicao"]}')

def mostrar_detalhes(e):
    if not e:
        print(colorir("Registro não encontrado.", "vermelho")); return
    for chave, valor in e.items():
        if chave != "historico_ids":
            print(f"{chave.replace('_', ' ').title():22}: {valor}")

def pedir_responsavel():
    print(colorir("\\n--- RESPONSÁVEL ---", "azul", estilo="negrito"))
    return input("Nome completo: ").strip(), input("Vínculo (Estudante/Professor/Servidor): ").strip().title()

def pedir_datas():
    return input("Data do empréstimo (DD/MM/AAAA): ").strip(), input("Previsão de devolução (DD/MM/AAAA): ").strip()

def pedir_devolucao():
    data = input("Data da devolução (DD/MM/AAAA): ").strip()
    condicao = input("Condição na devolução (Bom/Regular/Danificado): ").strip().title()
    observacao = input("Observação sobre a devolução: ").strip()
    return data, condicao, observacao

def pedir_atualizacao():
    print("Deixe em branco o campo que não deseja alterar.")
    return {
        "nome": input("Novo nome: ").strip(),
        "categoria": input("Nova categoria: ").strip(),
        "marca": input("Nova marca: ").strip(),
        "modelo": input("Novo modelo: ").strip(),
        "localizacao": input("Nova localização: ").strip(),
        "observacoes": input("Novas observações: ").strip()
    }

def mensagem(texto, tipo="info"):
    cores = {"sucesso": "verde", "erro": "vermelho", "alerta": "amarelo", "info": "ciano"}
    print(colorir(f"\\n{texto}", cores.get(tipo, "branco"), estilo="negrito"))

def pausar():
    input("\\nPressione ENTER para continuar...")
