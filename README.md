🗓️ Assistente de Rotina

Assistente de Rotina

O Assistente de Rotina é uma aplicação web local, construída com Streamlit, para ajudar pessoas a organizar tarefas e planejar o dia a dia. O projeto permite cadastrar tarefas, acompanhar status, filtrar a lista, concluir/cancelar/remover itens e obter uma sugestão de rotina com base no tempo disponível e nas prioridades.

A aplicação foi pensada como uma ferramenta simples e pessoal: os dados ficam salvos localmente em um arquivo JSON, sem banco de dados, nuvem, autenticação ou integrações externas.

🎯 Objetivo e problema

O problema é a organização das tarefas do dia a dia: muitas vezes as pendências não têm prioridade clara nem uma estimativa de tempo para serem executadas. O Assistente de Rotina busca resolver isso com:

Um cadastro simples de tarefas, com título, descrição, duração e prioridade;

Uma visão rápida do total de tarefas, pendentes, concluídas e tempo pendente;

Filtros para encontrar tarefas por status e prioridade;

Uma sugestão de rotina que inclui, por prioridade, as tarefas que cabem no tempo disponível;

Armazenamento local, sem necessidade de servidores ou contas.

📌 Funcionalidades implementadas

📊 Painel

Métricas de total, pendentes, concluídas e tempo pendente;

Prévia das três primeiras tarefas pendentes;

Atalhos para as outras seções.

📋 Tarefas

Listagem de tarefas em cartões;

Filtros por status e prioridade;

Limpeza de filtros;

Ações para concluir, cancelar e remover tarefas pendentes.

🔒 Confirmação e proteção

Remoção exige confirmação;

A remoção é bloqueada quando há título duplicado;

A criação também recusa títulos duplicados.

➕ Nova tarefa

Formulário com título, descrição, duração em minutos e prioridade;

Validação de título obrigatório, duração maior que zero e ausência de título duplicado.

🗓️ Rotina

Escolha de tempo disponível em horas ou minutos;

Organização das tarefas pendentes por prioridade;

Exibição de tarefas incluídas e não incluídas;

Resumo de tempo usado, tempo restante e contagens.

🧭 Navegação

Sidebar com menu, marca e destaque da página ativa;

As páginas são carregadas por roteamento na aplicação Streamlit.

💾 Persistência

As tarefas são salvas em tarefas.json na raiz do projeto.

A sugestão de rotina é apenas um cálculo de apoio: ela não altera o status das tarefas. Tarefas concluídas ou canceladas não são incluídas na rotina.

🚀 Tecnologias utilizadas

🐍 Python 3.13.6 — ambiente atual utilizado para executar o projeto.

⚡ Streamlit 1.68.0 — framework da interface web e da navegação entre páginas.

✅ Pydantic 2.14.1 — modelos e validação dos dados de tarefa.

📄 JSON — persistência local em tarefas.json.

📦 Biblioteca padrão do Python — json, os, pathlib, enum, html e future.

Não há banco de dados, framework frontend separado, build, JavaScript próprio, autenticação, integração cloud ou dependência externa de CDN. A interface usa CSS/HTML customizado dentro do Streamlit.

📁 Estrutura de pastas e arquivos

App.rotina/
├── README.md
├── requirements.txt
├── .gitignore
├── app.py
├── interface.py
├── models.py
├── task_manager.py
└── frontend/
    ├── __init__.py
    ├── constants.py
    ├── navigation.py
    ├── styles.py
    ├── utils.py
    ├── components/
    │   ├── __init__.py
    │   ├── badges.py
    │   ├── cards.py
    │   ├── layout.py
    │   └── metrics.py
    └── pages/
        ├── __init__.py
        ├── dashboard.py
        ├── new_task.py
        ├── routine.py
        └── tasks.py

📌 Observações

interface.py é o ponto de entrada principal da aplicação web.

app.py é uma versão CLI legada, com menu no terminal; não é a interface principal e não deve ser confundida com interface.py.

venv/, .venv/ e __pycache__/ são ambientes/caches locais e não fazem parte do código-fonte a publicar.

tarefas.json é criado localmente para armazenar os dados das tarefas e deve ser tratado como arquivo privado. Ele é ignorado pelo Git e, portanto, não faz parte da estrutura publicada no repositório.

⚙️ Instalação e execução no Windows/PowerShell

Ambiente virtual existente

No PowerShell, desde a raiz do projeto:

cd "C:\caminho\para\App.rotina"
.\venv\Scripts\Activate.ps1
streamlit run interface.py

No CMD, o equivalente é:

cd "C:\caminho\para\App.rotina"
venv\Scripts\activate
streamlit run interface.py

Também é possível executar diretamente o executável do Streamlit do ambiente virtual, sem ativar o terminal:

.\venv\Scripts\streamlit.exe run interface.py

O Streamlit abre normalmente em http://localhost:8501. Se a porta estiver ocupada, use outra porta:

.\venv\Scripts\streamlit.exe run interface.py --server.port 8502

Criando um ambiente novo

Se o venv/ não existir ou for necessário recriá-lo, com Python 3 instalado:

cd "C:\caminho\para\App.rotina"
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
streamlit run interface.py

No CMD, a ativação é venv\Scripts\activate no lugar de .\venv\Scripts\Activate.ps1.

O caminho C:\caminho\para\App.rotina deve ser substituído pelo local real da pasta do projeto.

💻 CLI legada

A versão em console app.py pode ser executada com:

.\venv\Scripts\python.exe app.py

Ela é uma ferramenta secundária/legada. A interface principal é a aplicação Streamlit iniciada com streamlit run interface.py.

💾 Persistência local em JSON

As tarefas são armazenadas em tarefas.json, na raiz do projeto. O arquivo é criado/atualizado quando uma tarefa é adicionada, concluída, cancelada ou removida. Se tarefas.json não existir, a aplicação começa com uma lista vazia e pode criar o arquivo ao salvar a primeira tarefa.

O modelo de tarefa inclui:

Título;

Descrição opcional;

Duração em minutos;

Prioridade (baixa, média ou alta);

Status (pendente, concluída ou cancelada).

Todos os dados ficam locais no computador. Não há sincronização em nuvem, backup automático, banco de dados ou contas de usuário. Como o arquivo contém informações pessoais de rotina, ele não deve ser publicado no GitHub e deve ser tratado como dado privado. Para preservar uma cópia, faça backup manual do tarefas.json quando necessário.

O .gitignore deste projeto já ignora tarefas.json para evitar publicar acidentalmente esses dados.

📍 Estado atual

A interface Streamlit está implementada e utilizável localmente. Este conjunto de arquivos iniciais de publicação inclui o README, as dependências e o .gitignore. Testes automatizados, CI e licença podem ser adicionados em etapas futuras, se desejado.

Não há imagens ou capturas de tela incluídas nesta versão; podem ser adicionadas posteriormente.

O projeto não possui autenticação, multiusuário, banco de dados ou integração externa.

🤖 Ferramentas de desenvolvimento e apoio de IA

O Hermes Agent foi utilizado como ferramenta de apoio durante o desenvolvimento, principalmente na implementação, organização e refinamento visual do frontend.

A ferramenta auxiliou na separação das páginas, criação de componentes reutilizáveis, organização dos arquivos e melhorias na interface.

O desenvolvimento foi acompanhado por mim, incluindo a revisão das alterações e a validação do funcionamento da aplicação. A IA foi utilizada como apoio para acelerar o processo de desenvolvimento e aprendizado.
