# Projeto Integrado Clínica Vida

Desenvolvimento de uma plataforma de saúde. Este repositório contém uma estrutura mínima em Flask pronta para iniciar e evoluir.

## Estrutura

```text
.
├── app/
│   ├── __init__.py          # fábrica da aplicação e rotas iniciais
│   └── templates/
│       └── index.html       # página inicial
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

## Próximos passos

As rotas iniciais ficam em `app/__init__.py`. À medida que o projeto crescer, organize funcionalidades em módulos ou blueprints dentro de `app/` e mantenha os templates em `app/templates/`.
