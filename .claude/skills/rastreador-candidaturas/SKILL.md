---
name: rastreador-candidaturas
description: Cria, atualiza, organiza e resume um rastreador de candidaturas em CSV — empresa, vaga, status, modelo de contratação (CLT/PJ), faixa salarial, próxima ação, contato e datas. Use quando a pessoa quiser organizar, registrar ou revisar as vagas em que se candidatou.
---

# Rastreador de Candidaturas

Use quando a pessoa quiser criar, atualizar, organizar ou revisar o acompanhamento das
candidaturas.

## Esquema do CSV

```csv
empresa,vaga,status,origem,url,modelo_contratacao,faixa_salarial,data_candidatura,proxima_acao,data_proxima_acao,contato,notas,atualizado_em
```

`modelo_contratacao`: CLT, PJ, Estágio, Cooperado, Aprendiz.
`faixa_salarial`: sempre com o regime junto — "R$ 6.000 CLT", "R$ 9.000 PJ".
Datas em `AAAA-MM-DD`.

## Status

- Salvo
- Aplicado
- Triagem RH
- Teste técnico
- Entrevista técnica
- Entrevista gestor
- Etapa final
- Proposta
- Recusado
- Desisti
- Encerrado

## Fluxo

1. Se não existir rastreador, crie com o esquema padrão.
2. Uma linha por empresa + vaga.
3. Empresa + vaga já existentes: atualize a linha, não duplique.
4. Sugira a próxima ação se estiver vazia.
5. Sugira a data da próxima ação se estiver vazia (padrão: 7 dias úteis).
6. Preserve as notas anteriores; acrescente.
7. Resuma o que vence nos próximos dias.

## Formato de saída

```markdown
## Atualização

- Adicionado/atualizado: [Empresa] — [Vaga]
- Status: [Status]
- Próxima ação: [Ação]
- Data: [AAAA-MM-DD]

## Linha CSV

​```csv
empresa,vaga,status,origem,url,modelo_contratacao,faixa_salarial,data_candidatura,proxima_acao,data_proxima_acao,contato,notas,atualizado_em
...
​```
```

## Resumo semanal

Quando pedirem balanço: contagem por status, ações vencidas, vagas paradas há mais de
15 dias sem retorno, e o que fazer nos próximos 7 dias em ordem.

## Privacidade

Não guarde CPF, endereço, telefone de terceiros, dado bancário nem informação de saúde
ou família no rastreador.

Script auxiliar: `../vaga-assistente/scripts/rastreador.py`.
