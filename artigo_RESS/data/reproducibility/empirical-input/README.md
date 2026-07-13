# Entrada empírica obrigatória — artigo RESS

Esta pasta é a única entrada autorizada para reconstruir os resultados empíricos
do artigo. Os CSVs estão vazios porque o extrato real do CMMS e os registros
financeiros não estão no workspace.

Não copie dados de `synthetic-demo` para cá. Não ajuste observações para atingir
as estatísticas já escritas no manuscrito. O fluxo correto é:

```text
dados reais -> validação -> agregação -> modelos -> CSVs derivados -> artigo
```

Se um resultado calculado divergir do artigo, o artigo deve ser corrigido.

## Arquivos necessários

### `equipment-registry.csv`

Uma linha por equipamento anonimizado. `analysis_role` deve ser um dos valores:

- `primary`: equipamento incluído na coorte principal;
- `holdout`: equipamento com dados suficientes reservado antes da análise;
- `excluded`: equipamento não analisável, com justificativa em `exclusion_reason`.

Os números hoje alegados no manuscrito exigiriam 23 equipamentos cadastrados,
16 como `primary` e sete classificados de forma comprovável como `holdout` ou
`excluded`. Esses totais não devem ser forçados se o cadastro real disser outra coisa.

### `equipment-monthly.csv`

Uma linha por equipamento e mês. Para os 16 equipamentos primários e doze meses,
esperam-se 192 linhas que serão agregadas em 64 equipamento-trimestre.

- `observation_month`: `YYYY-MM`;
- `availability`: proporção entre zero e um;
- `scheduled_hours = uptime_hours + downtime_hours`;
- quando houver falhas, `mtbf_hours` e `mttr_hours` devem ser valores exportados
  ou calculados conforme a definição documentada pelo CMMS;
- `source_record_id` deve permitir auditoria contra o extrato original.

Não preencha valores mensais interpolando as quatro médias trimestrais.

### `phase-calendar.csv`

Define as datas reais e resolve a ambiguidade atual entre “Q1 baseline” e “B1
ativada em Q1”. Os períodos não podem se sobrepor e cada registro mensal deve
pertencer a exatamente uma fase.

### `barrier-demands.csv`

Uma linha por demanda real da barreira:

- B1: tarefa elegível auditada; sucesso = procedimento executado conforme;
- B2: ordem planejada com vencimento; sucesso = encerrada na janela definida;
- B3: requisição/retirada real de item Classe A; sucesso = atendida sem stockout;
- B4: sinal de degradação elegível; sucesso = detectado e tratado antes da falha.

SKU-dia não é demanda de B3. Pontuação de maturidade também não é ensaio binomial.

### `service-orders.csv`

Uma linha por ordem de serviço. Para sustentar “1.247 ordens”, precisam existir
1.247 IDs únicos e rastreáveis. Datas de fechamento não podem anteceder abertura;
duração de downtime precisa fechar com início/fim quando ambos existirem.

### `financial-records.csv`

Uma linha por lançamento ou hipótese identificável. Use:

- `record_type`: `investment` ou `benefit`;
- `realised_or_estimated`: `realised` ou `estimated`;
- `source_document`: nota, contrato, razão contábil, relatório ou memória de cálculo.

ROI observado não pode misturar benefícios realizados e projeções sem separá-los.

## Executar a validação

```powershell
python validate_inputs.py
```

Enquanto os arquivos estiverem vazios, o validador termina com erro e informa os
dados faltantes. Isso é intencional: impede que templates ou dados sintéticos sejam
tratados como evidência empírica.

