---
name: submissao-ress
description: Regras de submissao e formatacao da Reliability Engineering & System Safety (RESS, Elsevier) - venue alvo do manuscrito quantitativo Bow-Tie/rede Bayesiana do Cleber (pasta artigo_RESS). Use ao preparar o manuscrito ou planejar a submissao para a RESS.
allowed-tools: Read Edit Write Bash Grep Glob WebSearch WebFetch
---

# Skill: Submissao - Reliability Engineering & System Safety (RESS, Elsevier)

Fontes: Guide for Authors (copia arquivada 01/2024; a pagina viva bloqueia bots) + homepage do journal (snapshot 02/2026). **Conferir a pagina viva no navegador antes de submeter.** O plano operacional completo esta em `artigo_RESS/PLANO-PUBLICACAO-RESS.md` - esta skill guarda as regras do venue.

## Identidade do Venue

- **Journal:** Reliability Engineering & System Safety (RESS)
- **Editora:** Elsevier (com ESRA e SERAD) - ISSN 0951-8320
- **Metricas (02/2026):** IF 11.0, CiteScore 19.1, Q1
- **Submissao (Editorial Manager):** https://www.editorialmanager.com/jress/
- **Guide for Authors:** https://www.sciencedirect.com/journal/reliability-engineering-and-system-safety/publish/guide-for-authors
- **Acesso:** hibrido - subscription sem custo OU Gold OA com APC USD 4.590
- **Revisao:** single anonymized (NAO anonimizar o manuscrito) + triagem editorial; mediana 5 dias ate primeira decisao (desk rejection agressiva), 178 dias ate aceite
- **Manuscrito alvo:** *Quantitative Bow-Tie and Bayesian-Network Modelling of Maintenance-Programme Failure* (base: Manuscrito_JRESS.pdf; pasta de trabalho: `artigo_RESS/`)

## Regras de formato (hard rules do venue)

| Item | Regra |
| --- | --- |
| Extensao | **< 13.000 palavras INCLUINDO referencias**, coluna unica |
| Abstract | **100-200 palavras, nao exceder 200**, autocontido, sem citacoes |
| Keywords | **Maximo 6** |
| Highlights | **OBRIGATORIOS**: arquivo separado com "Highlights" no nome, 3-5 bullets, **max 85 caracteres com espacos** cada |
| Referencias | **Numericas [n] por ordem de aparicao** (Vancouver); DOI incentivado; >6 autores = 6 + et al. |
| Secoes | Numeradas 1, 1.1, 1.1.1; apendices A, B com Eq. (A.1) |
| Figuras | Vetor EPS/PDF (TikZ ok); TIFF/JPG >=300 dpi (foto) / 1000 dpi (line art); indicar largura 1/1.5/2 colunas; cor gratis |
| Tabelas | Texto editavel, SEM linhas verticais, SEM sombreamento |
| Idioma | Ingles britanico OU americano, sem misturar |
| Graphical abstract | Opcional; minimo 531 x 1328 px |

## Itens obrigatorios na submissao

1. Manuscrito unico PDF (**Your Paper Your Way**: na 1a submissao qualquer layout legivel serve; source correto so na revisao/aceite)
2. Highlights em arquivo separado (ver acima)
3. **4 revisores sugeridos** (nome + e-mail; de outra universidade; de preferencia de outro pais) - peculiaridade da RESS
4. **Declaration of competing interest** pelo formulario oficial Elsevier (.docx, nao converter) - obrigatoria mesmo sem conflito
5. **CRediT** authorship statement (14 papeis)
6. **Data availability statement** (publicado com o artigo - sem placeholders!)
7. Declaracao de IA generativa na escrita (frase-padrao Elsevier, antes das References), se aplicavel
8. Funding statement (frase-padrao "did not receive any specific grant..." se nao houver)
9. Title page completa com corresponding author (sem anonimizacao - single blind)
10. Cover letter (etapa existe no Editorial Manager; essencial contra desk rejection)
11. ORCID do correspondente

## LaTeX

- Recomendacao oficial do journal: `elsarticle.cls` + BibTeX, modo preprint coluna unica (`\documentclass[preprint,12pt]{elsarticle}`)
- Alternativa aceita no sistema Elsevier: bundle CAS coluna unica (`cas-sc.cls`) - e o que esta montado em `artigo_RESS/main.tex`
- Bibliografia numerica: `\usepackage[numbers]{natbib}` + `\bibliographystyle{elsarticle-num-names}` (no MiKTeX local; equivalente do `model1-num-names` citado na doc CAS, que nao vem no bundle)
- Se o `.tex` original do Cleber vier em elsarticle, MANTER elsarticle na 1a submissao (YPYW) - portar para CAS so se/quando exigido

## Estrategia editorial (fit)

- A RESS filtra **aplicacao sem novidade de tecnica**. Vender SEMPRE a contribuicao metodologica (PFD por barreira com Wilson/Bayes, LOPA-beta anti-circularidade, conversao em rede Bayesiana com inferencia diagnostica - linhagem Khakzad et al., RESS 2012), com o caso como validacao.
- Nao esconder que o dominio e economico-operacional: o par "posicionamento honesto (par. 1.2) + transportabilidade para contextos safety-instrumented" e a defesa.
- Fallbacks na ordem: PSEP -> Safety Science -> J. Loss Prevention -> QREI. O manuscrito irmao (lente qualitativa, `artigo/`) segue trilha JQME.

## Restricoes (invariantes do projeto aplicadas a este venue)

- NUNCA submeter com placeholders no Data availability (depositar `artigo_RESS/data/` no Zenodo e usar o DOI real)
- NUNCA submeter RESS e JQME simultaneamente sem declaracao mutua e cross-citacao (mesmos dados; politica anti-publicacao-redundante)
- ROI: decidir com o Cleber 682%/47d (JRESS) vs 685%/46d (Tabela 1.3, canonico) ANTES de submeter; 8.582% continua proibido
- Reconciliar os numeros do JRESS (93,40% / +31,27 pp / F=48,21; base 16/23 equipamentos) com a dissertacao e documentar a base de calculo
