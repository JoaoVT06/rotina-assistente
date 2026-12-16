# 🗓️ Assistente de Rotina — Streamlit

Aplicação web local desenvolvida em Python utilizando Streamlit para ajudar na organização de tarefas e no planejamento da rotina diária.

O projeto permite cadastrar tarefas, acompanhar seu status, definir prioridades e organizar uma rotina com base no tempo disponível, utilizando armazenamento local em JSON.

---

## 🚀 Tecnologias utilizadas

- 🐍 Python 3.13.6
- ⚡ Streamlit 1.68.0
- ✅ Pydantic 2.14.1
- 📄 JSON - persistência local dos dados
- 📦 Bibliotecas padrão do Python

---

## 📌 Funcionalidades

### 📊 Painel
- Visualização do total de tarefas
- Contagem de tarefas pendentes e concluídas
- Visualização do tempo pendente
- Prévia das três primeiras tarefas pendentes
- Atalhos para as outras seções

### 📋 Gerenciamento de tarefas
- Cadastro de tarefas
- Definição de título, descrição, duração e prioridade
- Listagem de tarefas em cartões
- Filtros por status e prioridade
- Conclusão, cancelamento e remoção de tarefas
- Validação de títulos duplicados
- Confirmação antes da remoção

### 🗓️ Organização da rotina
- Definição do tempo disponível em horas ou minutos
- Organização das tarefas pendentes por prioridade
- Identificação das tarefas que cabem no tempo disponível
- Exibição das tarefas não selecionadas
- Resumo do tempo utilizado e restante

A sugestão de rotina é apenas um cálculo de apoio: ela não altera o status das tarefas. Tarefas concluídas ou canceladas não são incluídas na rotina.

### 💾 Persistência de dados
- Armazenamento local utilizando JSON
- Salvamento das tarefas em `tarefas.json`
- Carregamento automático das tarefas ao iniciar a aplicação

---

## 🏗️ Estrutura do projeto

```text
App.rotina/
│
├── frontend/
│   ├── components/
│   │   ├── badges.py
│   │   ├── cards.py
│   │   ├── layout.py
│   │   └── metrics.py
│   │
│   ├── pages/
│   │   ├── dashboard.py
│   │   ├── new_task.py
│   │   ├── routine.py
│   │   └── tasks.py
│   │
│   ├── constants.py
│   ├── navigation.py
│   ├── styles.py
│   └── utils.py
│
├── app.py
├── interface.py
├── models.py
├── task_manager.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

## ⚙️ Como executar o projeto

### 1. Clone o repositório

```bash
git clone https://github.com/JoaoVT06/assistente-de-rotina.git
```

### 2. Entre na pasta do projeto

```bash
cd assistente-de-rotina
```

### 3. Crie um ambiente virtual

```bash
python -m venv venv
```

### 4. Ative o ambiente virtual

No Windows:

```bash
venv\Scripts\activate
```

### 5. Instale as dependências

```bash
pip install -r requirements.txt
```

### 6. Inicie a aplicação

```bash
streamlit run interface.py
```

A aplicação estará disponível em:

```text
http://localhost:8501
```

---

## 💾 Armazenamento de dados

As tarefas são armazenadas localmente no arquivo `tarefas.json`, localizado na raiz do projeto.

O arquivo é criado e atualizado conforme as tarefas são adicionadas, concluídas, canceladas ou removidas.

Os dados permanecem no computador do usuário, sem necessidade de banco de dados, servidores ou integração com serviços externos.

> ⚠️ O arquivo `tarefas.json` é ignorado pelo `.gitignore` e não deve ser enviado ao GitHub, pois pode conter informações pessoais.

---

## 🎯 Objetivo do projeto

Este projeto foi desenvolvido com o objetivo de praticar e aplicar conceitos de desenvolvimento utilizando Python, Pydantic e Streamlit.

Entre os principais conceitos estudados estão:

- Desenvolvimento de aplicações web com Streamlit
- Programação orientada a objetos
- Modelagem e validação de dados com Pydantic
- Manipulação de arquivos JSON
- Organização e modularização de código
- Separação de responsabilidades
- Tratamento de erros e validações
- Desenvolvimento de interfaces e componentes reutilizáveis

---

## 🤖 Ferramentas de desenvolvimento e apoio de IA

O Hermes Agent foi utilizado como ferramenta de apoio durante o desenvolvimento, principalmente na implementação, organização e refinamento visual do frontend.

A ferramenta auxiliou na separação das páginas, criação de componentes reutilizáveis, organização dos arquivos e melhorias na interface.

O desenvolvimento foi acompanhado por mim, incluindo a revisão das alterações e a validação do funcionamento da aplicação. A IA foi utilizada como apoio para acelerar o processo de desenvolvimento e aprendizado.

---

## 👨‍💻 Autor

**João Vitor**

Projeto desenvolvido para estudos e construção de portfólio em desenvolvimento com Python.

---

⭐ Se este projeto foi útil ou interessante, considere deixar uma estrela no repositório!
