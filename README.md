# Sistema de Gestão de Pedidos de Suporte — Grupo D

Protótipo funcional desenvolvido em **Python** utilizando apenas bibliotecas padrão (`tkinter` para a interface gráfica e `sqlite3` para a base de dados local).

## Funcionalidades

* **Autenticação e Registo:**
  * Ecrã de início de sessão para todos os perfis.
  * Registo (*Sign-in*) para criação de contas de **Utilizador Normal**.
* **Perfis e Permissões:**
  * **Administrador (`admin`):** Cria contas de técnico e consulta a lista de técnicos registados.
  * **Técnico (`tecnico`):** Abre novos tickets, visualiza todos os pedidos registados e altera o estado dos tickets (**Resolvido**, **Fechado** ou **Cancelado**).
  * **Utilizador Normal (`normal`):** Abre novos tickets e acompanha o estado dos seus próprios pedidos.

## Estrutura do Projeto

* `app.py` — Interface gráfica (`tkinter`) e lógica de navegação entre perfis.
* `database.py` — Criação e gestão da base de dados SQLite (`suporte.db`).

## Como Executar

1. Certifica-te de que tens o **Python 3** instalado (não requer instalação de pacotes externos).
2. No terminal, dentro da pasta do projeto, executa:
   ```bash
   python app.py