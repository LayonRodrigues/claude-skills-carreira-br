#!/usr/bin/env python3
"""Rastreador de candidaturas em CSV. Sem dependencias externas. Python 3.9+.

Colunas adaptadas ao mercado brasileiro: inclui modelo de contratacao (CLT/PJ) e
faixa salarial, porque os dois mudam a decisao de seguir ou nao no processo.

Uso:
    # adiciona ou atualiza
    python rastreador.py --arquivo candidaturas.csv --empresa "Nubank" \
        --vaga "Dev Front-end Jr" --status aplicado --modelo CLT \
        --faixa "R$ 5.000 CLT" --proxima-acao "Cobrar retorno" --data-proxima-acao 2026-09-02

    # lista tudo
    python rastreador.py --arquivo candidaturas.csv --listar

    # resumo por status e acoes vencidas
    python rastreador.py --arquivo candidaturas.csv --resumo
"""

from __future__ import annotations

import argparse
import csv
import sys
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Dict, List, Optional

ACOES_PADRAO = {
    "Salvo": "Ajustar currículo e candidatar",
    "Aplicado": "Cobrar retorno do recrutador",
    "Triagem RH": "Preparar entrevista técnica",
    "Teste técnico": "Entregar desafio",
    "Entrevista técnica": "Mandar agradecimento",
    "Entrevista gestor": "Mandar agradecimento",
    "Etapa final": "Aguardar retorno",
    "Proposta": "Avaliar proposta por escrito",
}

CAMPOS = [
    "empresa",
    "vaga",
    "status",
    "origem",
    "url",
    "modelo_contratacao",
    "faixa_salarial",
    "data_candidatura",
    "proxima_acao",
    "data_proxima_acao",
    "contato",
    "notas",
    "atualizado_em",
]

STATUS_APELIDOS = {
    "salvo": "Salvo",
    "salvar": "Salvo",
    "aplicado": "Aplicado",
    "aplicar": "Aplicado",
    "candidatado": "Aplicado",
    "rh": "Triagem RH",
    "triagem": "Triagem RH",
    "triagem rh": "Triagem RH",
    "teste": "Teste técnico",
    "teste tecnico": "Teste técnico",
    "desafio": "Teste técnico",
    "tecnica": "Entrevista técnica",
    "entrevista tecnica": "Entrevista técnica",
    "gestor": "Entrevista gestor",
    "entrevista gestor": "Entrevista gestor",
    "final": "Etapa final",
    "etapa final": "Etapa final",
    "proposta": "Proposta",
    "oferta": "Proposta",
    "recusado": "Recusado",
    "reprovado": "Recusado",
    "desisti": "Desisti",
    "encerrado": "Encerrado",
}

MODELOS = {"clt": "CLT", "pj": "PJ", "estagio": "Estágio", "estágio": "Estágio",
           "cooperado": "Cooperado", "aprendiz": "Aprendiz"}


def normalizar_status(status: str) -> str:
    valor = (status or "Salvo").strip()
    return STATUS_APELIDOS.get(valor.lower(), valor[:1].upper() + valor[1:])


def normalizar_modelo(modelo: str) -> str:
    valor = (modelo or "").strip()
    return MODELOS.get(valor.lower(), valor.upper() if len(valor) <= 3 else valor)


def linha_vazia() -> Dict[str, str]:
    return {campo: "" for campo in CAMPOS}


def carregar(caminho: str | Path) -> List[Dict[str, str]]:
    arquivo = Path(caminho)
    if not arquivo.exists():
        return []
    with arquivo.open(newline="", encoding="utf-8-sig") as fh:
        leitor = csv.DictReader(fh)
        linhas = []
        for registro in leitor:
            limpo = linha_vazia()
            for chave, valor in registro.items():
                if chave in limpo:
                    limpo[chave] = valor or ""
            linhas.append(limpo)
        return linhas


def salvar(caminho: str | Path, linhas: List[Dict[str, str]]) -> None:
    with Path(caminho).open("w", newline="", encoding="utf-8-sig") as fh:
        escritor = csv.DictWriter(fh, fieldnames=CAMPOS)
        escritor.writeheader()
        for linha in linhas:
            escritor.writerow({campo: linha.get(campo, "") for campo in CAMPOS})


