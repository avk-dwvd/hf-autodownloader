PYTHON ?= python3
VENV ?= venv
VENV_PYTHON := $(VENV)/bin/python

.PHONY: setup clean

setup:
	$(PYTHON) -m venv $(VENV)
	$(VENV_PYTHON) -m pip install --upgrade pip
	$(VENV_PYTHON) -m pip install -e .

clean:
	rm -rf -- $(VENV) .ruff_cache site build dist
	find . -type d \( -name __pycache__ -o -name '*.egg-info' \) -prune -exec rm -rf {} +
