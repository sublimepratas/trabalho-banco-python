# Trabalho de Banco de Dados com Python

## Sobre o projeto

Este trabalho foi feito para colocar em prática o que aprendemos sobre Python e banco de dados.

O projeto consiste em uma API que permite cadastrar, consultar, listar e excluir alunos. Para guardar as informações, utilizei o PostgreSQL.

## Tecnologias utilizadas

- Python
- FastAPI
- PostgreSQL
- Docker
- SQLAlchemy
- Swagger

## O que o projeto faz?

- Cadastra alunos.
- Mostra todos os alunos cadastrados.
- Procura um aluno pelo ID.
- Impede o cadastro de e-mails repetidos.
- Exclui alunos cadastrados.
- Verifica se o banco está conectado.

## Rotas da API

Essas são as funções que criei no projeto:

- `/` - Ver se a API está funcionando.
- `/health/db` - Ver se o banco de dados está conectado.
- `/students` (POST) - Cadastrar um aluno.
- `/students` (GET) - Mostrar todos os alunos.
- `/students/{student_id}` (GET) - Procurar um aluno pelo ID.
- `/students/{student_id}` (DELETE) - Excluir um aluno pelo ID.

## Como executar o projeto

### 1. Iniciar o banco de dados

```bash
docker compose up -d
```

### 2. Criar o ambiente virtual

```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Instalar as bibliotecas

```bash
pip install -r requirements.txt
```

### 4. Configurar o arquivo .env

Crie um arquivo chamado `.env` e coloque:

```env
DATABASE_URL=postgresql+psycopg://alunos:senha_aula@localhost:5432/escola
```

### 5. Iniciar a API

```bash
python -m uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

Depois, acesse `/docs` pelo endereço disponibilizado pelo Codespaces para abrir o Swagger.

## Testes realizados

Durante o desenvolvimento, testei:

- Cadastro de três alunos.
- Listagem dos alunos.
- Busca de um aluno pelo ID.
- Tentativa de cadastrar um e-mail repetido.
- Busca por um ID que não existe.
- Exclusão de um aluno.
- Consulta dos dados depois de reiniciar a API.

## Banco de dados

O banco utilizado foi o PostgreSQL, com o nome `escola`.

Criei uma tabela chamada `students`, com os seguintes campos:

- `id`: número de identificação do aluno.
- `name`: nome do aluno.
- `email`: e-mail do aluno.

Os dados ficam salvos no PostgreSQL mesmo quando a API é desligada.

## Conclusão

Com esse trabalho, consegui aprender melhor como conectar Python a um banco de dados, criar uma API e testar suas funções. Também tive contato com ferramentas como Docker e Swagger.
