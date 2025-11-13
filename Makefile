.PHONY: install run test lint format makemigration migrate clean help

help:
	@echo "QuillSpace Backend - Available commands:"
	@echo "  make install        Install dependencies"
	@echo "  make run            Run development server"
	@echo "  make test           Run tests"
	@echo "  make lint           Run linters (ruff)"
	@echo "  make format         Format code (black, isort)"
	@echo "  make makemigration  Create new migration (use MSG='message')"
	@echo "  make migrate        Apply migrations"
	@echo "  make clean          Clean up caches and temporary files"

install:
	pip install -r requirements.txt

run:
	uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

test:
	pytest -v

lint:
	ruff check .

format:
	black .
	isort .
	ruff check . --fix

makemigration:
	@if [ -z "$(MSG)" ]; then \
		echo "Error: Please provide a migration message using MSG='your message'"; \
		echo "Example: make makemigration MSG='add user table'"; \
		exit 1; \
	fi
	alembic revision --autogenerate -m "$(MSG)"

migrate:
	alembic upgrade head

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete
	find . -type f -name "*.pyo" -delete
	find . -type d -name ".pytest_cache" -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name ".ruff_cache" -exec rm -rf {} + 2>/dev/null || true
	rm -f quillspace.db
