# Dicionário de dados — o que preencher (dados REAIS da dissertação)

> As linhas de EXEMPLO nos `.csv` (`status = EXEMPLO_APAGAR`, ids `EXAMPLE_DELETE`,
> valores 999) são ilustrativas e **não** reproduzem o artigo. Apague-as e preencha
> com os valores reais do CMMS.

## `panel-template.csv` — painel equipamento × mês

| Coluna | Tipo | Definição | Regra |
|---|---|---|---|
| `equipment_id` | texto | Código anonimizado do equipamento (ex.: EQ01…EQ23). Sem nome real. | 23 equipamentos no total |
| `line` | L1/L2/L3 | Linha de produção | 3 linhas |
| `month_index` | 1–12 | Mês do estudo (1 = jan, 12 = dez de 2025) | 12 meses/equipamento |
| `quarter` | Q1–Q4 | Trimestre correspondente | — |
| `phase_active_barrier` | baseline/B1/B2/B3/B4 | Barreira já ativa naquele ponto | B1 em Q1, B2 em Q2, B3 em Q3, B4 em Q4 |
| `availability` | 0–1 | Disponibilidade = MTBF/(MTBF+MTTR) no mês | valor real do CMMS |
| `mtbf_hours` | número | MTBF no mês (horas) | real |
| `mttr_hours` | número | MTTR no mês (horas) | real |
| `retained_16` | 0/1 | 1 = está no painel balanceado de 16; 0 = um dos 7 excluídos | **exatamente 16 com valor 1** |
| `status` | texto | Deixe vazio nas linhas reais; apague as `EXEMPLO_APAGAR` | — |

**Regra dos 7 excluídos (o conselho exige justificar isto):** para cada equipamento
com `retained_16 = 0`, anote no README **por que** foi excluído (comissionado no
meio do período / reforma / lacuna crônica de registro no CMMS). É critério de
exclusão — um revisor da RESS pede a justificativa.

**Checagem que farei ao receber:** os 16 equipamentos retidos, agregados por fase,
têm de regenerar disponibilidade 0,6213 → 0,7987 → 0,8807 → 0,8807 → 0,9340 e o
modelo misto χ²(3)=80,51 / F(3,60)=48,21. Se **não** regenerarem, o problema não é o
CSV — é um número do artigo que precisa ser corrigido (aviso do conselho).

## `barrier-compliance-template.csv` — desempenho por barreira

| Coluna | Definição | Regra |
|---|---|---|
| `barrier` | B1–B4 (preventivas), M1–M3 (mitigadoras) | 7 barreiras |
| `demands_n` | nº de **demandas reais** à barreira (denominador) | ver nota B3 |
| `conforming_n` | nº de demandas atendidas conforme a especificação (numerador) | ≤ `demands_n` |
| `proxy_definition` | o que conta como "demanda" e como "conforme" | — |
| `observation_window` | data inicial–final da medição | preencher datas reais |

**Nota crítica B3 (materiais):** o denominador **não** é SKU-dia. Um SKU-dia sem
stockout **não é uma demanda** — é exposição. A demanda real é uma **requisição/
retirada de um item Classe-A**. Preencha `demands_n` com o nº de retiradas Classe-A
e `conforming_n` com quantas foram atendidas sem stockout. (Isto corrige o ponto #5
do revisor Q1 e muda o PFD de B3.)

**Janelas (ponto #6 do revisor):** cada barreira tem janela própria. Anote datas
reais — B3 não pode ser "365 dias pós-Q3", e B4 não pode ser "12 meses pós-Q4" num
estudo de 12 meses.
