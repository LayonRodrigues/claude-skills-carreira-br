# Instalação

Escolha o caminho conforme onde você usa o Claude.

---

## Opção 1 — Claude Code (terminal)

### Instalar para todos os projetos

```bash
git clone https://github.com/LayonRodrigues/claude-skills-carreira-br.git
mkdir -p ~/.claude/skills
cp -R claude-skills-carreira-br/.claude/skills/* ~/.claude/skills/
```

No Windows com PowerShell:

```powershell
git clone https://github.com/LayonRodrigues/claude-skills-carreira-br.git
New-Item -ItemType Directory -Force "$HOME\.claude\skills"
Copy-Item -Recurse -Force "claude-skills-carreira-br\.claude\skills\*" "$HOME\.claude\skills\"
```

Feche e abra o Claude Code. Confira com `/skills` — as cinco devem aparecer.

### Instalar só em uma pasta

Se você prefere manter separado (por exemplo, uma pasta `busca-vaga/` com seu currículo
e as candidaturas), copie a pasta `.claude/` para dentro dela. O Claude Code carrega
skills locais automaticamente quando aberto ali.

```bash
mkdir busca-vaga
cp -R claude-skills-carreira-br/.claude busca-vaga/
cd busca-vaga
claude
```

Essa é a opção mais organizada: currículo, vaga, cartas e `candidaturas.csv` ficam todos
na mesma pasta que as skills.

---

## Opção 2 — App Claude (claude.ai ou desktop)

Requer plano com skills personalizadas.

1. Baixe o repositório (**Code → Download ZIP** no GitHub) e descompacte.
2. Entre em `.claude/skills/`.
3. Compacte a pasta `vaga-assistente` em um ZIP.
   **A pasta precisa ser a raiz do ZIP** — ao abrir o arquivo, você deve ver
   `vaga-assistente/` e dentro dela o `SKILL.md`. Se ao abrir aparecer o `SKILL.md`
   solto, o upload falha.
4. No app: **Configurações → Capabilities → Skills → Upload skill**.
5. Ative a skill.
6. Repita para as outras quatro, se quiser. Só a `vaga-assistente` já cobre o fluxo inteiro.

---

## Testando

Abra uma conversa e mande:

```
Quero adaptar meu currículo pra uma vaga. Como funciona?
```

O Claude deve responder pedindo a descrição da vaga e o currículo, e mencionar auditoria
de palavras-chave. Se responder genericamente sobre currículo, a skill não carregou:
confira se o caminho é `~/.claude/skills/vaga-assistente/SKILL.md` e reinicie.

---

## Preparando sua pasta de trabalho

Sugestão de organização:

```
busca-vaga/
├── .claude/skills/          ← as skills
├── curriculo.md             ← seu currículo em texto (não precisa ser bonito)
├── vagas/
│   ├── nubank-frontend.md   ← a descrição colada da vaga
│   └── ifood-fullstack.md
├── candidaturas.csv         ← o rastreador
└── saidas/                  ← currículos ajustados, cartas, preparações
```

Seu currículo em Markdown simples basta. O Claude não precisa do PDF bonito — precisa
do conteúdo. O PDF vem depois, no fim do processo.

---

## Scripts (opcional)

Precisam de Python 3.9 ou superior. Nenhuma biblioteca extra.

```bash
python --version
```

Se não tiver Python, tudo funciona mesmo assim — o Claude faz o mesmo trabalho na conversa.
Os scripts só deixam mais rápido e repetível.

Validar a instalação das skills:

```bash
python ~/.claude/skills/vaga-assistente/scripts/validar_skill.py ~/.claude/skills
```

---

## Atualizando

```bash
cd claude-skills-carreira-br
git pull
cp -R .claude/skills/* ~/.claude/skills/
```

## Removendo

```bash
rm -rf ~/.claude/skills/vaga-assistente ~/.claude/skills/curriculo-otimizador \
       ~/.claude/skills/carta-apresentacao ~/.claude/skills/entrevista-coach \
       ~/.claude/skills/rastreador-candidaturas
```
