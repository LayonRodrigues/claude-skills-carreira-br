# Skills de Carreira BR

Cinco skills para o Claude ajudar em candidatura a vaga no Brasil: currículo sob medida,
auditoria de ATS, carta de apresentação, mensagem para recrutador, preparação de
entrevista, pretensão salarial CLT × PJ e acompanhamento das candidaturas.

Tudo em português brasileiro, com as regras do mercado daqui — não é tradução de material
americano.

## O que tem dentro

| Skill | Para quê |
|---|---|
| `vaga-assistente` | Fluxo completo, do anúncio da vaga ao follow-up. **Comece por ela.** |
| `curriculo-otimizador` | Adapta o currículo a uma vaga específica, com auditoria de palavras-chave |
| `carta-apresentacao` | Carta, e-mail de candidatura, ou o campo "por que essa vaga?" do formulário |
| `entrevista-coach` | Preparação por etapa, histórias STAR, pretensão salarial, negociação |
| `rastreador-candidaturas` | Planilha CSV com status, próxima ação e balanço semanal |

## O que ele faz diferente de "pedir ajuda pro ChatGPT"

**Não inventa nada.** Nenhuma skill acrescenta ferramenta, número, cargo ou formação que
você não tenha. Onde falta dado, ela marca `[confirmar número, se for verdade]` e pergunta.
Currículo inflado morre no teste técnico — e informação falsa em processo seletivo pode
dar justa causa depois da contratação.

**Sabe como funciona ATS brasileiro.** Gupy, Solides, Kenoby e Abler filtram de formas
diferentes: a Gupy pesa mais as respostas do formulário que o PDF; a Solides barra no
teste comportamental antes de olhar o técnico. As skills tratam cada uma como ela é.

**Currículo com padrão brasileiro atual.** Sem foto, sem idade, sem estado civil, sem CPF,
sem endereço completo — motivo e exceções documentados. Uma coluna, PDF com texto
selecionável, uma página para júnior e pleno.

**CLT e PJ não se comparam pelo bruto.** PJ costuma precisar de 25% a 40% a mais para o
mesmo padrão de vida, contando 13º, férias, FGTS, INSS e contabilidade. A skill faz essa
conta antes de você responder o campo "pretensão salarial".

**Tem material específico para quem está começando.** Como transformar projeto de portfólio
em evidência, o que fazer no desafio técnico, as perguntas de fundamento que caem em
entrevista júnior de front e back, e como falar da falta de experiência sem mentir e sem
pedir desculpa.

## Instalação

Guia completo em [INSTALACAO.md](INSTALACAO.md). Resumo:

### Claude Code

```bash
git clone https://github.com/LayonRodrigues/claude-skills-carreira-br.git
mkdir -p ~/.claude/skills
cp -R claude-skills-carreira-br/.claude/skills/* ~/.claude/skills/
```

Reinicie o Claude Code. Pronto — as skills entram sozinhas quando você fala do assunto.

### App Claude (claude.ai ou desktop)

Compacte a pasta `vaga-assistente` em um ZIP (a pasta precisa ser a raiz do ZIP, com o
`SKILL.md` dentro dela), vá em **Configurações → Capabilities → Skills** e envie.
Requer plano com skills personalizadas.

## Como usar

Não existe comando decorado. Fale normalmente:

```
Vou me candidatar pra essa vaga. Segue a descrição e meu currículo.
```
```
Adapta meu currículo pra essa vaga aqui.
```
```
Tenho entrevista técnica quarta. Me prepara.
```
```
Eles perguntaram minha pretensão salarial. A vaga é PJ. O que eu respondo?
```
```
Faz um balanço das minhas candidaturas.
```

O Claude escolhe a skill certa pela descrição de cada uma.

### Scripts opcionais (Python 3.9+, sem instalar nada)

```bash
# quais palavras da vaga faltam no seu currículo
python ~/.claude/skills/vaga-assistente/scripts/auditoria_palavras.py \
  --curriculo curriculo.md --vaga vaga.md --saida auditoria_ats.md

# registrar uma candidatura
python ~/.claude/skills/vaga-assistente/scripts/rastreador.py \
  --arquivo candidaturas.csv --empresa "Empresa" --vaga "Cargo" --status aplicado --modelo CLT

# balanço: o que está vencido e o que vence essa semana
python ~/.claude/skills/vaga-assistente/scripts/rastreador.py --arquivo candidaturas.csv --resumo
```

Os scripts são atalho, não requisito — o Claude faz o mesmo trabalho conversando.

## Limites

- Isto ajuda a **apresentar** melhor o que você já tem. Não substitui aprender o que falta.
- Cobertura de palavra-chave não é nota nem garantia de aprovação em ATS nenhum.
- Faixa salarial muda por cidade, porte de empresa e ano. Pesquise antes de usar qualquer
  número como referência.
- Questão tributária de PJ e recebimento em moeda estrangeira: consulte um contador.
  As skills apontam o que perguntar, não dão a resposta fiscal.

## Créditos

Fork em português brasileiro de
[Faizee-Asad/job-seeker-claude-skills](https://github.com/Faizee-Asad/job-seeker-claude-skills)
(MIT). O que mudou em relação ao original está em [MUDANCAS.md](MUDANCAS.md).

## Licença

MIT — veja [LICENSE](LICENSE).
