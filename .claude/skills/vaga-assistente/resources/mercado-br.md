# Mercado Brasileiro — o que muda em relação ao padrão internacional

Este arquivo é a diferença entre um currículo genérico traduzido e um currículo que
funciona no Brasil. Consulte antes de qualquer material de candidatura.

## 1. Dados pessoais: o que sai do currículo

O modelo antigo brasileiro pedia foto, idade, estado civil, CPF e endereço completo.
Isso hoje trabalha contra o candidato: alimenta viés inconsciente e expõe dado pessoal
sem necessidade (LGPD, Lei 13.709/2018 — o recrutador não precisa desses dados na triagem).

**Inclua:** nome, cidade/estado, telefone com DDD, e-mail profissional, LinkedIn, GitHub
(obrigatório para dev), portfólio ou site se houver.

**Corte:** foto, data de nascimento, idade, estado civil, filhos, CPF, RG, número da CNH,
endereço com rua e número, nacionalidade (salvo se a vaga exigir), religião, time.

**Exceções:** algumas empresas tradicionais e órgãos públicos ainda pedem foto no
formulário. Se o formulário pedir, preencha o formulário — não coloque no PDF do currículo.

## 2. ATS brasileiro

As plataformas mais usadas no Brasil e como cada uma filtra:

| Plataforma | Como filtra | Implicação prática |
|---|---|---|
| **Gupy** | Match por requisitos declarados + testes (lógica, comportamental/DISC, às vezes inglês). O currículo em PDF é lido, mas o peso maior está nas respostas do formulário | Responda cada pergunta do formulário com atenção; ele pesa mais que o PDF. Reserve tempo — o processo tem etapas dentro da própria plataforma |
| **Solides** | Perfil comportamental (Profiler) logo na inscrição | O teste comportamental barra antes da análise técnica. Responda com consistência, não com o que "parece certo" |
| **Kenoby / Compleo** | Triagem por palavra-chave e perguntas eliminatórias | Palavra-chave literal importa |
| **Abler, Vagas.com, InfoJobs, Catho** | Busca textual do recrutador na base | Título do currículo e headline precisam conter o nome do cargo |
| **LinkedIn Recruiter** | Busca booleana por skills e cargo | Preencha a seção "Competências"; ela é indexada separadamente |

**Regra de ouro do ATS:** escreva o termo do jeito que a vaga escreveu. Se a vaga diz
"React.js", escreva "React.js" pelo menos uma vez (pode repetir "React" no resto).
Se diz "Node", não escreva só "NodeJS". Cite sigla e extenso na primeira ocorrência:
"API REST", "CI/CD (integração contínua)".

**Formato do arquivo:** PDF gerado a partir de texto (nunca imagem/scan). Uma coluna só.
Sem caixa de texto, sem cabeçalho/rodapé com informação essencial, sem ícone no lugar
de palavra, sem tabela para diagramar a página. Fonte comum. Nome do arquivo:
`Nome-Sobrenome-Cargo.pdf`.

## 3. Modelo de contratação: CLT, PJ, cooperado, estágio

O mesmo número significa coisas diferentes. Nunca compare CLT e PJ pelo valor bruto.

- **CLT** — salário + 13º + férias com 1/3 + FGTS (8%) + INSS e IRRF descontados na fonte.
  Somando 13º, férias e FGTS, o custo anual fica em torno de **1,33 salário/mês** além
  do bruto. Benefícios (VR/VA, plano de saúde, PLR) entram por fora.
- **PJ** — valor cheio, sem benefício legal. A pessoa paga impostos (Simples Nacional,
  tipicamente 6% a 15,5% no Anexo III/V dependendo do fator R), contabilidade
  (~R$ 200–400/mês), INSS por conta própria, e não tem 13º, férias remuneradas nem FGTS.
- **Regra de conversão prática:** para manter o mesmo padrão de vida, **PJ costuma
  precisar de 25% a 40% a mais** que o bruto CLT. Faça a conta com a pessoa antes dela
  responder a pretensão salarial; não chute o percentual — dependa dos benefícios reais
  que ela perde.
- **Cooperado / "PJ com benefícios"** — modelo híbrido comum em consultorias. Confirme
  o que exatamente é oferecido antes de comparar.
