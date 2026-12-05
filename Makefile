PYTHON ?= python3

.PHONY: bootstrap check sync

bootstrap:
	$(PYTHON) scripts/bootstrap.py

check:
	$(PYTHON) scripts/check.py
	$(PYTHON) -m unittest discover -s tests -p 'test_*.py'

sync:
	bash scripts/sync.sh
