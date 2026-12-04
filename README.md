# Projeto Integrado Clínica Vida

Desenvolvimento de uma plataforma de saúde. Este repositório contém uma estrutura mínima em Flask pronta para iniciar e evoluir.

## Estrutura

```text
.
├── app/
│   ├── __init__.py          # fábrica da aplicação e rotas iniciais
│   ├── repository.py         # persistência transacional em JSON
│   ├── routes.py             # interface web e API
│   └── templates/index.html  # cadastro, busca, lista e estatísticas
├── instance/patients.json   # banco local (gerado automaticamente)
├── requirements.txt         # dependências Python
└── README.md
```

## Requisitos

- Python 3.10 ou superior
- `pip`

## Como iniciar

Na raiz do projeto, crie e ative um ambiente virtual:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

No macOS/Linux, a ativação é:

```bash
source .venv/bin/activate
```

Instale as dependências e inicie o servidor de desenvolvimento:

```bash
python -m pip install -r requirements.txt
python -m flask --app app run --debug
```

Abra <http://127.0.0.1:5000/> no navegador. A rota `/health` responde `{"status":"ok"}` para uma verificação rápida. Para parar o servidor, use `Ctrl+C` no terminal.

## Funcionalidades do Passo 2

A tela permite cadastrar nome, idade e telefone, buscar por nome, listar pacientes e visualizar total, idade média, paciente mais novo e mais velho. A API também pode ser usada diretamente:

- `POST /api/patients` com `{"name":"João Silva","age":45,"phone":"(11) 99999-9999"}`
- `GET /api/patients` ou `GET /api/patients?name=joão`
- `GET /api/statistics`

O arquivo `instance/patients.json` segue um modelo OLTP simples: uma coleção de registros de pacientes com `id` único, atributos da entidade (`name`, `age`, `phone`) e auditoria (`created_at`, `updated_at`). Cada cadastro é validado e gravado por substituição atômica do arquivo.

## Próximos passos

As rotas iniciais ficam em `app/__init__.py`. À medida que o projeto crescer, organize funcionalidades em módulos ou blueprints dentro de `app/` e mantenha os templates em `app/templates/`.
