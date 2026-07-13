# Plano de Publicação — Reliability Engineering & System Safety (RESS, Elsevier)

**Manuscrito:** *Quantitative Bow-Tie and Bayesian-Network Modelling of Maintenance-Programme Failure: A Barrier-Reliability Approach with Empirical Validation*
**Autores:** Cleber Mange Esteves (correspondente, UCP, ORCID 0009-0002-2849-1465) + Heitor Oliveira Goncalves (ORCID 0000-0002-5866-2213; coautoria confirmada pelo Heitor em 2026-07-13 — **falta anuência do Cleber + divisão CRediT**)
**Data do plano:** 2026-07-13
**Fontes deste plano:** Guide for Authors da RESS (cópia arquivada de 01/2024 + homepage 02/2026 — a página viva bloqueia acesso automatizado; **conferir no navegador antes de submeter**), Manuscrito_JRESS.pdf, draft JQME em `../artigo/`, documentação do bundle els-cas.

---

## 0. Veredito do conselho de IA (2026-07-13) — o plano foi reordenado

O plano foi submetido a um conselho de 5 revisores independentes + revisão por pares + síntese ([transcrição completa](council-transcript-2026-07-13.md)). **Veredito: o plano cobria 100% da conformidade e 0% da pergunta que o editor de triagem fará.** Consequências incorporadas abaixo:

1. **A vulnerabilidade central é científica, não logística:** "Empirical Validation" no título é circular — os PFDs são calibrados nos mesmos 12 meses que depois "validam" o modelo. A correção é barata e usa dados que já existem: **holdout temporal** (calibrar PFDs em Q1–Q2, predizer a trajetória de Q3–Q4) e/ou usar **os 7 equipamentos excluídos como out-of-sample** (calibrar nos 16, predizer os 7). Se o modelo prediz → o título é honesto e o paper ganha a seção que o diferencia do que a RESS desk-rejeita; se não prediz → retitular para "Calibration/Demonstration" e considerar PSEP como alvo primário. **Essa é a nova fase V, antes de tudo.**
2. **Os 7 equipamentos excluídos (30% de atrito) serão lidos como viés de seleção** — a defesa e a validação out-of-sample são a mesma análise.
3. **Dois papers, uma única base de dados:** manter RESS + JQME é legítimo, mas ambos devem usar o mesmo dataset e o mesmo número de disponibilidade (decisão 16-vs-23 tomada UMA vez), com sobreposição declarada nas duas cover letters, cross-citação e **a dissertação da UCP declarada como trabalho prévio** (é publicação pública — risco de text recycling independente do irmão).
4. **Zenodo só DEPOIS da decisão de base e com consentimento documentado da planta** para publicar dados operacionais — um DOI travaria publicamente a amostra contestada. ⚠️ Verificado: os CSVs atuais em `data/` batem com os números do draft JQME (base cheia: +8,22/+5,72 pp), **não** com os do manuscrito RESS (base 16/23: +8,20/+5,33 pp) — depositá-los como estão contradiria o próprio artigo.
5. **Antes de submeter:** leitura adversarial completa do manuscrito (os defeitos já mapeados são sintoma, não a lista toda) e comparação lado a lado com 3–5 artigos recentes da RESS.
6. **Cover letter:** a primeira frase deve responder "o que era impossível antes?" — *quantificação de barreiras para falha de programa de manutenção, um risco econômico-operacional, com inferência diagnóstica reversa — domínio que a linhagem Bow-Tie/BN nunca cobriu*. O caso de manufatura é argumento de venda (exporta o aparato do safety-critical para um domínio novo), não pedido de desculpas.

## 1. Decisão estratégica: qual manuscrito vai para a RESS

Existem **dois manuscritos distintos** derivados da dissertação do Cleber:

| | `../artigo/` (draft JQME) | `Manuscrito_JRESS.pdf` (esta pasta) |
|---|---|---|
| Contribuição | Estudo de caso com Bow-Tie como **lente qualitativa** (sequencial vs. simultâneo) | **Metodologia quantitativa**: Bow-Tie + PFD por barreira + LOPA-β + rede Bayesiana; caso como validação |
| Extensão | ~7,9k palavras | ~10–11k corpo (~13,6k com apparatus) |
| Citações | Harvard autor-data (Emerald) | Numéricas [1]–[22] (Elsevier) |
| Estado | Completo, compilável | ~90–95%, quase submissível |

**Decisão: a base para a RESS é o Manuscrito_JRESS.** É o único dos dois com perfil compatível com a régua da revista (ver §2). O draft JQME permanece intacto em `../artigo/` como trilha paralela/fallback.

