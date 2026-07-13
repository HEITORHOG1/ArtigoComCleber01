# Pacote de reprodutibilidade — TEMPLATE para o Cleber preencher

> **O que isto é:** um *formulário* em branco (esquema de colunas + poucas linhas de
> EXEMPLO ilustrativo) para o Cleber preencher com os **dados reais** da dissertação.
>
> **O que isto NÃO é:** NÃO são os dados do estudo. As linhas de exemplo têm valores
> redondos e inventados **de propósito** (equipamentos "EXAMPLE_...") e **não**
> reproduzem os números do artigo. Elas existם só para mostrar o formato. **Devem ser
> apagadas** antes de qualquer uso. Nenhum destes arquivos pode ser depositado,
> submetido ou citado como se fosse o dataset real.

## Por que um template, e não os dados prontos

Os valores por-equipamento (disponibilidade mensal de cada item; contagens de
demanda/conformidade de cada barreira) são **medições reais** da planta, que existem
na dissertação/CMMS do Cleber. Ninguém pode "gerá-los" sem inventar — e inventar
dado de pesquisa é fabricação. Este template deixa claro **exatamente** o que
precisamos, para o Cleber exportar do CMMS/planilhas dele e devolver.

## Arquivos

| Arquivo | O que é | Quem preenche |
|---|---|---|
| `panel-template.csv` | Painel equipamento × mês (disponibilidade, MTBF, MTTR, fase, linha) | Cleber, com dados reais |
| `barrier-compliance-template.csv` | Por barreira: nº de demandas e nº de conformes, por período | Cleber, com dados reais |
| `DICIONARIO-DE-DADOS.md` | Definição de cada coluna + regras (base de 16, exclusão dos 7, janelas) | — (referência) |
| `analysis.R` | Script real que **regenera** todos os números do artigo a partir do painel preenchido | roda depois de preenchido |

## O que fazer (Cleber)

1. Abrir `panel-template.csv` e `barrier-compliance-template.csv`.
2. **Apagar as linhas de EXEMPLO** (as que têm `status = EXEMPLO_APAGAR`).
3. Preencher com os valores reais dos **16 equipamentos retidos** (e, se possível,
   dos **7 excluídos**, para o teste out-of-sample) × 12 meses.
4. Confirmar as janelas/denominadores por barreira no dicionário.
5. Devolver os dois CSVs preenchidos.

Com isso eu (a) **verifico** se F=48,21 / disp. 93,40% / ROI 682% e as cinco médias
do modelo misto realmente se regeneram da base de 16 (a "primeira coisa a fazer" do
conselho); (b) gero os CSVs agregados **corretos**; (c) rodo o holdout out-of-sample
— e aí "validation" pode voltar ao título. Tudo com dados reais, sem nada inventado.

## Regra dura (não violar)

Os valores de exemplo aqui **não** batem com o artigo de propósito. Se em algum
momento estes arquivos "baterem" com o artigo sem terem sido preenchidos com os
dados reais do CMMS, algo está errado — pare e verifique. Reprodutibilidade só vale
com a medição real.
