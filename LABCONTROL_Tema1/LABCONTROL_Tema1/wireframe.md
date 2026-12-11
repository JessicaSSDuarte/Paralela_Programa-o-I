# Wireframe — LABCONTROL

## Tela 1 — Painel principal

```text
╔══════════════════════════════════════════════════════════════╗
║                 LABCONTROL • IF BAIANO                       ║
║       Gestão de Equipamentos e Empréstimos                    ║
╚══════════════════════════════════════════════════════════════╝

  PAINEL PRINCIPAL
  [1] Cadastrar equipamento
  [2] Consultar/listar equipamentos
  [3] Atualizar equipamento
  [4] Excluir equipamento
  [5] Registrar empréstimo
  [6] Registrar devolução
  [7] Consultar empréstimos e histórico
  [8] Criar reserva
  [9] Consultar reservas
  [10] Relatórios do laboratório
  [0] Sair do sistema

  Escolha uma opção: _
```

## Tela 2 — Cadastro de equipamento

```text
┌────────────── NOVO EQUIPAMENTO ──────────────┐
│ Nome do equipamento: ______________________ │
│ Categoria: ________________________________ │
│ Patrimônio: _______________________________ │
│ Marca: ____________________________________ │
│ Modelo: ___________________________________ │
│ Número de série: __________________________ │
│ Localização: ______________________________ │
│ Condição (Bom/Regular): ___________________ │
│ Observações: ______________________________ │
│                                             │
│ [Salvar]  [Voltar]                           │
└─────────────────────────────────────────────┘
```

## Tela 3 — Consulta e catálogo

```text
Pesquisar por nome, patrimônio ou categoria: __________

ID | PATRIMÔNIO | EQUIPAMENTO | CATEGORIA | STATUS | CONDIÇÃO
01 | IFB-001    | Notebook    | Notebook  | Disponível | Bom
02 | IFB-002    | Projetor    | Projetor  | Emprestado | Bom
03 | IFB-003    | Kit Arduino | Robótica  | Manutenção| Regular
```

## Tela 4 — Empréstimo

```text
┌────────────── REGISTRAR EMPRÉSTIMO ──────────────┐
│ ID do equipamento: ___________________________ │
│ Responsável: __________________________________ │
│ Vínculo: [Estudante / Professor / Servidor]     │
│ Data do empréstimo: ____/____/________          │
│ Previsão de devolução: ____/____/________       │
│                                                 │
│ [Validar disponibilidade] [Confirmar] [Voltar] │
└─────────────────────────────────────────────────┘
```

## Tela 5 — Devolução

```text
┌──────────────── REGISTRAR DEVOLUÇÃO ───────────────┐
│ Empréstimo: ______________________________________ │
│ Data da devolução: ____/____/________               │
│ Condição: [Bom / Regular / Danificado]              │
│ Observação: ______________________________________ │
│                                                     │
│ [Confirmar devolução] [Voltar]                      │
└─────────────────────────────────────────────────────┘
```

## Identidade visual sugerida

- Ciano/azul: títulos e informações.
- Verde: operações concluídas e equipamentos disponíveis.
- Amarelo: alertas e reservas.
- Vermelho: erros, bloqueios e atrasos.