def encontrar(linhas: List[Dict[str, str]], empresa: str, vaga: str) -> Optional[Dict[str, str]]:
    emp = empresa.strip().lower()
    vg = vaga.strip().lower()
    for linha in linhas:
        if linha.get("empresa", "").strip().lower() == emp and linha.get("vaga", "").strip().lower() == vg:
            return linha
    return None


def dias_uteis_a_frente(base: date, dias: int) -> date:
    atual = base
    restantes = dias
    while restantes > 0:
        atual += timedelta(days=1)
        if atual.weekday() < 5:
            restantes -= 1
    return atual


def adicionar_ou_atualizar(linhas: List[Dict[str, str]], hoje: date, **kwargs: str) -> Dict[str, str]:
    empresa = (kwargs.get("empresa") or "").strip()
    vaga = (kwargs.get("vaga") or "").strip()
    if not empresa or not vaga:
        raise SystemExit("Erro: --empresa e --vaga sao obrigatorios.")

    linha = encontrar(linhas, empresa, vaga)
    nova = linha is None
    if nova:
        linha = linha_vazia()
        linha["empresa"] = empresa
        linha["vaga"] = vaga
        linhas.append(linha)

    assert linha is not None

    status_anterior = linha["status"]
    if kwargs.get("status"):
        linha["status"] = normalizar_status(kwargs["status"])
    elif not linha["status"]:
        linha["status"] = "Salvo"

    # o status mudou e a acao registrada era so a sugestao automatica do status antigo:
    # ela perdeu o sentido, entao limpa para a nova sugestao entrar abaixo
    mudou = status_anterior and status_anterior != linha["status"]
    if mudou and not kwargs.get("proxima_acao") and linha["proxima_acao"] == ACOES_PADRAO.get(status_anterior):
        linha["proxima_acao"] = ""
        linha["data_proxima_acao"] = ""

    if kwargs.get("modelo"):
        linha["modelo_contratacao"] = normalizar_modelo(kwargs["modelo"])

    for origem_kw, destino in (
        ("origem", "origem"),
        ("url", "url"),
        ("faixa", "faixa_salarial"),
        ("data_candidatura", "data_candidatura"),
        ("proxima_acao", "proxima_acao"),
        ("data_proxima_acao", "data_proxima_acao"),
        ("contato", "contato"),
    ):
        valor = kwargs.get(origem_kw)
        if valor:
            linha[destino] = valor.strip()

    nota = (kwargs.get("nota") or "").strip()
    if nota:
        anterior = linha["notas"].strip()
        carimbo = hoje.isoformat()
        linha["notas"] = f"{anterior} | {carimbo}: {nota}".strip(" |") if anterior else f"{carimbo}: {nota}"

    if linha["status"] == "Aplicado" and not linha["data_candidatura"]:
        linha["data_candidatura"] = hoje.isoformat()

    if not linha["proxima_acao"]:
        linha["proxima_acao"] = ACOES_PADRAO.get(linha["status"], "")

    if linha["proxima_acao"] and not linha["data_proxima_acao"]:
        linha["data_proxima_acao"] = dias_uteis_a_frente(hoje, 7).isoformat()

    linha["atualizado_em"] = hoje.isoformat()
    linha["_novo"] = "sim" if nova else "nao"  # marcador temporario, removido ao salvar
    return linha


def listar(linhas: List[Dict[str, str]]) -> None:
    if not linhas:
        print("Rastreador vazio.")
        return
    for linha in sorted(linhas, key=lambda r: (r.get("data_proxima_acao") or "9999", r.get("empresa", ""))):
        data = linha.get("data_proxima_acao") or "sem data"
        print(f"[{linha['status']:<20}] {linha['empresa']} — {linha['vaga']}"
              f"  | próxima: {linha.get('proxima_acao') or '-'} ({data})")


