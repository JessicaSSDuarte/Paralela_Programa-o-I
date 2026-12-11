"""Camada Controller: fluxo da aplicação e regras de negócio."""
from datetime import datetime
import model
import view

def data_valida(texto):
    try:
        return datetime.strptime(texto, "%d/%m/%Y").date()
    except ValueError:
        return None

def executar(dados):
    while True:
        opcao = view.menu_principal()
        try:
            if opcao == "1":
                registro = view.pedir_equipamento()
                obrigatorios = ("nome", "categoria", "patrimonio", "localizacao")
                if any(not registro[c] for c in obrigatorios):
                    raise ValueError("Preencha nome, categoria, patrimônio e localização.")
                if registro["condicao"] not in ("Bom", "Regular"):
                    raise ValueError("Condição inicial deve ser Bom ou Regular.")
                if any(e["patrimonio"] == registro["patrimonio"] for e in dados["equipamentos"]):
                    raise ValueError("Já existe equipamento cadastrado com esse patrimônio.")
                criado = model.criar_equipamento(dados, registro)
                model.salvar_dados(dados)
                view.mensagem(f'Equipamento cadastrado com sucesso! ID: {criado["id"]}', "sucesso")

            elif opcao == "2":
                filtro = input("Pesquisar por nome, patrimônio ou categoria (ENTER para todos): ").strip().lower()
                lista = model.listar_equipamentos(dados)
                if filtro:
                    lista = [e for e in lista if filtro in e["nome"].lower()
                             or filtro in e["patrimonio"].lower() or filtro in e["categoria"].lower()]
                view.mostrar_equipamentos(lista)

            elif opcao == "3":
                identificador = int(view.pedir_id())
                equipamento = model.buscar_equipamento(dados, identificador)
                if not equipamento: raise ValueError("ID não encontrado.")
                alteracoes = {k: v for k, v in view.pedir_atualizacao().items() if v}
                if alteracoes:
                    model.atualizar_equipamento(dados, identificador, alteracoes)
                    model.salvar_dados(dados)
                    view.mensagem("Cadastro atualizado.", "sucesso")
                else:
                    view.mensagem("Nenhuma alteração informada.", "alerta")

            elif opcao == "4":
                identificador = int(view.pedir_id())
                equipamento = model.buscar_equipamento(dados, identificador)
                if not equipamento: raise ValueError("ID não encontrado.")
                if equipamento["status"] == "Emprestado":
                    raise ValueError("Exclusão bloqueada: equipamento ainda não foi devolvido.")
                if equipamento["status"] == "Reservado":
                    raise ValueError("Cancele a reserva antes de excluir o equipamento.")
                if input(f'Confirma excluir {equipamento["nome"]}? (S/N): ').strip().upper() == "S":
                    model.excluir_equipamento(dados, identificador)
                    model.salvar_dados(dados)
                    view.mensagem("Equipamento excluído.", "sucesso")

            elif opcao == "5":
                view.mostrar_equipamentos(model.listar_equipamentos(dados))
                identificador = int(view.pedir_id("ID do equipamento para empréstimo: "))
                equipamento = model.buscar_equipamento(dados, identificador)
                if not equipamento: raise ValueError("Equipamento não encontrado.")
                if equipamento["status"] != "Disponível":
                    raise ValueError(f'Empréstimo não permitido. Status atual: {equipamento["status"]}.')
                responsavel, vinculo = view.pedir_responsavel()
                if not responsavel or vinculo not in ("Estudante", "Professor", "Servidor"):
                    raise ValueError("Informe o nome e um vínculo válido.")
                inicio_txt, previsao_txt = view.pedir_datas()
                inicio, previsao = data_valida(inicio_txt), data_valida(previsao_txt)
                if not inicio or not previsao: raise ValueError("Data inválida. Use DD/MM/AAAA.")
                if previsao < inicio: raise ValueError("A previsão não pode ser anterior ao empréstimo.")
                if inicio > datetime.now().date(): raise ValueError("A data do empréstimo não pode estar no futuro.")
                emprestimo = model.criar_emprestimo(dados, equipamento, responsavel, vinculo, inicio_txt, previsao_txt)
                model.salvar_dados(dados)
                view.mensagem(f'Empréstimo #{emprestimo["id"]} registrado para {responsavel}.', "sucesso")

            elif opcao == "6":
                ativos = [e for e in model.listar_emprestimos(dados) if e["status"] == "Em andamento"]
                if not ativos:
                    view.mensagem("Não existem empréstimos em aberto.", "alerta")
                else:
                    for e in ativos:
                        print(f'ID empréstimo: {e["id"]} | {e["equipamento"]} | {e["responsavel"]} | Devolver até: {e["previsao_devolucao"]}')
                    emprestimo_id = int(view.pedir_id("ID do empréstimo: "))
                    emprestimo = next((e for e in ativos if e["id"] == emprestimo_id), None)
                    if not emprestimo: raise ValueError("Empréstimo ativo não encontrado.")
                    data_txt, condicao, observacao = view.pedir_devolucao()
                    data = data_valida(data_txt)
                    if not data: raise ValueError("Data de devolução inválida.")
                    if data < data_valida(emprestimo["data_emprestimo"]): raise ValueError("Devolução anterior ao empréstimo.")
                    if condicao not in ("Bom", "Regular", "Danificado"): raise ValueError("Condição inválida.")
                    model.registrar_devolucao(dados, emprestimo, data_txt, condicao, observacao)
                    model.salvar_dados(dados)
                    view.mensagem("Devolução registrada. O status do equipamento foi atualizado.", "sucesso")

            elif opcao == "7":
                for e in model.listar_emprestimos(dados):
                    print(f'#{e["id"]} | {e["equipamento"]} | {e["responsavel"]} | {e["data_emprestimo"]} → {e["previsao_devolucao"]} | {e["status"]}')
                if not dados["emprestimos"]: view.mensagem("Histórico ainda vazio.", "alerta")

            elif opcao == "8":
                view.mostrar_equipamentos(model.listar_equipamentos(dados))
                identificador = int(view.pedir_id("ID do equipamento para reservar: "))
                equipamento = model.buscar_equipamento(dados, identificador)
                if not equipamento: raise ValueError("Equipamento não encontrado.")
                if equipamento["status"] != "Disponível": raise ValueError("Somente equipamentos disponíveis podem ser reservados.")
                responsavel, vinculo = view.pedir_responsavel()
                if not responsavel or vinculo not in ("Estudante", "Professor", "Servidor"):
                    raise ValueError("Responsável ou vínculo inválido.")
                data_txt = input("Data desejada para retirada (DD/MM/AAAA): ").strip()
                data = data_valida(data_txt)
                if not data or data < datetime.now().date(): raise ValueError("Informe uma data válida, igual ou posterior a hoje.")
                reserva = model.criar_reserva(dados, equipamento, responsavel, vinculo, data_txt)
                model.salvar_dados(dados)
                view.mensagem(f'Reserva #{reserva["id"]} criada.', "sucesso")

            elif opcao == "9":
                reservas = model.listar_reservas(dados)
                for r in reservas:
                    print(f'#{r["id"]} | {r["equipamento"]} | {r["responsavel"]} | {r["data_reserva"]} | {r["status"]}')
                if not reservas: view.mensagem("Nenhuma reserva cadastrada.", "alerta")
                else:
                    acao = input("Digite o ID de uma reserva para cancelar ou ENTER para voltar: ").strip()
                    if acao:
                        reserva = next((r for r in reservas if r["id"] == int(acao) and r["status"] == "Pendente"), None)
                        if not reserva: raise ValueError("Reserva pendente não encontrada.")
                        model.atualizar_status_reserva(reserva, "Cancelada")
                        equipamento = model.buscar_equipamento(dados, reserva["equipamento_id"])
                        if equipamento and equipamento["status"] == "Reservado": equipamento["status"] = "Disponível"
                        model.salvar_dados(dados)
                        view.mensagem("Reserva cancelada.", "sucesso")

            elif opcao == "10":
                equipamentos = model.listar_equipamentos(dados)
                atrasados = model.equipamentos_atrasados(dados)
                contagem = {s: sum(1 for e in equipamentos if e["status"] == s)
                            for s in ("Disponível", "Emprestado", "Reservado", "Manutenção")}
                print(view.colorir("\\n===== RELATÓRIO DO LABORATÓRIO =====", "ciano", estilo="negrito"))
                print(f"Total de equipamentos: {len(equipamentos)}")
                for status, total in contagem.items(): print(f"{status}: {total}")
                print(f"Empréstimos em aberto: {sum(1 for e in dados['emprestimos'] if e['status'] == 'Em andamento')}")
                print(view.colorir(f"Empréstimos atrasados: {len(atrasados)}", "vermelho" if atrasados else "verde"))
                for e in atrasados: print(f'  • {e["equipamento"]} — {e["responsavel"]} — prazo {e["previsao_devolucao"]}')

            elif opcao == "0":
                view.mensagem("Sistema encerrado. Até mais!", "sucesso")
                break
            else:
                view.mensagem("Opção inexistente. Escolha uma opção do menu.", "erro")

        except ValueError as erro:
            view.mensagem(str(erro) or "Valor inválido.", "erro")
        except (TypeError, KeyError) as erro:
            view.mensagem(f"Entrada ou registro inconsistente: {erro}", "erro")
        except Exception as erro:
            view.mensagem(f"Não foi possível concluir a operação: {erro}", "erro")
        view.pausar()
