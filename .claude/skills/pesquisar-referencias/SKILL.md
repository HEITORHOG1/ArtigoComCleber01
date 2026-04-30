---
name: pesquisar-referencias
description: Pesquisa e adiciona referencias academicas ao BibTeX do artigo Bow-Tie do Cleber. Use com /pesquisar-referencias [tema-ou-RQ]
argument-hint: "[tema-ou-RQ]"
allowed-tools: Read Edit Write Bash Grep Glob WebSearch WebFetch
effort: high
---

# Skill: Pesquisa de Referencias Academicas (Artigo Bow-Tie - Cleber)

## Escopo Autorizado

- EXCLUSIVAMENTE para completar bibliografia do artigo derivado da dissertacao do Cleber
- SOMENTE artigos academicos peer-reviewed, capitulos de livro e padroes (ISO/IEC) reconhecidos
- Foco temporal: 2015-2026, com prioridade para 2020-2026
- Classicos aceitos para conceitos fundamentais (ex.: Wireman, 2003; Moubray, 1997)

## Bases de Dados Autorizadas

1. **Scopus** - Multidisciplinar (preferida)
2. **Web of Science** - Citacoes de alto impacto
3. **IEEE Xplore** - Engenharia, RAMS proceedings, IEEE Trans. Reliability
4. **ScienceDirect / Elsevier** - RESS, Process Safety, Safety Science
5. **Emerald Insight** - Journal of Quality in Maintenance Engineering
6. **Google Scholar** - Complementar (verificar sempre o venue)

## Termos de Busca por Eixo Tematico

### Eixo 1 - Praticas Fundamentais e Piramide da Manutencao
- "World Class Maintenance Pyramid"
- "maintenance maturity model"
- "fundamental maintenance practices"
- "maintenance planning and scheduling"
- "spare parts management" / "MRO inventory"
- "proactive maintenance" / "condition-based maintenance"

### Eixo 2 - Implementacao Prematura / Sequencial vs. Simultanea
- "premature reliability engineering implementation"
- "sequential implementation maintenance practices"
- "maintenance program failure factors"
- "Industry 4.0 maintenance ROI"
- "digital maintenance failure rate"

### Eixo 3 - Bow-Tie Analysis (lente nova do artigo)
- "Bow-Tie analysis" / "bowtie risk assessment"
- "barrier-based risk management"
- "preventive and mitigative barriers"
- "Bow-Tie maintenance" / "Bow-Tie reliability"
- "LOPA Layer of Protection Analysis" (correlato)

### Eixo 4 - Disponibilidade, MTBF, ROI em Manutencao
- "equipment availability industrial"
- "MTBF MTTR improvement case study"
- "maintenance ROI longitudinal study"
- "diminishing returns maintenance investment"

### Eixo 5 - Padroes
- ISO 55000 (Asset Management)
- ISO 14224 (Reliability data collection)
- IEC 61882 (HAZOP) / IEC 61511 (SIS)
- ABNT NBR 5462 (Confiabilidade e mantenabilidade)

## Criterios de Selecao

1. Relevancia direta com as RQs do Cleber e/ou com a moldura Bow-Tie do artigo
2. Periodo: 2015-2026 (prioridade 2020-2026); classicos aceitos para conceitos fundamentais
3. Qualidade: journals indexados (Scopus, Web of Science) ou conferencias top-tier (RAMS, ESREL)
4. Idioma: ingles (preferencial para artigo internacional) ou portugues
5. Tipo: research papers, systematic reviews, conference papers de venues reputados, padroes formais

## Formato BibTeX Obrigatorio

```bibtex
@article{sobrenome2024keyword,
  author  = {Sobrenome, Nome and Segundo, Nome},
  title   = {Titulo Completo do Artigo},
  journal = {Nome do Journal},
  volume  = {X},
  number  = {Y},
  pages   = {XX--YY},
  year    = {2024},
  doi     = {10.xxxx/xxxxx},
  keywords = {bow-tie, reliability engineering, maintenance, availability}
}
```

## Fluxo de Trabalho

1. Identificar qual secao do artigo / RQ precisa de mais referencias
2. Buscar nas bases autorizadas usando termos relevantes
3. Verificar que o artigo EXISTE (DOI valido, abrir o link e conferir)
4. Adicionar ao BibTeX do artigo (a ser criado em `g:/ArtigoComCleber01/` quando o artigo iniciar)
5. Citar no manuscrito conforme o estilo do venue alvo

## Conexao com RQs do Cleber

| RQ  | Eixos de Busca Relevantes |
|-----|---------------------------|
| RQ1 | Eixo 1 (praticas fundamentais), Eixo 4 (MTBF/disponibilidade) |
| RQ2 | Eixo 1 (sequencial), Eixo 4 (retornos decrescentes) |
| RQ3 | Eixo 1 (classe mundial), Eixo 2 (sem EC avancada) |
| RQ4 | Eixo 2 (sequencial vs. simultaneo), Eixo 3 (Bow-Tie como avaliador) |

## RESTRICOES ABSOLUTAS

- NUNCA inventar referencias ou DOIs
- NUNCA incluir fontes nao-academicas (blogs, posts) como referencia formal
- NUNCA expandir escopo alem do nucleo Cleber + Bow-Tie
- SEMPRE verificar existencia do artigo (DOI ou link) antes de adicionar
- SEMPRE manter encoding UTF-8 no .bib
- Quando recuperar dados de uma referencia, copiar autor/titulo/ano/journal exatamente do registro oficial - nao reformular
