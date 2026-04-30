---
name: validar-coerencia
description: Valida coerencia interna do artigo Bow-Tie. Verifica se RQs sao respondidas, se abstract bate com conclusao, se promessas da introducao sao cumpridas, se a moldura Bow-Tie esta consistente. Use com /validar-coerencia [secoes-ou-all]
argument-hint: "[secoes-ou-all]"
allowed-tools: Read Grep Glob Bash
effort: max
---

# Skill: Validacao de Coerencia Interna (Artigo Bow-Tie - Cleber)

Esta e a verificacao que reviewers fazem primeiro: ler abstract, pular para conclusao, comparar. Depois verificar se cada RQ foi respondida e se a lente Bow-Tie esta coerente. Faca o mesmo.

## Verificacao 1: Abstract Estruturado <-> Conclusao

Abstract da JQME deve seguir Purpose / Design / Findings / Originality. Compare com a Conclusao do artigo:

- [ ] **Purpose** declarado no abstract bate com o problema de pesquisa apresentado na introducao?
- [ ] **Design / methodology** descrito sucintamente no abstract corresponde a metodologia detalhada na secao de Methodology?
- [ ] **Findings** do abstract sao confirmados na Discussion / Results com numeros consistentes?
- [ ] **Originality / value** do abstract bate com a contribuicao destacada na Conclusion?
- [ ] Tudo que o abstract promete, a conclusao confirma com resultado?
- [ ] A conclusao nao afirma algo que o abstract nao menciona?
- [ ] Os numeros (62,13%, 93,81%, +31,68 pp, ROI 685%, 46 dias) batem entre abstract, secao de resultados e conclusao?

## Verificacao 2: RQs Respondidas

Leia as RQs apresentadas na Introducao e verifique se cada uma e respondida explicitamente nas secoes de Findings/Discussion:

| RQ | Onde e respondida? | Resposta explicita? | Evidencia apresentada? |
|----|-------------------|--------------------|-----------------------|
| RQ1 (impacto das praticas fundamentais) | Sec X.Y | Sim/Nao | Sim/Nao |
| RQ2 (potencial de melhoria sequencial) | Sec X.Y | Sim/Nao | Sim/Nao |
| RQ3 (classe mundial sem EC avancada) | Sec X.Y | Sim/Nao | Sim/Nao |
| RQ4 (sequencial vs. simultaneo) | Sec X.Y | Sim/Nao | Sim/Nao |

Cada RQ DEVE ter resposta explicita com evidencia. Se nao tem, e problema critico antes da submissao.

## Verificacao 3: Coerencia da Moldura Bow-Tie

A lente Bow-Tie e a contribuicao nova do artigo (nao esta na dissertacao). Verifique:

- [ ] **Top event** definido claramente uma unica vez (sem ambiguidade)?
- [ ] **Ameacas (threats)** mapeadas a esquerda do diagrama batem com causas discutidas na introducao?
- [ ] **Consequencias** a direita batem com impactos descritos na introducao (queda de disponibilidade, ROI negativo, etc.)?
- [ ] **Barreiras preventivas** correspondem as Linhas 1-4 da Piramide da Manutencao do Cleber?
- [ ] **Barreiras mitigativas** correspondem ao protocolo + sistema de metricas + modelo de maturidade?
- [ ] O diagrama Bow-Tie e referenciado no texto antes de aparecer?
- [ ] A discussao de implementacao sequencial vs. simultanea usa o vocabulario Bow-Tie de forma consistente (e.g., "barriers in series" vs. "missing barriers")?

## Verificacao 4: Promessas da Introducao -> Entregas

Busque na introducao todas as afirmacoes de contribuicao e verifique se cada uma foi cumprida:

- [ ] "Estudo de caso longitudinal de 12 meses" -> Section de Methodology + Findings descrevem os 4 trimestres de 2025?
- [ ] "Analise Bow-Tie da implementacao prematura" -> Diagrama Bow-Tie completo apresentado?
- [ ] "Comparativo sequencial vs. simultaneo" -> Comparacao explicita esta na Discussion?
- [ ] "Validacao empirica" -> ANOVA / Tukey / regressao reportadas com p-valores?
- [ ] "Triangulacao de dados" -> CMMS + entrevistas + observacao mencionados na Methodology?

## Verificacao 5: Consistencia com a Dissertacao Base

A dissertacao do Cleber (PDF em `g:/ArtigoComCleber01/`) e fonte primaria. Verifique:

- [ ] Numeros do artigo batem exatamente com a dissertacao (62,13%, 93,81%, +17,74 pp para L1, etc.)?
- [ ] Estrutura da Piramide (10 linhas em 4 niveis) descrita corretamente?
- [ ] Caso (industria brasileira manufatura, Sudeste, 850 funcionarios, 3 linhas) bate?
- [ ] Periodo (jan-dez 2025, 4 fases trimestrais) bate?
- [ ] Inconsistencia de ROI (685% PT vs 8.582% EN da dissertacao) foi tratada (escolher uma e justificar)?

## Verificacao 6: Fluxo Narrativo da Secao

Leia as aberturas e fechamentos das secoes principais:

- [ ] Introducao termina conectando com a revisao de literatura (gap)?
- [ ] Revisao de literatura termina justificando a metodologia (Bow-Tie + caso)?
- [ ] Methodology termina preparando os Findings?
- [ ] Findings conectam com Discussion (interpretacao)?
- [ ] Discussion conecta com Implications (Theoretical / Practical)?
- [ ] Implications conectam com Conclusion?
- [ ] Conclusion fecha o ciclo voltando ao Purpose?

## Verificacao 7: Sem Redundancia Entre Secoes

Busque conteudo repetido (ver tambem skill `detectar-redundancia`):

- [ ] Conceito de Bow-Tie e definido UMA vez (na Methodology) e nao reexplicado em Findings/Discussion?
- [ ] Piramide da Manutencao explicada uma vez na Literature Review e referenciada depois?
- [ ] Numeros centrais aparecem no abstract + uma vez nos Findings (nao em todas as secoes)?

## Formato do Relatorio

```markdown
## Relatorio de Coerencia - Artigo Bow-Tie

### Status Geral: [COERENTE / PARCIALMENTE COERENTE / INCOERENTE]

### Abstract Estruturado <-> Conclusao
[resultado]

### RQs Respondidas: X/4
[tabela detalhada]

### Coerencia da Moldura Bow-Tie
[resultado: top event, ameacas, consequencias, barreiras]

### Promessas Cumpridas: X/Y
[detalhes]

### Consistencia com a Dissertacao do Cleber
[resultado, com destaque para divergencia de ROI se nao resolvida]

### Problemas de Coerencia Encontrados
1. [CRITICO] ...
2. [MODERADO] ...

### Acoes Recomendadas (por prioridade)
1. ...
```
