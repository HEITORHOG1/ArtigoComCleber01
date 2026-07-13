# Dados necessários para fechar o artigo RESS

Cleber,

para tornar o artigo reproduzível e eliminar o risco de integridade, precisamos do
extrato original que sustenta as análises. Os arquivos atualmente no repositório
contêm apenas quatro/cinco médias agregadas e pertencem à versão JQME/dissertação;
eles não reproduzem os números da RESS nem o modelo de 64 observações.

Por favor, enviar, sem pré-ajustar os valores ao artigo:

1. cadastro anonimizado dos 23 equipamentos, informando quais 16 entraram na
   análise e o motivo documentado de cada exclusão;
2. disponibilidade, horas programadas, uptime, downtime, falhas, MTBF e MTTR por
   equipamento e mês durante todo o período;
3. calendário real com datas de ativação de B1, B2, B3 e B4;
4. as 1.247 ordens de serviço anonimizadas, com equipamento, tipo, abertura,
   fechamento e downtime;
5. demandas e sucessos de cada barreira — especialmente retiradas Classe A para
   B3 e sinais elegíveis para B4;
6. memória financeira com lançamentos ou fontes que somem investimento e
   benefício, distinguindo valores realizados de estimativas;
7. scripts originais usados para ANOVA, Tukey, ROI ou qualquer tratamento de dados;
8. definição exata de disponibilidade e regras de limpeza/exclusão adotadas.

Formatos CSV estão prontos em:

`artigo_RESS/data/reproducibility/empirical-input/`

Não há necessidade de informar nomes reais de equipamentos, pessoas, fornecedores
ou da organização. IDs podem ser anonimizados, desde que permaneçam estáveis entre
os arquivos.

Há uma inconsistência que só os dados brutos resolvem: as médias, desvios-padrão e
(n=16) do Apêndice B.3 implicam (F\approx239,96), enquanto o Apêndice B.1
informa (F=47,83). Também existem divergências 93,81 vs. 93,40, Tukey
(p<0,001) vs. (p=0,233), e ROI 685%/46 dias vs. 682%/47 dias.

Quando os arquivos forem entregues, o pipeline recalculará tudo. Se os resultados
divergirem do manuscrito, atualizaremos o manuscrito — nunca os dados.

