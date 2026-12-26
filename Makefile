.PHONY: install run test check clean

install:
	python3 -m pip install -r requirements.txt

run:
	python3 -m src.pipeline

test:
	pytest -q

check:
	python3 -m compileall -q src tests airflow
	pytest -q

clean:
	find . -type d -name '__pycache__' -prune -exec rm -rf {} +

