#!/usr/bin/env python3
"""Valida a estrutura do pacote de skills antes de publicar ou instalar.

Confere:
  - toda pasta de skill tem SKILL.md
  - todo SKILL.md tem frontmatter com name e description
  - o campo name bate com o nome da pasta
  - todo arquivo referenciado em resources/ e scripts/ existe de fato

Uso:
    python validar_skill.py            # valida .claude/skills a partir da raiz do repo
    python validar_skill.py CAMINHO    # valida outra pasta de skills
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

erros: list[str] = []
avisos: list[str] = []


def ler_frontmatter(texto: str) -> dict[str, str]:
    if not texto.startswith("---"):
        return {}
    fim = texto.find("\n---", 3)
    if fim == -1:
        return {}
    bloco = texto[3:fim]
    campos: dict[str, str] = {}
    chave_atual = None
    for linha in bloco.splitlines():
        m = re.match(r"^([a-zA-Z_-]+):\s*(.*)$", linha)
        if m:
            chave_atual = m.group(1)
            campos[chave_atual] = m.group(2).strip()
        elif chave_atual and linha.strip():
            campos[chave_atual] += " " + linha.strip()
    return campos


def validar_skill(pasta: Path) -> None:
    skill_md = pasta / "SKILL.md"
    if not skill_md.exists():
        erros.append(f"{pasta.name}: SKILL.md ausente")
        return

    texto = skill_md.read_text(encoding="utf-8")
    campos = ler_frontmatter(texto)

    if not campos:
        erros.append(f"{pasta.name}: frontmatter YAML ausente ou malformado")
        return
    if "name" not in campos:
        erros.append(f"{pasta.name}: campo 'name' ausente no frontmatter")
    elif campos["name"] != pasta.name:
        erros.append(f"{pasta.name}: name='{campos['name']}' nao bate com o nome da pasta")
    if "description" not in campos or len(campos.get("description", "")) < 40:
        erros.append(f"{pasta.name}: description ausente ou curta demais (o Claude usa ela para acionar a skill)")

    # referencias a resources/ e scripts/ dentro da propria skill
    for ref in re.findall(r"`((?:resources|scripts)/[\w\-./]+)`", texto):
        if not (pasta / ref).exists():
            erros.append(f"{pasta.name}: referencia quebrada -> {ref}")

    # referencias cruzadas ../outra-skill/...
    for ref in re.findall(r"`(\.\./[\w\-./]+)`", texto):
        if not (pasta / ref).resolve().exists():
            avisos.append(f"{pasta.name}: referencia cruzada nao resolvida -> {ref}")


def main() -> int:
    raiz = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(".claude/skills")
    if not raiz.exists():
        print(f"Pasta nao encontrada: {raiz}")
        print("Rode a partir da raiz do repositorio, ou passe o caminho como argumento.")
        return 1

    pastas = sorted(p for p in raiz.iterdir() if p.is_dir())
    if not pastas:
        print(f"Nenhuma skill encontrada em {raiz}")
        return 1

    for pasta in pastas:
        validar_skill(pasta)

    print(f"Skills verificadas: {len(pastas)}")
    for p in pastas:
        print(f"  - {p.name}")

    if avisos:
        print("\nAvisos:")
        for a in avisos:
            print(f"  ! {a}")

    if erros:
        print("\nErros:")
        for e in erros:
            print(f"  x {e}")
        return 1

    print("\nOK: estrutura valida.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
