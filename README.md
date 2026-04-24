# shoe-store

Веб-приложение интернет-магазина обуви. Учебный проект команды **Vyalie Pitoni**.

## Структура репозитория

```
shoe-store/
├── backend/          # FastAPI, REST API
├── client/           # React + TypeScript (Vite)
├── shoe-docs/        # MkDocs: пользовательская и developer-документация
├── docs/             # Ссылка и заметки по документации
├── design/           # Макеты и диаграммы
├── nginx/            # Конфиг reverse proxy
├── docker-compose.yml
├── .env.example
└── README.md
```

## Быстрый старт (черновик)

Скопируйте `.env.example` в `.env`, затем при необходимости:

```bash
docker compose up --build
```

Сервисы и порты уточняются по мере доработки конфигурации.
