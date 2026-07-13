# Templates LaTeX — apoio do skill `workflow-artigo`

Arquivo de apoio com os templates íntegros do workflow. Leia este arquivo ao executar:

- **ETAPA 0** — criar a estrutura de pastas (árvore ao final deste arquivo)
- **ETAPA 7** — montar `referencias.bib` e citar com natbib
- **ETAPA 9.1** — criar o `main.tex`
- **ETAPA 10.2** — redigir a cover letter

---

## ETAPA 7 — Referências Bibliográficas (BibTeX)

### 7.1 `referencias.bib` — formatos

```bibtex
@article{silva2023,
  author  = {Silva, João and Santos, Maria},
  title   = {Título do Artigo em Inglês},
  journal = {Journal of Example Studies},
  year    = {2023},
  volume  = {15},
  number  = {3},
  pages   = {123--145},
  doi     = {10.1000/example.2023.001}
}

@inproceedings{oliveira2022,
  author    = {Oliveira, Pedro},
  title     = {Título do Paper de Conferência},
  booktitle = {Proceedings of International Conference},
  year      = {2022},
  pages     = {45--52},
  publisher = {IEEE}
}

@book{autor2021,
  author    = {Autor, Nome},
  title     = {Título do Livro},
  publisher = {Editora},
  year      = {2021},
  address   = {Cidade}
}
```

### 7.2 Citações no texto LaTeX

| Comando | Resultado | Uso |
|--------|-----------|-----|
| `\cite{silva2023}` | [1] ou (Silva, 2023) | Citação direta |
| `\citep{silva2023}` | (Silva, 2023) | Entre parênteses |
| `\citet{silva2023}` | Silva (2023) | No texto |
| `\citep[p.~45]{silva2023}` | (Silva, 2023, p. 45) | Com página |

### 7.3 Configuração no preâmbulo
```latex
\usepackage[utf8]{inputenc}
\usepackage[brazil]{babel}
\usepackage{natbib}
\bibliographystyle{apalike}
% no fim:
\bibliography{referencias}
```

---

## ETAPA 9.1 — `main.tex` (esqueleto completo)

```latex
\documentclass[12pt,a4paper]{article}
% ou: \documentclass[conference]{IEEEtran}
% ou: \documentclass{elsarticle}

\usepackage[utf8]{inputenc}
\usepackage[T1]{fontenc}
\usepackage[brazil]{babel}
\usepackage{amsmath,amssymb}
\usepackage{graphicx}
\usepackage{booktabs}
\usepackage{hyperref}
\usepackage{natbib}
\usepackage{float}
\usepackage{caption}
\usepackage{subcaption}

\graphicspath{{figuras/}}

\begin{document}
\title{Título do Artigo}
\author{Nome do Autor}
\date{\today}
\maketitle

\begin{abstract}
Texto do resumo...
\end{abstract}

\textbf{Palavras-chave:} t1; t2; t3.

\input{secoes/introducao}
\input{secoes/revisao}
\input{secoes/metodologia}
\input{secoes/resultados}
\input{secoes/conclusao}

\bibliography{referencias}
\bibliographystyle{apalike}
\end{document}
```

> As seções são arquivos `.tex` separados na pasta `secoes/` (ver árvore abaixo), incluídos via `\input{secoes/...}`.

---

## ETAPA 10.2 — Cover letter (template)

```latex
\documentclass[11pt]{letter}
\usepackage[utf8]{inputenc}
\signature{Nome do Autor Correspondente}
\address{Instituição \\ Endereço \\ Email}
\begin{document}
\begin{letter}{Editor-in-Chief \\ Journal Name}
\opening{Dear Editor,}
We are pleased to submit our manuscript entitled "\textbf{Título}"
for consideration for publication in [Journal Name].

[Importância e contribuição]

[Por que este journal]

This manuscript has not been published and is not under consideration
for publication elsewhere.

\closing{Sincerely,}
\end{letter}
\end{document}
```

---

## Estrutura de arquivos gerados

```
./artigo/
├── [TITULO_SLUG].md          # arquivo mestre criado na ETAPA 0 — briefing, respostas às 10 perguntas e rascunhos das seções
├── main.tex                  # documento principal LaTeX (ETAPA 9) — inclui as seções via \input{secoes/...}
├── referencias.bib           # base BibTeX (ETAPA 7)
├── secoes/                   # seções do artigo em .tex, incluídas pelo main.tex
│   ├── introducao.tex
│   ├── revisao.tex
│   ├── metodologia.tex
│   ├── resultados.tex        # resultados + discussão (ETAPA 5)
│   └── conclusao.tex
├── figuras/
│   ├── fig1_metodologia.pdf
│   ├── fig2_resultados.pdf
│   ├── fig3_infografico.pdf
│   ├── fig4_grafico.png
│   └── scripts/              # scripts geradores das figuras (ETAPA 8.4)
├── tabelas/
│   ├── tab1_comparativo.tex
│   └── tab2_resultados.tex
├── estilos/
│   └── journal_style.cls
├── output/
│   ├── [TITULO_SLUG].pdf
│   └── [TITULO_SLUG]_draft.pdf
└── backups/
    └── [TITULO_SLUG]_v1.tex
```
