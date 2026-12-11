# LABCONTROL — Controle de Empréstimos do Laboratório de Informática

**Avaliação Paralela — Programação I | Técnico em Informática | IF Baiano — Campus Senhor do Bonfim**

## 1. Situação-problema escolhida

**Opção 1: Controle de Empréstimos de Equipamentos do Laboratório de Informática.**

O laboratório empresta notebooks, projetores, cabos e kits de robótica a estudantes, professores e servidores. O controle manual pode causar empréstimos duplicados, falta de identificação do responsável e dificuldade para localizar equipamentos atrasados. O LABCONTROL centraliza o cadastro, a disponibilidade, os empréstimos, as devoluções e o histórico em uma aplicação Python com persistência em JSON.

## 2. Objetivo geral

Desenvolver um sistema de terminal organizado em arquitetura MVC que permita administrar o ciclo de vida dos equipamentos e registrar suas movimentações, reduzindo erros operacionais e facilitando o acompanhamento pelo técnico responsável.

## 3. Usuários e atores

- **Técnico de laboratório (ator principal):** cadastra, consulta, atualiza e exclui equipamentos; registra empréstimos, devoluções e reservas; acompanha relatórios.
- **Estudante, professor ou servidor (beneficiário):** solicita o uso do equipamento e é identificado como responsável pelo empréstimo/reserva. Nesta versão, o registro é realizado pelo técnico, sem login individual.

## 4. Requisitos funcionais (RF)

| Código | Requisito |
|---|---|
| RF01 | Cadastrar equipamento com nome, categoria, patrimônio, marca, modelo, série, localização, condição e observações. |
| RF02 | Gerar identificador numérico único automaticamente. |
| RF03 | Consultar todos os equipamentos e pesquisar por nome, patrimônio ou categoria. |
| RF04 | Consultar os dados detalhados de um equipamento pelo identificador (estrutura disponível no Model). |
| RF05 | Atualizar informações cadastrais do equipamento sem alterar seu histórico. |
| RF06 | Excluir equipamento, desde que não esteja emprestado ou reservado. |
| RF07 | Registrar empréstimo com responsável, vínculo, data de retirada e previsão de devolução. |
| RF08 | Registrar devolução, data, condição e observação do estado do item. |
| RF09 | Manter histórico de empréstimos, inclusive após a devolução. |
| RF10 | Criar reserva para equipamento disponível, identificando solicitante e data desejada. |
| RF11 | Consultar e cancelar reservas pendentes. |
| RF12 | Identificar empréstimos vencidos automaticamente. |
| RF13 | Exibir relatório com totais por status, empréstimos em aberto e atrasados. |
| RF14 | Salvar automaticamente as alterações em arquivo JSON. |
| RF15 | Exibir mensagens coloridas de sucesso, alerta, erro e informação. |
| RF16 | Tratar entradas inválidas sem encerrar inesperadamente o programa. |

## 5. Requisitos não funcionais (RNF)

| Código | Requisito |
|---|---|
| RNF01 | Utilizar Python 3 e arquitetura MVC funcional. |
| RNF02 | Separar responsabilidades em `model.py`, `view.py`, `controller.py` e `main.py`. |
| RNF03 | Persistir os dados localmente em JSON, com codificação UTF-8. |
| RNF04 | Disponibilizar interface textual de fácil leitura, com cores ANSI. |
| RNF05 | Validar datas no formato DD/MM/AAAA e campos obrigatórios. |
| RNF06 | Não utilizar `input()` ou `print()` na camada Model. |
| RNF07 | Não acessar JSON nem implementar regras de negócio na camada View. |
| RNF08 | Manter o histórico de movimentações sem apagar empréstimos concluídos. |
| RNF09 | Utilizar identificadores únicos para equipamentos, empréstimos e reservas. |
| RNF10 | Preservar os dados existentes quando uma operação for inválida. |

## 6. Regras de negócio

1. Um equipamento só pode ser emprestado quando estiver com status **Disponível**.
2. Um equipamento emprestado não pode ser emprestado novamente.
3. Um equipamento emprestado não pode ser excluído.
4. Um equipamento reservado não pode ser emprestado nem excluído enquanto a reserva estiver pendente.
5. O patrimônio é obrigatório e não pode se repetir.
6. A previsão de devolução deve ser igual ou posterior à data do empréstimo.
7. A data de retirada não pode estar no futuro.
8. Só é possível registrar devolução de empréstimo em andamento.
9. A data de devolução não pode ser anterior à retirada.
10. A condição informada na devolução determina a disponibilidade: **Bom** libera o equipamento; **Regular** ou **Danificado** encaminha para **Manutenção**.
11. Somente equipamentos disponíveis podem receber reserva.
12. A reserva pendente bloqueia o equipamento até seu cancelamento. O sistema não implementa fila de espera nem confirmação automática da reserva.
13. Empréstimos cuja previsão já passou e que continuam em andamento aparecem como atrasados no relatório.

## 7. Arquitetura MVC

```text
crud_mvc_funcional/
├── model.py
├── view.py
├── controller.py
├── main.py
└── dados_labcontrol.json  (gerado automaticamente)
```

