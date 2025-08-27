# Notes Microservice (Flask + Postgres)

## Запуск локально (Docker Compose)
```bash
docker compose up -d --build
docker compose logs -f app
# проверка health
curl -s localhost:8000/healthz
# создать заметку
curl -s -X POST localhost:8000/api/v1/notes \
-H 'Content-Type: application/json' \
-d '{"title":"Test","content":"Hello"}' | jq
# список
curl -s localhost:8000/api/v1/notes | jq
