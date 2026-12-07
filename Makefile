.PHONY: all test agent matriz medicion
all:
	./run_all.sh
test:
	python -m pytest -q
agent:
	python agent/run_agent.py
matriz:
	python -m agent.matrix
medicion:
	python experiments/medicion_preliminar.py --seed 2026
