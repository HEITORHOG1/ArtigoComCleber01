---
name: submissao-jqme
description: Regras de submissao e formatacao do Journal of Quality in Maintenance Engineering (Emerald) - venue alvo do artigo Bow-Tie do Cleber. Use ao preparar o manuscrito ou planejar a submissao.
allowed-tools: Read Edit Write Bash Grep Glob WebSearch WebFetch
---

# Skill: Submissao - Journal of Quality in Maintenance Engineering (JQME, Emerald)

## Identidade do Venue

- **Journal:** Journal of Quality in Maintenance Engineering (JQME)
- **Editora:** Emerald Group Publishing
- **URL do journal:** https://www.emeraldgrouppublishing.com/journal/jqme
- **Sistema de submissao (ScholarOne):** https://mc.manuscriptcentral.com/jqme
- **Modelo de acesso:** hibrido (subscription + Open Access opcional, sem APC se nao optar por OA)
- **Audiencia:** gestores de manutencao + pesquisadores em qualidade/manutencao - encaixa direto com o foco pratico-empirico da dissertacao do Cleber

## Como Funciona Submissao em LaTeX na Emerald

Confirmado direto no suporte da Emerald:

1. **PDF e obrigatorio** como arquivo principal do manuscrito (anonymous article file)
2. **`.tex`, `.bib` e figuras** sao subidos como **"Supplementary File Not For Review"**
3. **PDF sozinho NAO e aceito** - sempre precisa vir com o source LaTeX
4. Quem compila o LaTeX e o autor (Overleaf ou local), gerando o PDF para upload

## Pegadinha do Template

A Emerald **NAO tem template oficial em LaTeX para a JQME**. A classe antiga `ws-emerald` / `ws-ijicc` cobre algumas revistas, mas a JQME nao esta na lista oficial.

A JQME aceita qualquer compilacao que respeite a estrutura editorial - nao exige um `.cls` especifico.

## Templates Nao-Oficiais Recomendados (Overleaf)

Qualquer um dos dois serve para JQME (basta adaptar titulo, cabecalho, seguir a estrutura editorial):

1. **Emerald Publishing - Construction Innovation** (mais novo, formatacao Harvard correta - preferido):
   https://www.overleaf.com/latex/templates/emerald-publishing-construction-innovation-journal/yjhnhsjfrzdc

2. **Emerald - Business Process Management Journal**:
   https://www.overleaf.com/latex/templates/emerald-business-process-management-journal/tkrxyscbwzrb

## Estrutura Editorial Esperada (Emerald house style para JQME)

- **Abstract estruturado** com cabecalhos:
  - **Purpose**
  - **Design / methodology / approach**
  - **Findings**
  - **Research limitations / implications** (opcional)
  - **Practical implications** (opcional)
  - **Originality / value**
- **Keywords:** 5-10 palavras-chave (campo obrigatorio no ScholarOne)
- **Article classification:** o ScholarOne pede categoria - tipicamente "Research paper" para o artigo do Cleber
- **Secoes numeradas** (1., 1.1, 1.1.1, etc.)
- **Citacoes Harvard / autor-data** (ex.: Wireman, 2003) - usar `natbib` com estilo author-year ou `biblatex` com `style=authoryear`
- **Idioma:** ingles britanico aceito; ingles americano tambem
- **Tamanho tipico:** 6.000-9.000 palavras (alvo: ~7.000-8.000 para o artigo do Cleber)
- **Tabelas e figuras:** numeradas, com captions, fontes citadas (ex.: "Source: adapted from Esteves, 2026")

## Estrategia de Reaproveitamento da Dissertacao do Cleber

Caminho mais rapido (ja que Cleber tem o trabalho em LaTeX):

1. **Pegar o `.tex` da dissertacao do Cleber** (incluindo bibliografia, figuras, tabelas com 62,13% -> 93,81%, ROI, etc.)
2. **Criar novo projeto Overleaf** com um dos templates Emerald genericos acima
3. **Importar capitulos relevantes:**
   - Resumo da dissertacao -> Abstract estruturado (Purpose / Design / Findings / Originality)
   - Capitulo 3 (Metodologia) -> Section "Methodology"
   - Capitulo 4 (Framework + Implementacao) -> Section "Framework and case study"
   - Capitulo 5/6 (Validacao + Resultados) -> Section "Findings"
   - Capitulo 7 (Conclusao) -> Sections "Discussion", "Implications", "Conclusion"
4. **Cortar** para ~7.000-8.000 palavras (a dissertacao tem ~120 paginas; o artigo precisa ser bem mais enxuto)
5. **Adicionar a parte do Bow-Tie** - contribuicao nova do paper, nao esta na dissertacao:
   - Top event, ameacas, consequencias, barreiras preventivas (Linhas 1-4) e mitigativas (protocolo + metricas + maturidade)
   - Diagrama Bow-Tie como figura central
   - Comparativo sequencial vs. simultaneo enquadrado pela analise de barreiras

## Fluxo Final de Submissao

1. Compilar o LaTeX (Overleaf ou local) -> gerar **PDF anonimizado**
   - Remover nomes dos autores e afiliacoes do PDF (ScholarOne tem campo separado para autores)
   - Remover qualquer agradecimento que identifique
2. Entrar no ScholarOne: https://mc.manuscriptcentral.com/jqme
3. Upload do PDF como **"Main Document"** (anonymous article file)
4. Upload dos `.tex` + `.bib` + figuras (zipados ou separados) como **"Supplementary File Not For Review"**
5. Preencher metadados:
   - Titulo
   - Autores (Cleber Mange Esteves como autor principal/corresponding; Heitor Oliveira Goncalves como co-autor)
   - Afiliacao (UCP - Universidade Catolica de Petropolis)
   - Abstract estruturado (Purpose / Design / Findings / Originality)
   - Keywords (5-10)
   - Article classification: "Research paper"
6. Cover letter (opcional mas recomendado): destacar o angulo Bow-Tie + caso longitudinal + 62% -> 94%
7. Submeter

## Checklist Pre-Submissao

- [ ] Abstract estruturado nos 4 cabecalhos obrigatorios
- [ ] 5-10 keywords definidas
- [ ] Citacoes em formato Harvard (autor-data) consistente em todo o texto
- [ ] Bibliografia gerada com `\bibliographystyle{} ` compativel com Harvard (ex.: `harvard`, `agsm`, `chicago` author-year)
- [ ] Todas as figuras tem caption + fonte
- [ ] Todas as tabelas tem caption no topo + fonte abaixo
- [ ] Numero de palavras entre 6.000 e 9.000 (alvo ~7.000-8.000)
- [ ] PDF anonimizado (sem nomes/afiliacoes/agradecimentos identificadores)
- [ ] `.tex` + `.bib` + figuras prontos para upload como Supplementary
- [ ] Numeros centrais conferem com a dissertacao do Cleber (62,13% / 93,81% / +31,68 pp / ROI 685%)
- [ ] Divergencia ROI 685% (PT) vs 8.582% (EN) da dissertacao foi resolvida com o Cleber

## Restricoes

- NUNCA submeter PDF sozinho - Emerald exige source LaTeX como Supplementary
- NUNCA usar template `ws-emerald` / `ws-ijicc` para JQME - eles nao cobrem este journal
- NUNCA inventar formato de abstract (segue OBRIGATORIAMENTE Purpose / Design / Findings / Originality)
- SEMPRE anonimizar o PDF antes do upload (revisao double-blind)
