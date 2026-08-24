# Formato dos Arquivos de Saída

## Markdown primeiro

Markdown é fácil de revisar, copiar e converter. Gere estes arquivos:

- `auditoria_ats.md`
- `curriculo_ajustado.md`
- `carta.md`
- `mensagem_recrutador.md`
- `prep_entrevista.md`
- `follow_up.md`
- `pacote_candidatura.md`

E `candidaturas.csv` para o rastreador.

## Regras de formatação

- Títulos claros e curtos.
- Parágrafos curtos.
- Listas para o que precisa ser escaneado rápido.
- Nada de tabela dentro do currículo final — quebra em ATS.
- Marcadores onde houver dado a confirmar.
- Acentuação correta. Arquivo em UTF-8.

## Conversão para DOCX e PDF

Depois que a pessoa aprovar o Markdown:

- **Google Docs:** cole o texto, ajuste, e exporte em PDF. Caminho mais simples.
- **Word:** cole como texto sem formatação e aplique os estilos.
- **Pandoc** (se instalado): `pandoc curriculo_ajustado.md -o curriculo.docx`
- Nunca entregue o currículo como imagem ou scan.

Confira o PDF final: abra e tente selecionar o texto. Se não selecionar, o ATS não lê.

## Aviso de conferência

Termine todo material final de candidatura com:

```text
Confira datas, números, nomes de empresa, ferramentas e dados pessoais antes de enviar.
```
