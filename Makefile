run:
	uv run search_engine
	
test:
	uv run pytest

test-coverage:
	uv run pytest --cov=search_engine --cov-report term --cov-report xml

lint:
	ruff check
