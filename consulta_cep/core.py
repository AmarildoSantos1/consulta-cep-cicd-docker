import requests

def buscar_endereco(cep: str) -> dict | None:
    """Busca endereço via ViaCEP. Retorna dict ou None."""
    if not isinstance(cep, str) or not cep.isdigit() or len(cep) != 8:
        return None
    url = f"https://viacep.com.br/ws/{cep}/json/"
    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        dados = response.json()
        if dados.get("erro"):
            return None
        return dados
    except requests.RequestException:
        return None

def formatar_endereco_completo(cep: str) -> str | None:
    dados = buscar_endereco(cep)
    if not dados:
        return None
    logradouro = dados.get("logradouro", "").strip()
    bairro = dados.get("bairro", "").strip()
    cidade = dados.get("localidade", "").strip()
    uf = dados.get("uf", "").strip()
    return f"{logradouro}, {bairro} - {cidade}/{uf}"
