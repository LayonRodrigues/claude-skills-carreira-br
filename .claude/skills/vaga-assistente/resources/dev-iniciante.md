# Candidato Júnior ou em Transição

Use quando a pessoa tem pouca ou nenhuma experiência formal na área — recém-formado,
bootcamp, autodidata, transição de carreira.

## O problema real

Quem está começando não perde a vaga por falta de talento; perde porque o currículo
não apresenta **evidência verificável**. "Conhecimento em React" é declaração.
"App de lista de tarefas em React + Node, deploy na Vercel, código em github.com/user/repo"
é evidência. Toda a estratégia júnior é trocar declaração por evidência.

## Ordem das seções

```
Contato → Headline → Resumo (3 linhas) → Projetos → Experiência → Formação → Competências
```

Projetos vêm antes de experiência quando são a prova mais forte. Experiência fora da
área **não some** — ela demonstra responsabilidade, atendimento, prazo, trabalho em
equipe. Mantenha, com bullets curtos, e conecte ao que a vaga pede quando for verdade.

## Como escrever um projeto

Cada projeto ocupa 3 a 4 linhas:

```
Nome do Projeto — [link do repositório] · [link do deploy]
Uma linha: o que o projeto faz e para quem.
Stack: React, TypeScript, Node.js, PostgreSQL, Docker.
Uma linha de decisão técnica ou problema resolvido.
```

Exemplo:

```
Kanban Colaborativo — github.com/usuario/kanban · kanban-demo.vercel.app
Quadro de tarefas com múltiplos usuários e atualização em tempo real.
Stack: React, TypeScript, Node.js, Socket.IO, PostgreSQL, Docker.
Implementei reconexão automática no WebSocket para não perder alterações em queda de rede.
```

A última linha é o que separa o currículo do candidato do currículo de todo mundo que
fez o mesmo tutorial. Pergunte à pessoa o que deu errado no projeto e o que ela fez —
a resposta vira essa linha.

## Projetos que contam e projetos que não contam

**Contam:** projeto próprio publicado (com deploy acessível), contribuição em open source
com PR aceito, freela real (mesmo pequeno, mesmo de graça, com autorização de citar),
trabalho voluntário, projeto de faculdade com escopo real, automação que a pessoa fez no
emprego anterior fora da área.

**Contam pouco:** clone de tutorial idêntico ao vídeo, projeto sem deploy e sem README,
"certificado de conclusão" de curso sem entregável.

**Como transformar um clone de tutorial em projeto que conta:** adicione uma feature que
o tutorial não tinha, escreva testes, coloque em produção, escreva o README explicando
as decisões. Aí é trabalho da pessoa.

## GitHub

Para dev, o link do GitHub é lido. Antes de sair candidatando:

- README no perfil e em cada projeto principal: o que é, como rodar, print ou GIF, link do deploy.
- Repositórios de teste e lixo em privado.
- Commits com mensagem legível (o recrutador técnico abre o histórico).
- Pin nos 4 a 6 melhores repositórios.

Gráfico de contribuição vazio não elimina ninguém. README ausente atrapalha mais.

## Teste técnico / desafio para casa

Etapa mais comum e mais decisiva no Brasil para júnior.

- Leia o enunciado inteiro antes de escrever a primeira linha e liste os requisitos explícitos.
- Entregue o que foi pedido antes de entregar o que é bonito. Requisito não cumprido
  elimina; feature extra raramente salva.
- README obrigatório: como rodar, decisões tomadas, o que ficou de fora e por quê.
- Commits pequenos e legíveis contam ponto — o avaliador olha o histórico.
- Teste automatizado, mesmo que poucos, sinaliza maturidade acima da média júnior.
- Se não der tempo de tudo, entregue funcionando e documente o que faltou. Entrega
  quebrada é pior que entrega parcial e honesta.
- Se o prazo for inviável, peça extensão antes do prazo, não depois.

## Perguntas técnicas frequentes para júnior (front + back)

Prepare fundamento, não decoreba:

**Front-end**
- Diferença entre `let`, `const` e `var`; escopo e hoisting
- O que é o event loop; `async/await` vs. Promise vs. callback
- Renderização no React: quando o componente re-renderiza, o que `useEffect` faz e por que
  a lista de dependências existe, `useState` vs. `useRef`
- Diferença entre CSS Grid e Flexbox e quando usar cada um
- O que acontece entre digitar a URL e a página aparecer

**Back-end**
- Verbos HTTP e códigos de status (200, 201, 400, 401, 403, 404, 422, 500) — saber a
  diferença entre 401 e 403 é pedido com frequência
- O que é REST; o que torna um endpoint idempotente
- SQL básico: `JOIN`, `GROUP BY`, índice, o que é N+1
- Autenticação vs. autorização; o que é JWT e onde guardar o token
- Variável de ambiente e por que segredo não vai para o repositório

**Sempre**
- Git: branch, merge, rebase, resolver conflito, o que fazer depois de commitar segredo
- "Me conta um bug difícil que você resolveu" — a pergunta mais comum de todas.
  Prepare uma história real com o passo a passo do diagnóstico.

Quando a pessoa não souber a resposta na entrevista, a saída honesta é:
"Não sei de cor. Meu caminho seria [X], e eu confirmaria na documentação."
Isso pontua mais que um chute confiante e errado.

## Como falar da falta de experiência

Não peça desculpa e não invente. Bridge honesto:

```
Ainda não trabalhei com [tecnologia] em produção. Usei em [projeto pessoal / contexto real],
e o mais próximo que fiz profissionalmente foi [experiência transferível verdadeira].
Para essa vaga, eu subiria a curva com [plano concreto e curto].
```

## Onde procurar vaga júnior no Brasil

Programathor, Coodesh, Trampos.co, Gupy (busca pública), LinkedIn com filtro de nível
de experiência, Vagas.com, GeekHunter, canais de vaga no Telegram/Discord/Slack da
comunidade, página de carreiras da empresa direto.

Priorize a candidatura pela página da própria empresa quando existir — costuma ter menos
concorrência que o agregador.

## Ritmo realista

Candidatura sob medida vale mais que volume. Cinco candidaturas com currículo ajustado
à vaga rendem mais que cinquenta com o mesmo PDF. Combine com a pessoa uma meta semanal
e registre tudo no rastreador (`resources/rastreador.md`) — processo júnior demora, e
sem registro a pessoa perde o fio e desanima.
