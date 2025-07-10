# SQL Adventure Game - Docker Makefile

.PHONY: build run stop clean logs help

# Variablen
IMAGE_NAME = sql-adventure-game
CONTAINER_NAME = sql-adventure-game
PORT = 5000

help: ## Zeige diese Hilfe
	@echo "SQL Adventure Game - Docker Commands"
	@echo "====================================="
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-20s\033[0m %s\n", $$1, $$2}'

build: ## Erstelle Docker Image
	@echo "Building Docker image..."
	docker build -t $(IMAGE_NAME) .

run: ## Starte Container
	@echo "Starting container..."
	docker run -d --name $(CONTAINER_NAME) -p $(PORT):5000 $(IMAGE_NAME)
	@echo "Game available at: http://localhost:$(PORT)"

stop: ## Stoppe Container
	@echo "Stopping container..."
	docker stop $(CONTAINER_NAME) || true

remove: stop ## Entferne Container
	@echo "Removing container..."
	docker rm $(CONTAINER_NAME) || true

clean: remove ## Entferne Container und Image
	@echo "Removing image..."
	docker rmi $(IMAGE_NAME) || true

restart: stop run ## Starte Container neu

logs: ## Zeige Container Logs
	docker logs -f $(CONTAINER_NAME)

shell: ## Öffne Shell im Container
	docker exec -it $(CONTAINER_NAME) /bin/bash

status: ## Zeige Container Status
	docker ps | grep $(CONTAINER_NAME) || echo "Container not running"

dev: ## Starte im Development-Modus mit Volume
	docker run -d --name $(CONTAINER_NAME)-dev -p $(PORT):5000 -v $(PWD):/app $(IMAGE_NAME)

compose-up: ## Starte mit Docker Compose
	docker-compose up -d

compose-down: ## Stoppe Docker Compose
	docker-compose down

compose-logs: ## Zeige Docker Compose Logs
	docker-compose logs -f

# Komplett-Setup für neue Installation
setup: build run ## Erstelle Image und starte Container
	@echo "Setup complete! Game running at http://localhost:$(PORT)"
