import json
from pathlib import Path
from jsonschema import Draft202012Validator
from jsonschema.exceptions import ValidationError, SchemaError

BASE_DIR = Path(__file__).resolve().parent

SCHEMA_PATH = BASE_DIR / "schema.json"
RESPONSE_PATH = BASE_DIR / "response.json"



try:
    with open(SCHEMA_PATH, "r", encoding="utf-8") as arquivo:
        schema = json.load(arquivo)

    with open(RESPONSE_PATH, "r", encoding="utf-8") as arquivo_response:
        response = json.load(arquivo_response)


    Draft202012Validator.check_schema(schema)
    print("JSON Schema validado com sucesso!")
    

    validator = Draft202012Validator(schema)
    validator.validate(response)

    print("Resposta da IA validada com sucesso!")
except SchemaError as erro:
    print("JSON Schema inválido!")
    print(f"Motivo: {erro.message}")
    print(f"Localização: {erro.json_path}")
    print(f"Regra violada: {erro.validator}")

except ValidationError as erro:
    print("Resposta da IA inválida!")
    print(f"Motivo: {erro.message}")
    print(f"Localização: {erro.json_path}")
    print(f"Regra violada: {erro.validator}")

except json.JSONDecodeError as erro:
    print("JSON com sintaxe inválida!")
    print(f"Motivo: {erro.msg}")
    print(f"Linha: {erro.lineno}")
    print(f"Coluna: {erro.colno}")

except FileNotFoundError as erro:
    print("Arquivo não encontrado!")
    print(f"Motivo: {erro.strerror}")
    print(f"Arquivo: {erro.filename}")
    print(f"Código do erro: {erro.errno}")
