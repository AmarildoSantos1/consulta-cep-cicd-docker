from flask import Blueprint, jsonify
from werkzeug.exceptions import BadRequest

try:
    from consulta_cep import buscar_endereco, formatar_endereco_completo
except Exception:
    def buscar_endereco(cep: str):
        raise ImportError("Pacote 'consulta_cep' não encontrado. Copie a biblioteca da Parte 1 para a raiz.")
    def formatar_endereco_completo(cep: str):
        raise ImportError("Pacote 'consulta_cep' não encontrado. Copie a biblioteca da Parte 1 para a raiz.")

bp = Blueprint("api", __name__)

@bp.get("/cep/<cep>")
def get_cep(cep: str):
    try:
        data = buscar_endereco(cep)
        if data is None:
            return jsonify({"erro": "CEP inválido ou não encontrado"}), 404
        return jsonify(data), 200
    except BadRequest as e:
        return jsonify({"erro": str(e)}), 400
    except Exception as e:
        return jsonify({"erro": str(e)}), 500

@bp.get("/cep/<cep>/formatado")
def get_cep_formatado(cep: str):
    try:
        texto = formatar_endereco_completo(cep)
        if texto is None:
            return jsonify({"erro": "CEP inválido ou não encontrado"}), 404
        return jsonify({"endereco": texto}), 200
    except BadRequest as e:
        return jsonify({"erro": str(e)}), 400
    except Exception as e:
        return jsonify({"erro": str(e)}), 500

@bp.get("/health")
def health():
    return jsonify({"status": "ok"}), 200
