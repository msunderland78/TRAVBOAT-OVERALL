PYTHON ?= python3

.PHONY: bootstrap check sync

bootstrap:
	$(PYTHON) scripts/bootstrap.py

check:
	$(PYTHON) scripts/check.py

sync:
	bash scripts/sync.sh
