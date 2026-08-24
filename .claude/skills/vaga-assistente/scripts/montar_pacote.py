#!/usr/bin/env python3
"""Junta os arquivos Markdown gerados em um pacote unico de candidatura.

Uso:
    python montar_pacote.py --saida pacote_candidatura.md \
        auditoria_ats.md curriculo_ajustado.md carta.md prep_entrevista.md
"""

from __future__ import annotations

import argparse
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser(description="Monta o pacote de candidatura")
    parser.add_argument("--saida", default="pacote_candidatura.md")
    parser.add_argument("--titulo", default="Pacote de Candidatura")
    parser.add_argument("arquivos", nargs="+", help="arquivos Markdown, na ordem desejada")
    args = parser.parse_args()

    partes = [f"# {args.titulo}", ""]
    ausentes = []

    for nome in args.arquivos:
        caminho = Path(nome)
        if not caminho.exists():
            ausentes.append(nome)
            continue
        partes.append(f"<!-- origem: {caminho.name} -->")
        partes.append(caminho.read_text(encoding="utf-8").strip())
        partes.append("")
        partes.append("---")
        partes.append("")

    partes.append("> Confira datas, números, nomes de empresa e dados pessoais antes de enviar.")
    partes.append("")

    Path(args.saida).write_text("\n".join(partes), encoding="utf-8")
    print(f"Pacote salvo em {args.saida}")
    if ausentes:
        print("Arquivos nao encontrados (ignorados): " + ", ".join(ausentes))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
