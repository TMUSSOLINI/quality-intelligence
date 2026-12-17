from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

TEMPLATE_PATH = BASE_DIR / "prompt_template.md"


def generate_prompt(funcionalidade, regras_negocio):
    template = TEMPLATE_PATH.read_text(encoding="utf-8")

    prompt = template.replace("{funcionalidade}", funcionalidade)
    prompt = prompt.replace("{regras_negocio}", regras_negocio)

    return prompt

funcionalidade = input("Informe a funcionalidade: ").strip()
regras_negocio = input("Informe a regra de negócio: ").strip()

prompt = generate_prompt(funcionalidade, regras_negocio)

print(prompt)