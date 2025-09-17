.PHONY: run test lint docker-build docker-run compose-up compose-down

run:
    python -m app

test:
    pytest -q

lint:
    flake8 .

docker-build:
    docker build -t maroks/consulta-cep-api:local .

docker-run:
    docker run --rm -p 8080:8080 maroks/consulta-cep-api:local

compose-up:
    docker compose -f deploy/docker-compose.yml up -d

compose-down:
    docker compose -f deploy/docker-compose.yml down