**⚠️ Ética de publicação (resolver com o Cleber antes de qualquer submissão):** os dois manuscritos usam **o mesmo caso e os mesmos dados**. As contribuições são genuinamente distintas (gestão/maturidade vs. metodologia de risco quantitativa), mas: (a) **não submeter os dois simultaneamente** sem declarar um ao outro; (b) se ambos seguirem, **cross-citar** e explicitar a distinção na cover letter de cada um; (c) definir a **ordem** de submissão. A política anti-publicação-redundante da Elsevier e da Emerald trata sobreposição não declarada como misconduct.

## 2. Fit com a RESS — avaliação honesta

- **Perfil da revista (02/2026):** IF 11.0, CiteScore 19.1, Q1. Mediana de **5 dias até a primeira decisão** — triagem editorial agressiva, desk rejection em massa. 67 dias até decisão pós-revisão; 178 dias até aceite.
- **A favor:** a contribuição é metodológica (PFD por barreira com incerteza Wilson/Bayes, LOPA-β anti-circularidade, conversão em BN com inferência diagnóstica) — exatamente a linhagem Khakzad et al. que a RESS publicou; "test and maintenance policies" está no escopo; "industrial case studies" é tipo aceito; o §1.2 do manuscrito já faz o posicionamento honesto (risco econômico-operacional, não safety-critical).
- **Riscos reais:** (1) caso único de manufatura — o sistema menos "complexo" da lista do escopo (nuclear, químico, offshore...); (2) a revista filtra aplicação sem novidade de técnica — a cover letter precisa vender a metodologia, não o caso; (3) competitividade extrema.
- **Escada de fallback** se houver desk rejection: **Process Safety and Environmental Protection** (Khakzad 2013 e Rathnayaka 2011 saíram lá) → **Safety Science** (Abimbola 2015) → **Journal of Loss Prevention in the Process Industries** (Sklet, Landucci) → **QREI**. O JQME continua sendo o destino natural do manuscrito irmão.

## 3. Requisitos da RESS (checklist de submissão)

Sistema: **Editorial Manager** — https://www.editorialmanager.com/jress/ • Revisão: **single anonymized** (não precisa anonimizar o PDF) • **Your Paper Your Way**: na 1ª submissão basta um PDF único, legível, com figuras/tabelas no lugar; source "correto" só na revisão.

- [ ] **Manuscrito** em coluna única, **< 13.000 palavras INCLUINDO referências** ⚠️ o JRESS está no limite (~13,6k extraídas com apparatus) — **contar e, se preciso, cortar** (candidatos: mover derivações ao Appendix/suplementar)
- [ ] **Abstract ≤ 200 palavras** ⚠️ o atual tem ~350 — **BLOQUEANTE, reescrever**
- [ ] **Keywords ≤ 6** ✅ (são exatamente 6)
- [ ] **Highlights**: arquivo separado com "Highlights" no nome, 3–5 bullets ≤ 85 caracteres ✅ pronto em `Highlights.tex` (contagens conferidas)
- [ ] **Graphical abstract** (opcional; mín. 531×1328 px) — o JRESS já tem um; exportar em resolução conforme
- [ ] **4 revisores sugeridos** (nome + e-mail; outra universidade; de preferência outro país) — `revisores-sugeridos.md`
- [ ] **Declaration of competing interest** via formulário oficial Elsevier (.docx, não converter) — obrigatória mesmo sem conflito
- [ ] **CRediT** authorship statement (no manuscrito: `\printcredits`; no sistema: por autor)
- [ ] **Data availability statement** ⚠️ **BLOQUEANTE**: o JRESS tem placeholders (`10.xxxx/xxxxxx`) — depositar `data/` no **Zenodo** (ou Mendeley Data) e preencher o DOI real
- [ ] **Declaração de IA generativa** antes das References (o JRESS já traz — manter texto-padrão Elsevier)
- [ ] **Funding statement** (frase padrão "did not receive any specific grant..." se não houver — confirmar com Cleber)
- [ ] **Title page** com afiliações completas e corresponding author (single-blind: sem anonimização)
- [ ] **Cover letter** — rascunho em `cover-letter.md`
- [ ] **ORCID** do correspondente vinculado no Editorial Manager (Cleber: 0009-0002-2849-1465)
- [ ] Referências **numéricas por ordem de aparição** (estilo Vancouver); inglês britânico OU americano sem misturar; tabelas sem linhas verticais/sombreamento; figuras vetoriais (TikZ ok)
- [ ] Acesso: subscription **sem custo** ou Gold OA (APC **USD 4.590**) — decidir; recomendação: subscription

## 4. Bloqueantes e correções antes de submeter