- **Model:** carrega/salva JSON e manipula equipamentos, empréstimos e reservas.
- **View:** apresenta menus, recebe entradas e exibe listagens e mensagens coloridas.
- **Controller:** coordena as camadas, valida os dados e aplica as regras de negócio.
- **Main:** carrega os dados e inicia o laço principal.

Fluxo: `Usuário → View → Controller → Model → JSON`. O retorno percorre as camadas para apresentar o resultado ao usuário.

## 8. Estrutura dos dados

### Equipamento
Cada equipamento possui `id`, `nome`, `categoria`, `patrimonio`, `marca`, `modelo`, `numero_serie`, `localizacao`, `condicao`, `observacoes`, `status`, `responsavel_atual` e `historico_ids`.

### Empréstimo
Cada movimentação registra `id`, `equipamento_id`, `patrimonio`, `equipamento`, `responsavel`, `tipo_responsavel`, `data_emprestimo`, `previsao_devolucao`, `data_devolucao`, `status` e `observacao_devolucao`.

### Reserva
Cada reserva registra `id`, `equipamento_id`, `equipamento`, `responsavel`, `tipo_responsavel`, `data_reserva` e `status`.

## 9. Como executar

1. Instale o Python 3.
2. Baixe ou clone o repositório.
3. Abra a pasta `crud_mvc_funcional` no VS Code.
4. Abra o terminal nessa pasta.
5. Execute:

```bash
python main.py
```

O arquivo `dados_labcontrol.json` será criado automaticamente na primeira execução, na mesma pasta dos arquivos Python. Não é necessário instalar bibliotecas externas.

## 10. Cenários de teste sugeridos

| Teste | Ação | Resultado esperado |
|---|---|---|
| CT01 | Cadastrar equipamento com dados válidos | Cadastro concluído e ID gerado |
| CT02 | Cadastrar patrimônio já existente | Erro; cadastro duplicado bloqueado |
| CT03 | Emprestar equipamento disponível | Status passa para Emprestado |
| CT04 | Tentar emprestar novamente o mesmo item | Operação bloqueada |
| CT05 | Tentar excluir equipamento emprestado | Exclusão bloqueada |
| CT06 | Devolver item em condição Bom | Status passa para Disponível |
| CT07 | Devolver item Danificado | Status passa para Manutenção |
| CT08 | Informar data fora do padrão | Mensagem de erro sem encerrar o sistema |
| CT09 | Criar reserva de item disponível | Status passa para Reservado |
| CT10 | Tentar emprestar item reservado | Operação bloqueada |
| CT11 | Cancelar reserva pendente | Status retorna para Disponível |
| CT12 | Fechar e abrir novamente o programa | Dados permanecem salvos no JSON |

## 11. Wireframe da interface

O wireframe está no arquivo `wireframe.md`. Ele apresenta o painel principal, o formulário de cadastro, a consulta de equipamentos e o fluxo de empréstimo/devolução.

## 12. Diagramas UML

Os arquivos `diagrama_casos_uso.drawio` e `diagrama_atividades_emprestimo.drawio` podem ser abertos e editados no [diagrams.net (draw.io)](https://app.diagrams.net/).

## 13. Roteiro para o vídeo demonstrativo

### Parte 1 — Construção ao vivo
- Apresentar o tema, o usuário e o problema resolvido.
- Explicar a estrutura de um equipamento em dicionário.
- Mostrar o Create e o Read no Model.
- Explicar listas, dicionários, funções, condicionais e persistência JSON.
- Mostrar como View e Controller se comunicam com Model.

### Parte 2 — Demonstração
- Mostrar o diagrama de atividades e explicar os caminhos Sim/Não.
- Cadastrar um equipamento e consultá-lo.
- Tentar cadastrar patrimônio duplicado.
- Registrar empréstimo e tentar emprestar o mesmo equipamento novamente.
- Tentar excluir equipamento emprestado.
- Registrar devolução e atualizar a condição.
- Fechar e abrir o programa para comprovar persistência.
- Consultar histórico, relatório e arquivo JSON.

## 14. Versionamento Git sugerido

Faça commits pequenos e descritivos, por exemplo:

```bash
git init
git add README.md
git commit -m "docs: adiciona requisitos e descrição do projeto"

git add crud_mvc_funcional/model.py
git commit -m "feat: implementa model e persistência JSON"

git add crud_mvc_funcional/view.py
git commit -m "feat: cria menus e interface colorida"

git add crud_mvc_funcional/controller.py
git commit -m "feat: implementa regras e operações do sistema"

git add crud_mvc_funcional/main.py
git commit -m "feat: integra aplicação MVC"

git add wireframe.md *.drawio
git commit -m "docs: adiciona wireframe e diagramas UML"
```

## 15. Limitações e possíveis evoluções

Esta versão é uma aplicação local de terminal, sem autenticação, banco de dados remoto ou acesso simultâneo por vários técnicos. Como evolução, podem ser adicionados login por perfil, fila de reservas, exportação CSV, indicadores gráficos e banco de dados SQLite. Essas extensões não são necessárias para executar a versão atual.
