.PHONY: setup test lint deploy

setup:
	python3 -m venv venv && . venv/bin/activate && pip install -r requirements.txt

lint:
	python3 -m flake8 src/ --max-line-length=120 || true

test:
	python3 -m pytest tests/ -v

build-tf:
	cd terraform && terraform init && terraform validate
