"""Camada Model: dados, regras estruturais e persistência JSON."""
import json
from pathlib import Path
from datetime import datetime

ARQUIVO = Path(__file__).with_name("dados_labcontrol.json")

def carregar_dados():
    if not ARQUIVO.exists():
        return {"equipamentos": [], "emprestimos": [], "reservas": [], "proximo_id": 1}
    try:
        with ARQUIVO.open("r", encoding="utf-8") as arquivo:
            dados = json.load(arquivo)
        dados.setdefault("equipamentos", [])
        dados.setdefault("emprestimos", [])
        dados.setdefault("reservas", [])
        dados.setdefault("proximo_id", 1)
        return dados
    except (json.JSONDecodeError, OSError):
        # Não sobrescreve silenciosamente um arquivo corrompido.
        raise RuntimeError("Não foi possível ler dados_labcontrol.json. Verifique o arquivo.")

def salvar_dados(dados):
    temporario = ARQUIVO.with_suffix(".tmp")
    with temporario.open("w", encoding="utf-8") as arquivo:
        json.dump(dados, arquivo, ensure_ascii=False, indent=4)
    temporario.replace(ARQUIVO)

def proximo_id(dados):
    identificador = dados["proximo_id"]
    dados["proximo_id"] += 1
    return identificador

def criar_equipamento(dados, registro):
    registro = dict(registro)
    registro["id"] = proximo_id(dados)
    registro.setdefault("status", "Disponível")
    registro.setdefault("historico_ids", [])
    dados["equipamentos"].append(registro)
    return registro

def listar_equipamentos(dados):
    return sorted(dados["equipamentos"], key=lambda item: item["id"])

def buscar_equipamento(dados, identificador):
    return next((e for e in dados["equipamentos"] if e["id"] == identificador), None)

def atualizar_equipamento(dados, identificador, alteracoes):
    equipamento = buscar_equipamento(dados, identificador)
    if not equipamento:
        return None
    equipamento.update(alteracoes)
    return equipamento

def excluir_equipamento(dados, identificador):
    equipamento = buscar_equipamento(dados, identificador)
    if not equipamento:
        return False
    if equipamento["status"] == "Emprestado":
        return False
    dados["equipamentos"].remove(equipamento)
    return True

def criar_emprestimo(dados, equipamento, responsavel, tipo_responsavel, data_emprestimo, previsao):
    emprestimo = {
        "id": proximo_id(dados),
        "equipamento_id": equipamento["id"],
        "patrimonio": equipamento["patrimonio"],
        "equipamento": equipamento["nome"],
        "responsavel": responsavel,
        "tipo_responsavel": tipo_responsavel,
        "data_emprestimo": data_emprestimo,
        "previsao_devolucao": previsao,
        "data_devolucao": None,
        "status": "Em andamento",
        "observacao_devolucao": ""
    }
    dados["emprestimos"].append(emprestimo)
    equipamento["status"] = "Emprestado"
    equipamento["responsavel_atual"] = responsavel
    equipamento["historico_ids"].append(emprestimo["id"])
    return emprestimo

def listar_emprestimos(dados):
    return sorted(dados["emprestimos"], key=lambda item: item["id"], reverse=True)

def buscar_emprestimo_ativo(dados, equipamento_id):
    return next((e for e in dados["emprestimos"]
                 if e["equipamento_id"] == equipamento_id and e["status"] == "Em andamento"), None)

def registrar_devolucao(dados, emprestimo, data_devolucao, condicao, observacao=""):
    emprestimo["data_devolucao"] = data_devolucao
    emprestimo["status"] = "Devolvido"
    emprestimo["observacao_devolucao"] = observacao
    equipamento = buscar_equipamento(dados, emprestimo["equipamento_id"])
    if equipamento:
        equipamento["responsavel_atual"] = ""
        equipamento["condicao"] = condicao
        equipamento["status"] = "Disponível" if condicao == "Bom" else "Manutenção"
    return emprestimo

def criar_reserva(dados, equipamento, responsavel, tipo_responsavel, data_reserva):
    reserva = {
        "id": proximo_id(dados),
        "equipamento_id": equipamento["id"],
        "equipamento": equipamento["nome"],
        "responsavel": responsavel,
        "tipo_responsavel": tipo_responsavel,
        "data_reserva": data_reserva,
        "status": "Pendente"
    }
    dados["reservas"].append(reserva)
    equipamento["status"] = "Reservado"
    return reserva

def listar_reservas(dados):
    return sorted(dados["reservas"], key=lambda item: item["id"], reverse=True)

def atualizar_status_reserva(reserva, status):
    reserva["status"] = status

def equipamentos_atrasados(dados):
    hoje = datetime.now().date()
    atrasados = []
    for emprestimo in dados["emprestimos"]:
        if emprestimo["status"] == "Em andamento":
            previsao = datetime.strptime(emprestimo["previsao_devolucao"], "%d/%m/%Y").date()
            if previsao < hoje:
                atrasados.append(emprestimo)
    return atrasados
