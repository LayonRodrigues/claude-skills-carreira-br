# Currículo Sob Medida

## Objetivo

Deixar o currículo mais relevante para uma vaga específica, sem alterar a verdade.

## Entradas

- currículo atual
- descrição da vaga
- cargo e empresa
- restrições: cidade, disponibilidade, modelo de contratação, nível pretendido

## Auditoria de palavras-chave (ATS)

Separe os termos em quatro grupos:

- **Presentes** — aparecem na vaga e no currículo
- **Ausentes** — aparecem na vaga e não no currículo, mas a pessoa tem a experiência
- **Sem lastro** — aparecem na vaga e a pessoa não tem a experiência
- **Formulação diferente** — a pessoa tem a experiência, mas escreveu com outra palavra

Só o segundo e o quarto grupo viram edição. Termo **sem lastro nunca entra no currículo**.
Não force todas as palavras-chave: currículo entupido de termo solto é descartado pelo
recrutador humano na etapa seguinte, mesmo passando pelo filtro automático.

Grafia importa: use a forma exata da vaga pelo menos uma vez ("React.js", "Node.js",
"API REST", "CI/CD"). Sigla e extenso na primeira ocorrência.

O script `scripts/auditoria_palavras.py` faz esse levantamento automaticamente
e já ignora stopwords do português.

## Fórmula do resumo

Duas a quatro linhas:

```
[Identidade profissional] com [tempo/escopo, se verdade] em [área].
Experiência com [2 a 4 competências verdadeiras que a vaga pede].
[Resultado concreto ou forma de trabalhar].
Buscando [objetivo alinhado à vaga].
```

Exemplo (júnior, front + back):

```
Desenvolvedor full-stack júnior com foco em React e Node.js.
Três aplicações próprias publicadas, com autenticação, integração de API e banco relacional.
Antes da transição, quatro anos em atendimento — origem do meu cuidado com o usuário final.
Buscando primeira posição efetiva em time de produto.
```

## Fórmula do bullet

```
Verbo de ação + contexto/escopo + ferramenta/método + resultado ou valor
```

- Fraco: `Responsável pelo front-end do sistema.`
- Melhor: `Desenvolvi as telas de cadastro e checkout em React e TypeScript, integradas a uma API REST em Node.js.`
- Melhor com número verdadeiro: `Desenvolvi as telas de cadastro e checkout em React e TypeScript, reduzindo o tempo de carregamento inicial de 4,1s para 1,3s após revisão do bundle.`

Verbos que funcionam: desenvolvi, implementei, integrei, migrei, automatizei, refatorei,
documentei, corrigi, publiquei, otimizei, criei, configurei.

Verbos que não dizem nada: participei, auxiliei, fui responsável por, atuei com,
tive contato com.

## Números

Número verdadeiro é o que mais pesa e o que mais falta. Perguntas que costumam
destravar um número real:

- Quantas pessoas usavam o que você fez?
- Quanto tempo levava antes e depois?
- Quantos itens, chamados, pedidos, telas, endpoints?
- Com que frequência acontecia o problema que você resolveu?

Se a pessoa não souber, use marcador — nunca invente:
`[confirmar número, se for verdade]`, `[confirmar versão da ferramenta]`,
`[confirmar tamanho do time, se for verdade]`.

## Nunca

- Inventar número
- Declarar ferramenta que a pessoa não usou
- Inflar senioridade
- Esconder buraco no histórico com data falsa
- Reescrever trabalho não relacionado como se fosse experiência direta

Buraco no histórico não precisa de explicação no currículo. Se perguntarem na entrevista,
resposta curta e verdadeira resolve.

## Estrutura final

Com experiência relevante:

1. Nome e contato
2. Headline com o cargo-alvo
3. Resumo
4. Competências técnicas
5. Experiência
6. Projetos
7. Formação e certificações

Sem experiência relevante (júnior, transição): **Projetos sobe para antes de Experiência**.
Veja `resources/dev-iniciante.md`.

## Formato do arquivo

Uma coluna. PDF com texto selecionável, nunca imagem. Sem tabela de diagramação, sem
caixa de texto, sem ícone substituindo palavra, sem informação essencial em cabeçalho
ou rodapé. Fonte comum. Uma página para júnior e pleno.
Nome do arquivo: `Nome-Sobrenome-Cargo.pdf`.

Dados pessoais que ficam de fora: foto, idade, estado civil, CPF, endereço completo.
Motivo e exceções em `resources/mercado-br.md`.
