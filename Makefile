.PHONY: test demo grafico serve assets check clean
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1378 demo
grafico:
	./bin/ara1378 grafico assets/grafico.svg
serve:
	./bin/ara1378 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1378 grafico /tmp/ara1378-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1378-grafico-check.svg
	./bin/ara1378 demo > /dev/null
	./bin/ara1378 explore exemplo/dados.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