- **Estágio** — bolsa + auxílio-transporte, sem encargos, exige matrícula ativa e
  convênio com instituição de ensino. Carga máxima 6h/dia, 30h/semana (Lei 11.788/2008).
- **Jovem Aprendiz** — CLT com carga reduzida, exige curso de aprendizagem.

## 4. Pretensão salarial

Campo obrigatório em quase todo formulário brasileiro. Deixar em branco ou escrever
"a combinar" costuma travar o envio ou derrubar a candidatura.

**Como responder:**

1. Pesquise a faixa antes: Glassdoor Brasil, Love Mondays, pesquisa salarial da
   Programathor/Coodesh, levantamento anual da Stack Overflow (recorte Brasil),
   grupos e canais da área. Peça também que a pessoa pergunte à rede dela.
2. Dê **faixa**, não número único, e ancore no topo do que é realista:
   "Entre R$ X e R$ Y, considerando o pacote completo de benefícios."
3. Sempre declare o regime: "R$ X CLT" ou "R$ Y PJ". Sem isso, a resposta é ambígua.
4. Se o formulário aceitar só um número, use o **meio-superior** da faixa pesquisada.
5. Se perguntarem o salário atual: no Brasil não há proibição legal de perguntar, mas a
   pessoa não é obrigada a responder. Alternativa: "Prefiro falar da minha pretensão para
   esta vaga, que é R$ X a R$ Y."

**Nunca** oriente a pessoa a mentir o salário atual. Oriente a redirecionar para a
pretensão.

## 5. Vagas remotas internacionais

Comum na área de tecnologia: contratação PJ pagando em dólar/euro, via plataforma
(Deel, Remote, Ontop) ou invoice direto.

Pontos a levantar com a pessoa:
- Câmbio e IOF na conversão; conta internacional (Wise, Nomad, Husky) reduz custo.
- Tributação: recebimento como PJ (Simples) vs. carnê-leão como pessoa física — muda muito.
  Recomende consultar contador; não dê a resposta tributária definitiva.
- Fuso horário e sobreposição exigida ("overlap"). Confirme antes de avançar no processo.
- Entrevista em inglês é praticamente certa. Prepare o pitch de 45 segundos em inglês
  também — veja `resources/entrevista.md`.

## 6. Currículo: extensão e idioma

- **1 página** para júnior e pleno. 2 páginas só com histórico longo e relevante.
- **Português** para vaga brasileira; **inglês** para vaga internacional ou quando a
  descrição da vaga estiver em inglês. Manter duas versões vale a pena para dev.
- Ordem para quem tem pouca experiência: contato → headline → resumo → **projetos** →
  experiência → formação → competências. Projetos sobem quando são a evidência mais forte.
- Ordem para quem já tem experiência relevante: contato → headline → resumo →
  competências → experiência → projetos → formação.

## 7. LinkedIn (o que o recrutador brasileiro olha primeiro)

- **Headline** com o cargo-alvo literal, não frase inspiracional:
  `Desenvolvedor Front-end | React, TypeScript, Next.js` funciona;
  `Apaixonado por tecnologia e desafios` não.
- **Foto** — no LinkedIn a foto ajuda (perfil com foto recebe muito mais visualização).
  No PDF do currículo, não.
- **Seção "Sobre"** em primeira pessoa, 3 a 5 linhas, terminando com o que a pessoa procura.
- **Competências** preenchidas com os termos da vaga-alvo — é campo indexado na busca
  do recrutador.
- **"Open to work"**: o selo verde público aumenta alcance; a opção "somente recrutadores"
  evita expor a busca ao empregador atual. Explique a diferença e deixe a escolha com a pessoa.
- Perfil em português, com versão em inglês se buscar vaga internacional.

## 8. Etapas típicas do processo brasileiro em tecnologia

1. Inscrição no ATS (formulário + currículo)
2. Testes da plataforma (lógica, comportamental, às vezes inglês)
3. Triagem com RH / people (20–30 min, fit e pretensão salarial)
4. Teste técnico ou desafio para casa (prazo comum: 3 a 7 dias)
5. Entrevista técnica (code review do desafio, perguntas de fundamento, às vezes live coding)
6. Entrevista com gestor / cultural
7. Proposta

Prepare a pessoa etapa por etapa, não tudo de uma vez.