**Decisões com o Cleber (primeiro):**
1. **Obter o `.tex` original do Manuscrito_JRESS** — o PDF foi compilado de LaTeX (elsarticle + TikZ). Sem ele, o porte manual custa dias (plano B: `fonte/texto-extraido-manuscrito.txt` + esqueletos em `sections/`).
2. **ROI: 682%/47d (JRESS, recalculado dos brutos) vs. 685%/46d (Tabela 1.3 da dissertação, canônico do projeto)** — regra 2 do CLAUDE.md exige decisão explícita. Nota: o valor errado 8.582% não aparece em nenhum dos dois manuscritos.
3. **Autoria**: Heitor confirmado como coautor (ORCID 0000-0002-5866-2213, já no `main.tex`); falta a anuência do Cleber, a divisão dos papéis CRediT entre os dois (o PDF atribuía tudo ao Cleber) e conferir o singular/plural ("the authors") no texto.
4. **Ordem de submissão** RESS vs. JQME (ver §1, ética).
5. **Reconciliar números entre manuscritos**: o JRESS usa 93,40%/+31,27 pp/F=48,21 (base: 16 de 23 equipamentos retidos, N=64); o draft JQME usa 93,81%/+31,68 pp/F=47,83. Provável causa: subconjuntos diferentes. **Verificar contra a dissertação e documentar qual base cada artigo usa** — um revisor que encontre os dois textos notará.

**Correções internas do manuscrito (marcadas também em `sections/README.md`):**
6. Abstract 350 → ≤200 palavras.
7. Unificar `p<10⁻¹⁵` (abstract) vs `p<10⁻¹⁶` (§6.2).
8. "B3 falls to 0.00" (§7.1) e "M1 PFD = 0.00" (Fig. 1) contradizem o tratamento Bayesiano anti-zero do próprio artigo — reescrever como limite/valor Bayes.
9. Renumerar tabelas (o PDF começa em "Table 2"; não há Table 1).
10. Harmonizar B3: "<10⁻³" na tabela vs 2,1×10⁻⁵ no texto.
11. Data availability real (Zenodo DOI) no lugar dos placeholders — **somente após** decisão de base 16-vs-23 + consentimento documentado da planta (§0.4).
12. Contagem final de palavras < 13.000 incluindo referências.

**Adicionados pelo conselho (§0):**
13. **Holdout temporal / out-of-sample dos 7 excluídos** — decide o título ("Validation" vs "Calibration") e o venue primário. Requer dados que NÃO estão nos CSVs locais: painel por equipamento (16+7 × 12 meses) + contagens de conformidade por barreira ao longo do tempo + scripts R — pedir ao Cleber.
14. Declarar a dissertação da UCP como trabalho prévio (nas duas cover letters).
15. Leitura adversarial completa + comparação lado a lado com 3–5 artigos recentes da RESS.
16. Análise de sensibilidade da exclusão dos 7 equipamentos no próprio texto.

## 5. Fluxo de trabalho (fases — reordenado pelo conselho: ciência antes de logística)

| Fase | O quê | Depende de |
|---|---|---|
| **P0** | **Mensagem ÚNICA ao Cleber, com prazo**: as 5 decisões (ROI, autoria/CRediT, ordem RESS/JQME, base 16-vs-23, consentimento da planta) + `.tex` original + dados por equipamento/barreira + scripts R | Cleber |
| **V** | **Validação científica (nova, veio do conselho):** holdout temporal Q1–Q2→Q3–Q4 e predição out-of-sample dos 7 excluídos; resultado decide título e venue primário (RESS vs PSEP) | P0 (dados) |
| **P1** | Porte para esta pasta (substituir esqueletos de `sections/`); citações `\cite{}` pelo mapa de `sections/README.md`; incorporar a seção de validação da fase V | P0, V |
| **P2** | Correções 6–10 e 14–16; abstract ≤200; contagem de palavras | P1 |
| **P3** | Depósito Zenodo como **pacote de reprodutibilidade** (CSVs da base decidida + notebooks do Monte Carlo/Wilson/BN) → DOI → Data availability | V + consentimento (P0) |
| **P4** | Elementos de submissão: Highlights (pronto), graphical abstract exportado, formulário de competing interests, cover letter final (frase "o que era impossível antes" em 1º), 4 revisores propostos para veto do Cleber (linhagem Khakzad/Landucci/Abimbola, países distintos) | P2 |
| **P5** | Validações do projeto: `/validar-referencias`, `/validar-coerencia`, `/revisar-qualidade`, `/verificar-siglas-glossario`, skill `anti-vicios-ia`, `/detectar-redundancia` + leitura adversarial (item 15) | P2 |
| **P6** | Conferir Guide for Authors **na página viva**; submeter no Editorial Manager | P4+P5 |

## 6. Estado atual do manuscrito (2026-07-13)

**Porte concluído + revisão Q1 aplicada.** O manuscrito inteiro foi portado do PDF para LaTeX cas-sc e **compila limpo (28 páginas, 31 referências, zero refs/citações indefinidas, zero warnings de float, abstract completo)**. As 9 seções + apêndice estão em `sections/` com prosa fiel, **7 figuras reais** (TikZ/pgfplots), tabelas booktabs, equações e citações numéricas.

