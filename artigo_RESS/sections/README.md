# sections/ — regras de porte do Manuscrito_JRESS para LaTeX CAS

**Fonte de conteúdo:** `fonte/Manuscrito_JRESS.pdf` (autoritativa) e `fonte/texto-extraido-manuscrito.txt` (extração de texto com marcadores `===== PAGE n =====`; as **linhas** abaixo referem-se a este arquivo).

**Antes de portar na mão: pedir ao Cleber o `.tex` original** (o PDF foi compilado de LaTeX/elsarticle com figuras TikZ — o source existe). Portar de PDF é o plano B.

## Âncoras de porte (linhas do texto extraído)

| Arquivo | Seção | Linhas | Elementos |
| --- | --- | --- | --- |
| `00-nomenclature.tex` | Nomenclature | 79–169 | **JÁ TRANSCRITA** — conferir contra o original |
| `01-introduction.tex` | 1. Introduction (1.1–1.4) | 170–266 | ~1.100 palavras; 4 contribuições formais |
| `02-related-work.tex` | 2. Related work (2.1–2.6) | 267–436 | Tabela de gap (7 predecessores × 6 dimensões) |
| `03-bowtie-specification.tex` | 3. Bow-Tie model specification (3.1–3.4) | 437–614 | Figs. 1–3 (Bow-Tie, FTA de T1, event tree) |
| `04-quantitative-barrier-analysis.tex` | 4. Quantitative barrier analysis (4.1–4.3) | 615–816 | Eqs. 1–3; Fig. 4 (pipeline em 7 passos) |
| `05-case-study-design.tex` | 5. Case-study design (5.1–5.4) | 817–922 | Tabela de intervenção (4 fases) |
| `06-results.tex` | 6. Results (6.1–6.4) | 923–1468 | Tabelas 4–9; Figs. 5–7 (forest plot, DAG, posteriors) |
| `07-discussion.tex` | 7. Discussion (7.1–7.5) | 1469–1637 | Protocolo gerencial de 5 passos |
| `08-conclusion.tex` | 8. Conclusion, limitations and future research (8.1–8.3) | 1638–1717 | 6 limitações |
| `appendix-a-pfd-derivation.tex` | Appendix A | 1718–1832 | Denominadores por barreira; RRF por β |

## Mapa de citações: número no PDF → chave BibTeX (`references.bib`)

| [n] | Chave | | [n] | Chave |
| --- | --- | --- | --- | --- |
| [1] | `abimbola2015safety` | | [12] | `landsberger1958hawthorne` |
| [2] | `abraman2019national` | | [13] | `landucci2021safety` |
| [3] | `abraman2024national` | | [14] | `macchi2013maintenance` |
| [4] | `ccps2018bowties` | | [15] | `oliveira2019development` |
| [5] | `chemweno2015development` | | [16] | `palmer2012maintenance` |
| [6] | `gulati2020maintenance` | | [17] | `rathnayaka2011shipp` |
| [7] | `iec61511part1` | | [18] | `salonen2021practices` |
| [8] | `iec61511part3` | | [19] | `sklet2006safety` |
| [9] | `iso17776` | | [20] | `tortora2025assessment` |
| [10] | `khakzad2012dynamic` | | [21] | `wireman2003benchmarking` |
| [11] | `khakzad2013dynamic` | | [22] | `yin2018case` |

No PDF a lista está em ordem **alfabética**; a RESS exige numeração por **ordem de aparição** — o `elsarticle-num-names.bst` renumera automaticamente, então cite com `\cite{chave}` e ignore os números antigos.

## Correções obrigatórias durante o porte (não replicar os defeitos do PDF)

1. `p<10⁻¹⁵` (abstract) vs `p<10⁻¹⁶` (§6.2) para o mesmo χ²(3)=80,51 — unificar (conferir na saída do R).
2. §7.1 "B3 falls to 0.00" e Fig. 1 "M1 PFD = 0.00" contradizem o tratamento Bayesiano anti-zero do próprio artigo — reescrever como limite superior/valor Bayes.
3. Numeração de tabelas começa em "Table 2" (não há Table 1) — renumerar.
4. Tabela de PFDs usa "<10⁻³" para B3; o texto usa 2,1×10⁻⁵ — harmonizar a apresentação.
5. Singular/plural de autoria ("the authors") conforme decisão de coautoria.
6. ROI 682%/47d: manter OU alinhar à Tabela 1.3 da dissertação (685%/46d) — **decisão do Cleber** (regra 2 do CLAUDE.md).
