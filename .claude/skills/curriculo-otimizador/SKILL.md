---
name: curriculo-otimizador
description: Adapta currículo a uma vaga específica no Brasil — auditoria de palavras-chave para ATS (Gupy, Solides, Kenoby), reescrita de bullets com verbo + escopo + ferramenta + resultado, novo resumo e headline, matriz de aderência e lista do que conferir. Use quando a pessoa pedir para melhorar, ajustar, revisar ou otimizar o currículo para uma vaga ou cargo.
---

# Otimizador de Currículo (Brasil)

Use quando a pessoa pedir para melhorar, adaptar, reescrever ou otimizar currículo para
uma vaga ou cargo específico.

## Regras

- Não invente experiência, número, ferramenta, formação, empregador, data ou certificação.
- Use as palavras da vaga só quando descreverem verdade sobre a pessoa.
- Preserve o histórico real de carreira.
- Marque o que falta: `[confirmar número, se for verdade]`.
- Escreva em português brasileiro; mantenha os nomes de tecnologia em inglês.
- Currículo brasileiro **não leva** foto, idade, estado civil, CPF nem endereço completo.

## Fluxo

1. Leia o currículo e a descrição da vaga.
2. Extraia da vaga: cargo, empresa, requisitos obrigatórios, desejáveis, ferramentas,
   nível, modelo de contratação (CLT/PJ/estágio) e o resultado esperado da contratação.
3. Faça a auditoria de palavras-chave em quatro grupos:
   - presentes
   - ausentes (a pessoa tem, mas não escreveu)
   - sem lastro (a pessoa não tem — **não entram**)
   - formulação diferente
4. Monte a matriz de aderência (Forte / Média / Lacuna).
5. Reescreva headline e resumo.
6. Reescreva os bullets mais relevantes: verbo de ação + escopo + ferramenta/método + resultado.
7. Ajuste a seção de competências com a grafia exata da vaga.
8. Liste o que a pessoa precisa conferir antes de enviar.

## Formato de saída

```markdown
# Currículo ajustado — [Cargo] na [Empresa]

## Auditoria de palavras-chave (ATS)

## Matriz de aderência

## Headline sugerida

## Resumo reescrito

## Bullets reescritos

## Competências

## Lacunas e como falar delas com honestidade

## Conferir antes de enviar
```

## Padrão do bullet

```
Verbo de ação + contexto/escopo + ferramenta/método + resultado ou valor
```

- Fraco: `Responsável pelo front-end.`
- Bom: `Desenvolvi as telas de cadastro e checkout em React e TypeScript, integradas a uma API REST em Node.js.`

Verbos vazios a evitar: participei, auxiliei, atuei com, fui responsável por, tive contato com.

## Referências

Regras completas em `../vaga-assistente/resources/curriculo.md`,
contexto brasileiro em `../vaga-assistente/resources/mercado-br.md`,
candidato júnior em `../vaga-assistente/resources/dev-iniciante.md`.