**O que ainda NÃO está fechado** (tudo em `mensagem-ao-cleber.md`): (a) as 7 figuras são reconstruções da extração — conferir contra o TikZ original quando chegar; (b) tabelas reconstruídas do PDF precisam de conferência contra o `.tex` original; (c) **os itens travados pela revisão Q1** (ver §6.1): painel mensal por-equipamento (holdout + desenho causal), contagens reais de demanda de B3, pipeline único versionado + CSVs na base de 16; (d) as decisões 1–9 (ROI, autoria, ordem RESS×JQME, base 16/23, consentimento, ética, de-validação, conflito, IA).

```
artigo_RESS/
├── PLANO-PUBLICACAO-RESS.md      ← este arquivo
├── council-transcript-2026-07-13.md ← veredito completo do conselho
├── mensagem-ao-cleber.md         ← 5 decisões + pedido de dados (rascunho p/ enviar)
├── main.tex                      ← COMPILA (25 pp); frontmatter real + \input das seções
├── references.bib                ← 22 refs do JRESS em BibTeX
├── sections/                     ← 9 seções + apêndice PORTADAS + README (mapa/âncoras)
│   ├── 00-abstract-200.tex       ← abstract ≤200 palavras (187)
│   ├── 00-nomenclature.tex       ← nomenclatura transcrita
│   └── 01..08 + appendix-a       ← corpo portado
├── Highlights.tex                ← arquivo separado exigido pela RESS
├── cover-letter.md               ← rascunho (abre com "o que era impossível antes")
├── revisores-sugeridos.md        ← regras + slots (4 nomes p/ propor)
├── cas-sc.cls, cas-common.sty    ← classe Elsevier CAS coluna única
├── thumbnails/                   ← dependência obrigatória do cas-common (\ead)
├── figs/                         ← sementes TikZ do draft JQME (adaptar p/ as 7 figuras)
├── data/                         ← CSVs + LICENSE (⚠️ batem com base JQME, não com 16/23)
├── main.pdf                      ← saída compilada
└── fonte/                        ← Manuscrito_JRESS.pdf + texto extraído (fonte)
```

## 6.1. Revisão crítica Q1 (2026-07-13) — o que mudou e o que ainda trava

Uma leitura como **revisor criterioso da RESS** deu ao manuscrito montado **prontidão ~2,5/10: rejeição, não major revision** — não por texto, mas por (i) reivindicar "validação" que não existe, (ii) incoerência Bow-Tie×LOPA×BN, (iii) robustez da BN que era artefato, (iv) erro de sinal na árvore de eventos, (v) denominadores incomparáveis (SKU-dia), (vi) cronologia impossível, (vii) desenho não-causal, (viii) texto/CSV divergentes, (ix) originalidade superestimada, (x) bloqueios éticos/editoriais.

**Já corrigido no texto (8 de 10):** de-validação (título/abstract/conclusão + placeholder PT removido); erro de sinal da ETA; arquitetura reenquadrada ($\prod\mathrm{pfd}$ = colapso total, não frequência do topo); honestidade da BN (invariância = artefato do OR-gate; $\gamma$ assumido); SIL rebaixado a "referência"; causal→associativo + limitações de confundimento; +3 predecessores (Jones/Pereira/Aust&Pons) e matriz de gap despolarizada; ética + conflito implementador-avaliador + sobreposição JQME divulgados; `data/README.md` reescrito honesto.

**Travado nos dados/decisões do Cleber (2 de 10):** validação preditiva real (#1) e desenho causal defensável (#7) exigem o **painel mensal por-equipamento**; recomputar denominadores (#5, B3) exige contagens reais de demanda; um **pipeline único** que regenere todo número na base de 16 (#8) — os CSVs atuais são base 23 (JQME) e não batem. Ver `mensagem-ao-cleber.md` (decisões 6–9 + dados novos).

**Consequência de posicionamento:** enquanto esses dados não chegarem, o artigo é um **estudo de caso longitudinal honesto** (teto de contribuição mais baixo, mas defensável). Com eles, "validation" volta ao título. Alvo alternativo se o holdout não vier: **PSEP**.

**Template:** a RESS recomenda oficialmente `elsarticle.cls`, mas aceita qualquer layout legível na 1ª submissão (YPYW); o bundle CAS é o formato de produção da Elsevier e é aceito no sistema. Bibliografia: `elsarticle-num-names` (numérico com nomes, disponível no MiKTeX local; equivalente funcional do `model1-num-names` citado na doc do CAS). Se o `.tex` original do Cleber vier em `elsarticle`, **é válido manter elsarticle** — o custo de porte para cas-sc só se justifica no aceite.
