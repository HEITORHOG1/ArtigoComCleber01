---
name: revisar-qualidade
description: Revisa qualidade academica de secoes do artigo Bow-Tie. Verifica escopo, citacoes, fluxo RQ, linguagem academica, conformidade com Emerald/JQME house style, e contagem de palavras. Use com /revisar-qualidade [secao]
argument-hint: "[secao]"
allowed-tools: Read Grep Glob Bash
effort: high
---

# Skill: Revisao de Qualidade Academica (Artigo Bow-Tie - Cleber)

Revise a secao indicada aplicando todos os checklists abaixo. Apresente resultado como relatorio estruturado com problemas encontrados e sugestoes de correcao.

## Checklist 1: Alinhamento com Escopo

- [ ] Conteudo alinhado com o titulo de trabalho (From 62% to 94% Availability...)?
- [ ] Baseado em fontes verificaveis (PDF da dissertacao do Cleber + bibliografia formal)?
- [ ] NAO inventa dados, estudos ou estatisticas?
- [ ] Mantem escopo: dissertacao do Cleber + lente Bow-Tie + comparativo sequencial vs. simultaneo?
- [ ] Conecta com as RQs definidas (RQ1-RQ4)?
- [ ] Bow-Tie usado consistentemente como moldura analitica (nao decorativa)?

## Checklist 2: Qualidade da Linguagem (Academic English)

- [ ] Tom formal, objetivo, impessoal?
- [ ] Sem superlativos ou linguagem promocional ("revolutionary", "groundbreaking")?
- [ ] Sem primeira pessoa singular ("I propose" -> "this paper proposes" / "we propose" se multi-autoria)?
- [ ] Sem "In this section..." ou "This chapter presents..." (Emerald aceita mas e fraco)?
- [ ] Sem em-dash (---) - usar virgulas, parenteses ou dois-pontos?
- [ ] Sem repeticao de ideias em paragrafos consecutivos?
- [ ] Transicoes claras entre paragrafos e secoes?
- [ ] Tempo verbal consistente:
  - **Abstract:** passado (work done) com Findings em passado simples
  - **Introduction:** presente para problema, passado para o que foi feito
  - **Methodology:** passado para o que foi aplicado
  - **Findings:** passado para resultados
  - **Discussion / Conclusion:** presente para implicacoes, futuro para trabalhos futuros

## Checklist 3: Citacoes e Referencias (estilo Harvard / Emerald)

- [ ] Toda afirmacao relevante tem citacao no estilo Harvard (Wireman, 2003)?
- [ ] Citacoes em formato autor-data consistente (sem mistura com numero)?
- [ ] Multiplas citacoes em ordem cronologica ou alfabetica conforme convencao escolhida?
- [ ] Toda secao tem pelo menos uma citacao?
- [ ] Sem citacoes inventadas (verificar contra `references.bib` quando existir)?
- [ ] Citacoes a dissertacao do Cleber explicitas (Esteves, 2026) onde apropriado?

## Checklist 4: Terminologia Consistente

- [ ] "World Class Maintenance Pyramid" (capitalizado, consistente)?
- [ ] "Reliability Engineering (RE)" definido na primeira mencao + sigla depois?
- [ ] "Bow-Tie analysis" (com hifen, sem italico) consistente?
- [ ] "Top event", "threats", "consequences", "preventive barriers", "mitigative barriers" - vocabulario Bow-Tie padronizado?
- [ ] "Sequential implementation" vs. "simultaneous implementation" - termos contrastantes claros?
- [ ] "Availability" (nao "uptime" mistura) consistente em todo o texto?
- [ ] MTBF / MTTR / OEE definidos na primeira mencao?

## Checklist 5: Conformidade com Emerald JQME

- [ ] Abstract estruturado em Purpose / Design / Findings / Originality (4 cabecalhos)?
- [ ] 5-10 keywords definidas?
- [ ] Secoes numeradas (1., 1.1, 1.1.1)?
- [ ] Article classification: "Research paper" (campo do ScholarOne)?
- [ ] Tabelas com caption no topo + fonte abaixo (Source: ...)?
- [ ] Figuras com caption embaixo + fonte (Source: ...)?
- [ ] Tabelas/figuras referenciadas no texto ANTES de aparecerem?
- [ ] Diagrama Bow-Tie como figura central, com legenda completa?
- [ ] Manuscrito anonimizado (sem nomes/afiliacoes/agradecimentos identificadores) se for upload final?

## Checklist 6: Tamanho do Manuscrito

- Alvo JQME: **6.000-9.000 palavras** (alvo pratico para este artigo: ~7.000-8.000)
- Verifique contagem de palavras (excluindo abstract, refs, figuras/tabelas):

```bash
cd "g:/ArtigoComCleber01"
# Contar palavras do manuscrito (LaTeX) - aproximacao:
detex manuscript.tex 2>/dev/null | wc -w
# Ou para markdown:
wc -w manuscript.md
```

- [ ] Dentro da faixa 6k-9k palavras?
- [ ] Discussion + Conclusion juntas nao ultrapassam ~25% do total?

## Checklist 7: Verificacao Anti-Invencao

- [ ] Todos os numeros do artigo (62,13%, 93,81%, +31,68 pp, ROI 685%, etc.) batem com a dissertacao do Cleber?
- [ ] Todas as referencias citadas existem (DOI valido, journal correto)?
- [ ] Nao foram inventados estudos novos ou autores fantasmas?
- [ ] Cada Bow-Tie barrier descrita corresponde a praticas reais documentadas na dissertacao do Cleber (e nao em literatura externa nao-citada)?

## Formato do Relatorio

```markdown
## Revisao: [Secao - Nome]

### Problemas Criticos (corrigir antes da submissao)
1. ...

### Melhorias Recomendadas
1. ...

### Pontos Positivos
1. ...

### Contagem de Palavras: X / 7000-8000 alvo

### Resumo: X problemas criticos, Y melhorias sugeridas, Z palavras
```
