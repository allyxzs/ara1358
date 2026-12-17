.PHONY: test demo grafico serve assets check clean
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1358 demo
grafico:
	./bin/ara1358 grafico assets/grafico.svg
serve:
	./bin/ara1358 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1358 grafico /tmp/ara1358-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1358-grafico-check.svg
	./bin/ara1358 demo > /dev/null
	./bin/ara1358 explore exemplo/conexoes.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
