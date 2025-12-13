.PHONY: help setup install run test lint format docker-build docker-up docker-down clean

help: ## Show this help message
	@echo "WhatsApp AI Reply Assistant - Available Commands:"
	@echo ""
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-20s\033[0m %s\n", $$1, $$2}'

setup: ## Initial project setup
	@echo "🚀 Setting up project..."
	python setup.py
	@echo "✅ Setup complete!"

install: ## Install Python dependencies
	@echo "📦 Installing dependencies..."
	pip install -r requirements.txt
	@echo "✅ Dependencies installed!"

run: ## Run the application locally
	@echo "🚀 Starting application..."
	python app.py

test: ## Run tests
	@echo "🧪 Running tests..."
	pytest tests/ -v

lint: ## Run linter
	@echo "🔍 Running linter..."
	flake8 . --count --select=E9,F63,F7,F82 --show-source --statistics
	flake8 . --count --exit-zero --max-complexity=10 --max-line-length=127 --statistics

format: ## Format code with Black
	@echo "✨ Formatting code..."
	black .

docker-build: ## Build Docker image
	@echo "🐳 Building Docker image..."
	docker build -t whatsapp-ai-assistant:latest .

docker-up: ## Start services with Docker Compose
	@echo "🐳 Starting Docker containers..."
	docker-compose up -d
	@echo "✅ Containers started! Check logs with: make docker-logs"

docker-down: ## Stop Docker containers
	@echo "🛑 Stopping Docker containers..."
	docker-compose down

docker-logs: ## View Docker logs
	docker-compose logs -f

docker-restart: ## Restart Docker containers
	@echo "🔄 Restarting Docker containers..."
	docker-compose restart

clean: ## Clean up generated files
	@echo "🧹 Cleaning up..."
	find . -type d -name __pycache__ -exec rm -r {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete
	find . -type f -name "*.pyo" -delete
	find . -type f -name ".coverage" -delete
	rm -rf .pytest_cache
	rm -rf htmlcov
	@echo "✅ Cleanup complete!"

dev: setup install ## Complete development setup
	@echo "✅ Development environment ready!"

