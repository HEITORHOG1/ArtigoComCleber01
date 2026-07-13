# Status dos dados — NÃO SUBMETER ESTA PASTA COMO SUPLEMENTO

O conteúdo atual não constitui um pacote reproduzível do artigo RESS.

## Classificação dos arquivos

### Agregados legados

Os arquivos abaixo reproduzem números do draft JQME/dissertação, não a versão
RESS atual:

- `availability-quarterly.csv`;
- `tukey-hsd.csv`;
- `roi-by-line.csv`;
- `investment-summary.csv`;
- `annual-benefits.csv`;
- `service-orders.csv`;
- `phase-calendar.csv`.

Eles informam 93,81%, 31,68 pp, (F=47,83), Tukey Q4–Q3 com
(p<0,001) e ROI/payback 685%/46 dias. O manuscrito RESS informa valores
diferentes. Esses CSVs não possuem observações por equipamento e não reproduzem
o modelo misto, o ICC ou qualquer holdout.

### Templates para dados reais

`reproducibility/empirical-input/` contém os esquemas corretos para receber o
extrato do CMMS, demandas de barreiras, ordens e registros financeiros. Estão
vazios até que o autor forneça os dados reais.

### Demonstração sintética

`synthetic-demo/` contém dados gerados por computador e rotulados em todas as
linhas. Servem somente para testar código e demonstrar formato. Não representam
a organização e não podem sustentar resultados empíricos.

## Inconsistência que precisa ser resolvida na fonte

A dissertação apresenta, para quatro grupos de (n=16), médias
62,13/79,87/88,09/93,81 e desvios-padrão 4,21/3,89/3,12/2,87.
Esses resumos implicam (SS_{entre}=9147,448), (SS_{dentro}=762,4125) e
(F(3,60)\approx239,96), não o (F=47,83) publicado em outra tabela.

Portanto, nem a estatística da dissertação pode ser validada sem as 64 observações
originais. Reconstruir valores individuais para encaixar as tabelas seria imputação
sintética, não recuperação de dados.

## Regra de submissão

Não enviar esta pasta à revista enquanto `validate_inputs.py` não terminar com
sucesso sobre os registros empíricos e todas as linhas de
`claims-to-reconcile.csv` não estiverem resolvidas por cálculo.

O arquivo `LICENSE` aplica-se aos agregados que os autores efetivamente decidiram
licenciar. Ele não transforma agregados legados em evidência do artigo RESS e não
autoriza divulgar registros confidenciais do CMMS sem consentimento da organização.

