#!/usr/bin/env python3
"""Auditoria determinística de palavras-chave: curriculo vs. descricao da vaga.

Sem dependencias externas e sem rede. Python 3.9+.

Diferencas em relacao ao original em ingles:
  - stopwords do portugues brasileiro
  - normalizacao de acentos (gestao == gestão)
  - vocabulario tecnico de front-end, back-end, dados e infra
  - relatorio em portugues

Uso:
    python auditoria_palavras.py --curriculo curriculo.md --vaga vaga.md \
        --saida auditoria_ats.md
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path
from typing import Dict, List, Sequence

# --------------------------------------------------------------------------- #
# Vocabulario
# --------------------------------------------------------------------------- #

STOPWORDS = {
    # artigos, preposicoes, conjuncoes, pronomes
    "a", "o", "as", "os", "um", "uma", "uns", "umas", "de", "do", "da", "dos", "das",
    "em", "no", "na", "nos", "nas", "por", "para", "pra", "com", "sem", "sob", "sobre",
    "ao", "aos", "e", "ou", "que", "se", "ser", "sao", "eh", "esta", "estao", "foi",
    "sera", "tem", "ter", "tendo", "temos", "seu", "sua", "seus", "suas", "nosso",
    "nossa", "nossos", "nossas", "voce", "voces", "nos", "ele", "ela", "eles", "elas",
    "isso", "este", "esta", "esse", "essa", "aquele", "aquela", "como", "mais", "menos",
    "muito", "pouco", "todo", "toda", "todos", "todas", "cada", "entre", "ate", "apos",
    "ja", "nao", "sim", "tambem", "onde", "quando", "quem", "qual", "quais", "porque",
    # ruido tipico de descricao de vaga
    "vaga", "vagas", "empresa", "time", "times", "equipe", "equipes", "area", "areas",
    "candidato", "candidatos", "candidata", "profissional", "profissionais", "pessoa",
    "pessoas", "trabalho", "trabalhar", "atuar", "atuacao", "atividades", "atividade",
    "responsabilidades", "responsavel", "requisitos", "requisito", "desejavel",
    "diferencial", "diferenciais", "beneficios", "beneficio", "oferecemos", "buscamos",
    "procuramos", "conhecimento", "conhecimentos", "experiencia", "experiencias",
    "habilidade", "habilidades", "capacidade", "vivencia", "solida", "solido", "forte",
    "bom", "boa", "otimo", "otima", "nivel", "junior", "pleno", "senior", "anos",
    "ano", "mes", "meses", "oportunidade", "oportunidades", "desafio", "desafios",
    "cultura", "missao", "valores", "salario", "beneficio", "contratacao", "regime",
    "local", "remoto", "hibrido", "presencial", "horario", "carga", "clt", "pj",
    "utilizando", "utilizar", "usar", "uso", "usando", "realizar", "realizacao",
    "auxiliar", "apoiar", "participar", "garantir", "ajudar", "sera", "devera",
    "principais", "principal", "demais", "outros", "outras", "etc", "alem", "ainda",
    "junto", "atraves", "dentro", "acima", "abaixo",
    # ingles residual comum em vaga de TI brasileira
    "and", "or", "the", "with", "for", "in", "of", "to", "a", "an", "we", "you", "your",
    "our", "is", "are", "be", "will", "work", "team", "role", "skills", "experience",
}

TERMOS_CONHECIDOS = {
    # linguagens
    "javascript", "typescript", "python", "java", "kotlin", "swift", "c#", "csharp",
    "php", "ruby", "go", "golang", "rust", "dart", "scala", "elixir", "sql", "html",
    "css", "sass", "scss", "shell", "bash",
    # front-end
    "react", "react.js", "reactjs", "next.js", "nextjs", "vue", "vue.js", "angular",
    "svelte", "redux", "zustand", "tailwind", "tailwindcss", "bootstrap", "styled-components",
    "material ui", "vite", "webpack", "babel", "responsivo", "responsividade",
    "acessibilidade", "web components", "single page application", "spa", "ssr",
    "design system", "figma", "storybook", "seo", "web vitals", "flutter",
    "react native",
    # back-end
    "node", "node.js", "nodejs", "express", "nestjs", "nest.js", "fastify", "django",
    "flask", "fastapi", "spring", "spring boot", "laravel", "rails", ".net", "dotnet",
    "api", "api rest", "rest", "restful", "graphql", "grpc", "websocket", "microsservicos",
    "microservicos", "microservices", "arquitetura hexagonal", "clean architecture",
    "ddd", "solid", "design patterns", "mvc", "orm", "prisma", "typeorm", "sequelize",
    "hibernate", "autenticacao", "autorizacao", "jwt", "oauth", "cache", "redis",
    "fila", "mensageria", "rabbitmq", "kafka", "sqs",
    # dados
    "postgresql", "postgres", "mysql", "sql server", "oracle", "mongodb", "dynamodb",
    "elasticsearch", "sqlite", "modelagem de dados", "banco de dados", "etl",
    "data warehouse", "bigquery", "power bi", "tableau", "looker", "pandas", "spark",
    "airflow", "dbt", "analytics",
    # infra / devops
    "git", "github", "gitlab", "bitbucket", "docker", "kubernetes", "k8s", "terraform",
    "ansible", "aws", "azure", "gcp", "google cloud", "vercel", "heroku", "netlify",
    "linux", "nginx", "ci/cd", "github actions", "jenkins", "observabilidade",
    "monitoramento", "datadog", "grafana", "prometheus", "new relic", "sentry",
    "infraestrutura como codigo", "serverless", "lambda",
    # qualidade
    "testes", "teste unitario", "testes unitarios", "teste de integracao",
    "testes automatizados", "tdd", "bdd", "jest", "vitest", "cypress", "playwright",
    "selenium", "junit", "pytest", "code review", "clean code", "refatoracao",
    # processo / produto
    "agile", "agil", "scrum", "kanban", "jira", "trello", "azure devops", "produto",
    "roadmap", "discovery", "metricas", "kpi", "okr", "documentacao",
    # comportamental
    "comunicacao", "colaboracao", "autonomia", "proatividade", "organizacao",
    "trabalho em equipe", "resolucao de problemas", "aprendizado continuo",
    "atendimento ao cliente", "lideranca", "mentoria",
    # idiomas
    "ingles", "ingles tecnico", "ingles avancado", "ingles intermediario", "espanhol",
}

# termos curtos que valem mesmo aparecendo uma vez so
TERMOS_CURTOS_RELEVANTES = {
    "sql", "aws", "gcp", "api", "css", "html", "git", "php", "jwt", "orm", "spa",
    "ssr", "tdd", "ddd", "k8s", "kpi", "okr", "ci/cd", "etl", "solid", "react",
    "node", "vue", "java", "go", "rust",
}


# --------------------------------------------------------------------------- #
# Normalizacao
# --------------------------------------------------------------------------- #

def sem_acento(texto: str) -> str:
    """Remove acentos preservando o resto: 'gestão' -> 'gestao'."""
    decomposto = unicodedata.normalize("NFD", texto)
    return "".join(c for c in decomposto if unicodedata.category(c) != "Mn")


def limpar_markdown(texto: str) -> str:
    """Remove marcacao de Markdown que viraria token falso ('##', '**', '-')."""
    texto = re.sub(r"^\s{0,3}#{1,6}\s+", " ", texto, flags=re.MULTILINE)  # titulos
    texto = re.sub(r"^\s*[-*+]\s+", " ", texto, flags=re.MULTILINE)       # bullets
    texto = re.sub(r"[*_`>|]", " ", texto)                                # enfase, tabela
    texto = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", texto)                # links
    return texto


def normalizar(texto: str) -> str:
    texto = sem_acento(limpar_markdown(texto).lower())
    # preserva . / # + - dentro de termos como node.js, ci/cd, c#, c++
    texto = re.sub(r"[^a-z0-9.#+/\-\s]", " ", texto)
    return re.sub(r"\s+", " ", texto).strip()


def tokenizar(texto: str) -> List[str]:
    tokens = normalizar(texto).split()
    limpos = []
    for token in tokens:
        token = token.strip(".-/")
        if len(token) < 2:
            continue
        if not re.search(r"[a-z0-9]", token):  # descarta pontuacao solta
            continue
        if token in STOPWORDS:
            continue
        if token.isdigit():
            continue
        limpos.append(token)
    return limpos


def contem_termo(texto_normalizado: str, termo: str) -> bool:
    termo_norm = normalizar(termo)
    if not termo_norm:
        return False
    padrao = r"(?<![a-z0-9])" + re.escape(termo_norm) + r"(?![a-z0-9])"
    return re.search(padrao, texto_normalizado) is not None


# --------------------------------------------------------------------------- #
# Extracao
# --------------------------------------------------------------------------- #

def extrair_termos(texto_vaga: str, max_termos: int = 80) -> List[Dict[str, object]]:
    encontrados: Counter = Counter()
    vaga_norm = normalizar(texto_vaga)

    # 1. vocabulario conhecido tem peso alto
    for termo in TERMOS_CONHECIDOS:
        if contem_termo(vaga_norm, termo):
            encontrados[normalizar(termo)] += 3

    # 2. tokens repetidos ou curtos relevantes
    tokens = tokenizar(texto_vaga)
    contagem = Counter(tokens)
    for token, n in contagem.items():
        if n > 1 or token in TERMOS_CURTOS_RELEVANTES:
            encontrados[token] += n

    # 3. bigramas que estejam no vocabulario conhecido
    conhecidos_norm = {normalizar(t) for t in TERMOS_CONHECIDOS}
    for esq, dir_ in zip(tokens, tokens[1:]):
        frase = f"{esq} {dir_}"
        if frase in conhecidos_norm:
            encontrados[frase] += 2

    ordenado = sorted(encontrados.items(), key=lambda item: (-item[1], item[0]))
    return [{"termo": t, "peso": p} for t, p in ordenado][:max_termos]


def auditar(texto_curriculo: str, texto_vaga: str, max_termos: int = 80) -> Dict[str, object]:
    termos = extrair_termos(texto_vaga, max_termos=max_termos)
    curriculo_norm = normalizar(texto_curriculo)

    presentes: List[Dict[str, object]] = []
    ausentes: List[Dict[str, object]] = []

    for item in termos:
        termo = str(item["termo"])
        registro = {"termo": termo, "peso": int(item["peso"])}
        if contem_termo(curriculo_norm, termo):
            presentes.append(registro)
        else:
            ausentes.append(registro)

    peso_total = sum(int(i["peso"]) for i in termos) or 1
    peso_presente = sum(int(i["peso"]) for i in presentes)
    cobertura = round((peso_presente / peso_total) * 100, 1)

    return {
        "cobertura": cobertura,
        "total_termos": len(termos),
        "termos_presentes": presentes,
        "termos_ausentes": ausentes,
        "observacoes": [
            "Acrescente um termo ausente SOMENTE se ele descrever verdade sobre voce.",
            "Isto e um apoio de redacao, nao uma garantia de aprovacao no ATS.",
            "Escreva o termo com a mesma grafia da vaga pelo menos uma vez.",
        ],
    }


def relatorio_markdown(resultado: Dict[str, object]) -> str:
    presentes: Sequence[Dict[str, object]] = resultado.get("termos_presentes", [])  # type: ignore[assignment]
    ausentes: Sequence[Dict[str, object]] = resultado.get("termos_ausentes", [])  # type: ignore[assignment]

    linhas = [
        "# Auditoria de palavras-chave (ATS)",
        "",
        "## Cobertura",
        "",
        f"**{resultado['cobertura']}%** dos termos da vaga aparecem no curriculo "
        f"({len(presentes)} de {resultado['total_termos']}).",
        "",
        "Cobertura nao e nota. Serve para mostrar o que a vaga pede e o curriculo nao diz.",
        "",
        "## Termos presentes",
        "",
    ]
    linhas.extend(f"- {i['termo']}" for i in presentes) if presentes else linhas.append("- Nenhum")

    linhas.extend(["", "## Termos ausentes — revisar um a um", ""])
    if ausentes:
        linhas.extend(f"- {i['termo']} — incluir apenas se for verdade" for i in ausentes)
    else:
        linhas.append("- Nenhum")

    linhas.extend([
        "",
        "## Como usar",
        "",
        "1. Para cada termo ausente, responda: eu ja fiz isso de verdade?",
        "2. Se sim, reescreva um bullet existente usando a palavra da vaga.",
        "3. Se nao, deixe de fora e prepare a ponte honesta para a entrevista.",
        "4. Nao empilhe palavra solta numa lista: o recrutador humano descarta na etapa seguinte.",
        "",
    ])
    for obs in resultado.get("observacoes", []):  # type: ignore[union-attr]
        linhas.append(f"> {obs}")
    linhas.append("")
    return "\n".join(linhas)


def main() -> int:
    # console do Windows costuma abrir em cp1252 e quebrar acento no print
    try:
        sys.stdout.reconfigure(encoding="utf-8")  # type: ignore[union-attr]
    except (AttributeError, ValueError):
        pass

    parser = argparse.ArgumentParser(description="Auditoria de palavras-chave curriculo vs. vaga")
    parser.add_argument("--curriculo", required=True, help="arquivo com o texto do curriculo")
    parser.add_argument("--vaga", required=True, help="arquivo com a descricao da vaga")
    parser.add_argument("--saida", help="arquivo Markdown de saida (opcional)")
    parser.add_argument("--json", action="store_true", help="imprime JSON em vez de Markdown")
    parser.add_argument("--max-termos", type=int, default=80)
    args = parser.parse_args()

    texto_curriculo = Path(args.curriculo).read_text(encoding="utf-8")
    texto_vaga = Path(args.vaga).read_text(encoding="utf-8")

    resultado = auditar(texto_curriculo, texto_vaga, max_termos=args.max_termos)

    if args.json:
        print(json.dumps(resultado, ensure_ascii=False, indent=2))
        return 0

    relatorio = relatorio_markdown(resultado)
    if args.saida:
        Path(args.saida).write_text(relatorio, encoding="utf-8")
        print(f"Relatorio salvo em {args.saida}")
    else:
        print(relatorio)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
