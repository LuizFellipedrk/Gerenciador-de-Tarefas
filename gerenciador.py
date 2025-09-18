import argparse, json
from pathlib import Path
from datetime import datetime

arquivo = Path.home() / "tarefas.json"


def carregar_tarefas():
    if not arquivo.exists():
        return []
    return json.loads(arquivo.read_text(encoding="utf-8"))


def salvar_tarefas(tarefas):
    arquivo.write_text(
        json.dumps(tarefas, ensure_ascii=False, indent=2), encoding="utf-8"
    )


def adicionar_tarefa(titulo):
    tarefas = carregar_tarefas()
    novo_id = max((t["id"] for t in tarefas), default=0) + 1
    tarefas.append(
        {
            "id": novo_id,
            "titulo": titulo,
            "feito": False,
            "criado_em": datetime.utcnow().isoformat() + "Z",
        }
    )
    salvar_tarefas(tarefas)


def listar_tarefas():
    for t in carregar_tarefas():
        status = "✔" if t["feito"] else " "
        print(f"[{status}] {t['id']}: {t['titulo']}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("acao", choices=["adicionar", "listar"])
    parser.add_argument("texto", nargs="*", help="texto de tarefa")
    args = parser.parse_args()

    if args.acao == "adicionar":
        adicionar_tarefa(" ".join(args.texto))
    else:
        listar_tarefas()
