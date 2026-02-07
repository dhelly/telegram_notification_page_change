# Telegram Page Change Notifier

Este projeto é um monitor de alterações em páginas web que envia notificações via Telegram quando uma mudança é detectada no conteúdo HTML (comparação via hash SHA-256).

## Funcionalidades

- **Monitoramento Periódico**: Verifica as URLs cadastradas em intervalos definidos.
- **API FastAPI**: Endpoints para gerenciar a lista de URLs monitoradas.
- **Notificações via Telegram**: Alerta instantâneo quando uma página é alterada.
- **Persistência**: Lista de URLs e últimos estados salvos em `monitored_pages.json`.

## Estrutura do Projeto

- `main.py`: Aplicação FastAPI e tarefa de monitoramento em segundo plano.
- `monitor.py`: Lógica de verificação de hash e gerenciamento da lista de URLs.
- `notifier.py`: Integração com a API do Telegram.
- `models.py`: Modelos Pydantic para validação de dados da API.
- `monitored_pages.json`: Armazenamento das URLs e seus respectivos hashes.

## Configuração

1.  Crie um arquivo `.env` na raiz do projeto (use o `.env.example` como base):
    ```env
    TELEGRAM_TOKEN=seu_token_aqui
    TELEGRAM_CHAT_ID=seu_chat_id_aqui
    CHECK_INTERVAL=60
    ```

2.  Instale as dependências:
    ```bash
    pip install -r requirements.txt
    ```

## Como Usar

1.  Inicie o servidor:
    ```bash
    uvicorn main:app --reload
    ```

2.  **Endpoints da API**:
    - `GET /urls/`: Lista todas as URLs monitoradas.
    - `POST /urls/`: Adiciona uma nova URL para monitoramento.
      - Body: `{"url": "https://exemplo.com"}`
    - `DELETE /urls/`: Remove uma URL do monitoramento.
      - Body: `{"url": "https://exemplo.com"}`

## Testes

Para rodar uma verificação local:
```bash
python3 tests/verify_notification.py
```
*(Certifique-se de que o venv está ativo e as dependências instaladas)*
