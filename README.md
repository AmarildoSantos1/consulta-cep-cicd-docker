# Consulta CEP — CI/CD (Parte 2)

## Como rodar local
```bash
pip install -r requirements.txt
python -m app
# http://localhost:8080/health
# http://localhost:8080/cep/01001000
# http://localhost:8080/cep/01001000/formatado
```

## Docker local
```bash
docker build -t maroks/consulta-cep-api:local .
docker run --rm -p 8080:8080 maroks/consulta-cep-api:local
```

## Docker Compose
```bash
docker compose -f deploy/docker-compose.yml up -d
```

## CI/CD (GitLab)
Crie as variáveis:
- DOCKERHUB_USERNAME = maroks
- DOCKERHUB_TOKEN = <seu token do Docker Hub>

O job `docker_build_push` publica:
- maroks/consulta-cep-api:latest
- maroks/consulta-cep-api:${CI_COMMIT_SHORT_SHA}
