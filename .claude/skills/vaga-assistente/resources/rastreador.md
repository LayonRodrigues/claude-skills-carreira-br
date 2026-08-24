# Rastreador de Candidaturas

## Colunas do CSV

```csv
empresa,vaga,status,origem,url,modelo_contratacao,faixa_salarial,data_candidatura,proxima_acao,data_proxima_acao,contato,notas,atualizado_em
```

Duas colunas foram acrescentadas em relação ao padrão internacional porque no Brasil
elas mudam a decisão: `modelo_contratacao` (CLT, PJ, estágio, cooperado) e
`faixa_salarial` (com o regime junto — "8k CLT" e "8k PJ" são vagas diferentes).

## Valores de status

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

## Exemplos de próxima ação

- Ajustar currículo
- Candidatar
- Cobrar retorno do recrutador
- Preparar triagem com RH
- Entregar desafio técnico
- Revisar projetos do portfólio
- Mandar agradecimento
- Verificar status

## Regras

- Uma linha por empresa + vaga. Atualize a linha existente em vez de duplicar.
- Preserve as notas antigas ao atualizar; acrescente, não sobrescreva.
- Se não houver data para a próxima ação, sugira uma razoável (padrão: 7 dias úteis).
- Datas no formato `AAAA-MM-DD` — ordena corretamente em qualquer planilha.
- Não guarde dado sensível: CPF, endereço, telefone de terceiros, informação de saúde.
- Ao abrir no Excel brasileiro, o CSV pode vir com tudo em uma coluna: use
  Dados → Texto para Colunas → separador vírgula, ou abra no Google Sheets.

## Resumo semanal

Quando a pessoa pedir um balanço, entregue:

- quantas candidaturas por status
- quais ações estão vencidas (data da próxima ação já passou)
- quais vagas estão paradas há mais de 15 dias sem retorno (candidatas a encerrar)
- o que fazer nos próximos 7 dias, em ordem

Processo de vaga é longo e a sensação de estagnação é o que faz a pessoa desistir.
O balanço existe para mostrar movimento real.
