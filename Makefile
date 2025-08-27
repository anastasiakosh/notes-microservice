.PHONY: help build up down logs test lint fmt

help:
	@echo "Targets: build | up | down | logs | test | lint | fmt"

build:
	docker compose build --no-cache

up:
	docker compose up -d

logs:
	docker compose logs -f --tail=100

down:
	docker compose down -v

test:
	pip install -r requirements.txt -r requirements-dev.txt && pytest -q

lint:
	pip install ruff && ruff check .

fmt:
	pip install black && black .

