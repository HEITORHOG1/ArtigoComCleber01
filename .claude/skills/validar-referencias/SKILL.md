---
name: validar-referencias
description: Valida integridade das referencias bibliograficas do artigo Bow-Tie. Detecta citacoes orfas, refs nao citadas, labels quebrados, figuras/tabelas sem referencia no texto. Use com /validar-referencias
allowed-tools: Read Grep Glob Bash
effort: high
---

# Skill: Validacao de Referencias e Integridade Bibliografica (Artigo Bow-Tie)

Esta skill valida o manuscrito do artigo derivado da dissertacao do Cleber. Roda quando o artigo ja tem ao menos um draft com `.tex` (ou `.md`) e um `.bib`. Adapta os comandos para a estrutura final escolhida (artigo unico vs. mestre + capitulos).

## Verificacao 1: Citacoes no Texto vs .bib

Pressuponha o diretorio do artigo em `g:/ArtigoComCleber01/`. Ajuste os caminhos abaixo conforme a estrutura final do manuscrito (ex.: `manuscript.tex`, `references.bib`).

```bash
cd "g:/ArtigoComCleber01"

# Extrair todas as chaves citadas no manuscrito (LaTeX natbib/biblatex)
grep -roh '\\cite[tp]*{[^}]*}' . --include='*.tex' \
  | grep -oh '[a-zA-Z0-9_:-]*' | sort -u > /tmp/cited_keys.txt

# Extrair todas as chaves definidas no .bib
grep -oh '@[a-zA-Z]*{[^,]*' references.bib 2>/dev/null \
  | sed 's/@[a-zA-Z]*{//' | sort -u > /tmp/bib_keys.txt

# Citadas mas nao no .bib (PROBLEMA CRITICO - citacao orfa)
echo "=== CITADAS MAS NAO EXISTEM NO .BIB ==="
comm -23 /tmp/cited_keys.txt /tmp/bib_keys.txt

# No .bib mas nunca citadas (limpeza recomendada)
echo "=== NO .BIB MAS NUNCA CITADAS ==="
comm -13 /tmp/cited_keys.txt /tmp/bib_keys.txt
```

## Verificacao 2: Labels e Refs

```bash
# Todos os \label{} definidos
grep -roh '\\label{[^}]*}' . --include='*.tex' | sort -u > /tmp/labels.txt

# Todos os \ref{} / \autoref{} / \cref{} usados
grep -roh '\\\(ref\|autoref\|cref\|Cref\){[^}]*}' . --include='*.tex' | sort -u > /tmp/refs.txt
```

- [ ] Todo `\ref{}` tem `\label{}` correspondente?
- [ ] Todo `\label{}` e referenciado pelo menos uma vez?

## Verificacao 3: Figuras e Tabelas

- [ ] Toda `\begin{figure}` tem `\label{fig:...}`?
- [ ] Toda `\begin{table}` tem `\label{tab:...}`?
- [ ] Todo `\label{fig:...}` e referenciado com `\ref{fig:...}` no texto ANTES da figura?
- [ ] Todo `\label{tab:...}` e referenciado com `\ref{tab:...}` no texto ANTES da tabela?
- [ ] Cada figura/tabela tem caption que faz sentido sem o texto principal?
- [ ] Toda figura adaptada da dissertacao do Cleber esta creditada (ex.: "Source: adapted from Esteves, 2026")?

## Verificacao 4: Qualidade do .bib

Verifique `references.bib`:

- [ ] Encoding UTF-8 preservado (caracteres com acento, til, cedilha)?
- [ ] Campos obrigatorios preenchidos (author, title, year, journal/booktitle)?
- [ ] DOIs presentes quando disponivel (Crossref ou DataCite)?
- [ ] Sem entradas duplicadas (mesma referencia com chaves diferentes)?
- [ ] Chaves seguem padrao consistente (sobrenome+ano+keyword, ex.: `wireman2003pyramid`)?
- [ ] Bow-Tie / barrier analysis tem fontes seminais incluidas (ISO 17776, Visser 1995, CCPS guideline)?
- [ ] Wireman (2003) e outras refs centrais da Piramide da Manutencao no .bib?

## Verificacao 5: Compilacao Cruzada

```bash
cd "g:/ArtigoComCleber01"

# Warnings de citacao
grep -i "Citation.*undefined" *.log 2>/dev/null

# Warnings de referencia
grep -i "Reference.*undefined" *.log 2>/dev/null

# Labels multiplicados
grep -i "multiply defined" *.log 2>/dev/null
```

## Verificacao 6: Consistencia com a Dissertacao Base

- [ ] Toda afirmacao quantitativa do artigo (62,13% -> 93,81%, ROI 685%, +31,68 pp etc.) tem fonte na dissertacao do Cleber?
- [ ] A divergencia ROI 685% (PT) vs 8.582% (EN) foi resolvida com o autor antes da submissao?
- [ ] Se o artigo cita "Esteves (2026)" para dados, a entrada no .bib aponta para a dissertacao com URL/DOI institucional?

## Formato do Relatorio

```markdown
## Relatorio de Integridade de Referencias - Artigo Bow-Tie

### Citacoes Orfas (no texto, nao no .bib): X
1. \cite{key} em arquivo.tex:linha

### Referencias Nao Citadas (no .bib, nunca usadas): X
1. @article{key} - pode remover

### Labels Quebrados: X
1. \ref{label} sem \label{} correspondente

### Figuras/Tabelas Sem Referencia no Texto: X
1. fig:nome em arquivo.tex nunca mencionada

### Problemas no .bib: X
1. Entrada sem DOI: key
2. Campos faltando: key (falta journal)

### Inconsistencias com a Dissertacao
1. Numero X citado no artigo nao consta no PDF da dissertacao

### Acoes Recomendadas
1. [CRITICO] ...
2. [LIMPEZA] ...
```
