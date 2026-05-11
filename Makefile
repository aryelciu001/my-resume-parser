VENV = .venv
PYTHON = $(VENV)/bin/python

setup:
	python3 -m venv $(VENV)
	$(VENV)/bin/pip install pdfplumber -q

parse:
	$(PYTHON) parser.py resume.pdf
