PYTHON = .venv/bin/python

.PHONY: dev start install freeze

dev:
	$(PYTHON) -m uvicorn app.main:app --reload

start:
	$(PYTHON) -m uvicorn app.main:app

install:
	$(PYTHON) -m pip install -r requirements.txt

freeze:
	$(PYTHON) -m pip freeze > requirements.txt