def resumir(linhas: List[Dict[str, str]], hoje: date) -> None:
    if not linhas:
        print("Rastreador vazio.")
        return

    contagem: Dict[str, int] = {}
    for linha in linhas:
        contagem[linha["status"]] = contagem.get(linha["status"], 0) + 1

    print("## Candidaturas por status\n")
    for status, n in sorted(contagem.items(), key=lambda i: -i[1]):
        print(f"- {status}: {n}")

    vencidas = []
    proximas = []
    paradas = []
    limite = hoje + timedelta(days=7)

    for linha in linhas:
        data_txt = linha.get("data_proxima_acao") or ""
        if data_txt:
            try:
                data = datetime.strptime(data_txt, "%Y-%m-%d").date()
            except ValueError:
                continue
            if data < hoje:
                vencidas.append((data, linha))
            elif data <= limite:
                proximas.append((data, linha))

        aplicada = linha.get("data_candidatura") or ""
        if aplicada and linha["status"] in {"Aplicado", "Triagem RH"}:
            try:
                dt = datetime.strptime(aplicada, "%Y-%m-%d").date()
            except ValueError:
                continue
            if (hoje - dt).days > 15:
                paradas.append(((hoje - dt).days, linha))

    if vencidas:
        print("\n## Ações vencidas\n")
        for data, linha in sorted(vencidas):
            print(f"- {data.isoformat()} — {linha['empresa']} ({linha['vaga']}): {linha['proxima_acao']}")

    if proximas:
        print("\n## Próximos 7 dias\n")
        for data, linha in sorted(proximas):
            print(f"- {data.isoformat()} — {linha['empresa']} ({linha['vaga']}): {linha['proxima_acao']}")

    if paradas:
        print("\n## Paradas há mais de 15 dias — considerar encerrar\n")
        for dias, linha in sorted(paradas, reverse=True):
            print(f"- {dias} dias — {linha['empresa']} ({linha['vaga']})")


def main() -> int:
    # console do Windows costuma abrir em cp1252 e quebrar acento no print
    try:
        sys.stdout.reconfigure(encoding="utf-8")  # type: ignore[union-attr]
    except (AttributeError, ValueError):
        pass

    parser = argparse.ArgumentParser(description="Rastreador de candidaturas em CSV")
    parser.add_argument("--arquivo", default="candidaturas.csv")
    parser.add_argument("--empresa")
    parser.add_argument("--vaga")
    parser.add_argument("--status")
    parser.add_argument("--modelo", help="CLT, PJ, Estágio, Cooperado, Aprendiz")
    parser.add_argument("--faixa", help='faixa salarial com o regime, ex: "R$ 6.000 CLT"')
    parser.add_argument("--origem", help="Gupy, LinkedIn, site da empresa, indicação...")
    parser.add_argument("--url")
    parser.add_argument("--data-candidatura", dest="data_candidatura")
    parser.add_argument("--proxima-acao", dest="proxima_acao")
    parser.add_argument("--data-proxima-acao", dest="data_proxima_acao")
    parser.add_argument("--contato")
    parser.add_argument("--nota")
    parser.add_argument("--hoje", help="sobrescreve a data de hoje (AAAA-MM-DD)")
    parser.add_argument("--listar", action="store_true")
    parser.add_argument("--resumo", action="store_true")
    args = parser.parse_args()

    hoje = datetime.strptime(args.hoje, "%Y-%m-%d").date() if args.hoje else date.today()
    linhas = carregar(args.arquivo)

    if args.listar:
        listar(linhas)
        return 0

    if args.resumo:
        resumir(linhas, hoje)
        return 0

    if not args.empresa or not args.vaga:
        parser.print_help()
        return 1

    linha = adicionar_ou_atualizar(
        linhas,
        hoje,
        empresa=args.empresa,
        vaga=args.vaga,
        status=args.status or "",
        modelo=args.modelo or "",
        faixa=args.faixa or "",
        origem=args.origem or "",
        url=args.url or "",
        data_candidatura=args.data_candidatura or "",
        proxima_acao=args.proxima_acao or "",
        data_proxima_acao=args.data_proxima_acao or "",
        contato=args.contato or "",
        nota=args.nota or "",
    )
    novo = linha.pop("_novo", "nao") == "sim"
    for outra in linhas:
        outra.pop("_novo", None)

    salvar(args.arquivo, linhas)
    verbo = "Adicionado" if novo else "Atualizado"
    print(f"{verbo}: {linha['empresa']} — {linha['vaga']} ({linha['status']})")
    if linha["proxima_acao"]:
        print(f"Próxima ação: {linha['proxima_acao']} em {linha['data_proxima_acao']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
