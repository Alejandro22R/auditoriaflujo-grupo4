.PHONY: all test agent matriz medicion graficas
all:
	python run_all.py
test:
	python -m pytest -q
agent:
	python -m agent.run_agent
matriz:
	python -m agent.matrix
medicion:
	python experiments/medicion_preliminar.py --seed 2026
graficas:
	python experiments/graficas.py
