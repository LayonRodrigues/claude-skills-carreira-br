# O que mudou em relação ao original

Fork de [Faizee-Asad/job-seeker-claude-skills](https://github.com/Faizee-Asad/job-seeker-claude-skills)
(MIT). O original é em inglês e assume mercado americano.

## Conteúdo novo (não existia no original)

- **`resources/mercado-br.md`** — dados pessoais que saem do currículo e por quê (LGPD),
  como cada ATS brasileiro filtra (Gupy, Solides, Kenoby, Abler, Vagas.com), diferença
  real entre CLT, PJ, cooperado, estágio e aprendiz, como responder pretensão salarial,
  vagas remotas internacionais em moeda estrangeira, LinkedIn no padrão brasileiro,
  etapas típicas do processo em tecnologia.
- **`resources/dev-iniciante.md`** — como transformar projeto de portfólio em evidência,
  o que conta e o que não conta como projeto, higiene de GitHub, como se sair bem no
  desafio técnico, perguntas de fundamento que caem em entrevista júnior de front e back,
  como falar da falta de experiência, onde procurar vaga júnior no Brasil.
- **`resources/mensagem-recrutador.md`** — o original citava esse arquivo no roteamento,
  mas ele não existia no repositório. Escrito do zero, com modelos para convite de conexão,
  mensagem após candidatura, prospecção sem vaga aberta e contato com pessoa da área.

## Correções no que veio do original

- **Duas referências quebradas.** O `SKILL.md` original apontava para
  `resources/cover_letter.md` e `resources/recruiter_message.md`; nenhum dos dois existia
  no repositório. Os dois agora existem (`carta.md` e `mensagem-recrutador.md`).
- **`auditoria_palavras.py`** (era `keyword_audit.py`): as stopwords eram só em inglês, o
  que fazia "de", "para", "com", "experiência" e "requisitos" entrarem como palavra-chave
  de vaga em português. Reescrito com stopwords do PT-BR, normalização de acentos
  (`gestão` = `gestao`), limpeza de marcação Markdown (`##` virava termo) e vocabulário
  técnico de front-end, back-end, dados e infraestrutura.
- **`rastreador.py`** (era `job_tracker.py`): duas colunas novas —
  `modelo_contratacao` e `faixa_salarial` — porque no Brasil os dois mudam a decisão de
  seguir no processo. Status em português, cálculo de prazo em dias úteis, comando
  `--resumo` com ações vencidas e vagas paradas há mais de 15 dias, e a próxima ação
  agora acompanha a mudança de status em vez de ficar congelada.
- **`validar_skill.py`**: passou a checar de fato se os arquivos referenciados dentro de
  cada `SKILL.md` existem — foi o que revelou as duas referências quebradas do original.
- Encoding: `print` reconfigurado para UTF-8 (console do Windows abre em cp1252 e
  quebrava os acentos), e CSV gravado com BOM para o Excel brasileiro abrir em colunas.

## Adaptações de conteúdo

- Currículo brasileiro: sem foto, idade, estado civil, CPF ou endereço completo; uma
  página para júnior e pleno; ordem de seções diferente para quem tem pouca experiência.
- Salário: faixa sempre com o regime declarado, e a conversão CLT ↔ PJ explicada.
- Entrevista: estrutura reorganizada nas etapas reais do processo brasileiro
  (triagem RH → desafio para casa → técnica → gestor → proposta), com peso maior no
  desafio técnico, que é onde a maioria dos processos júnior é decidida aqui.
- Follow-up: prazos ajustados e um modelo a mais — a mensagem após recusa, que é a que
  mantém a porta aberta para a próxima vaga da mesma empresa.
- Ética: acrescentado o alerta sobre golpe de vaga falsa (pedido de dado bancário, taxa
  ou documento por aplicativo de mensagem antes de qualquer entrevista formal) e a
  consequência trabalhista de informação falsa em processo seletivo.
- Todo texto reescrito em português brasileiro, com nomes de tecnologia mantidos em inglês.
