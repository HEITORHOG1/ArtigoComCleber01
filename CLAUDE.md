# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this repository is

This is **not a code repository**. It is the working directory for an academic article in preparation:

- **Article (working title):** *"From 62% to 94% Availability: A Bow-Tie Risk Assessment of Sequential vs. Simultaneous Implementation of World-Class Maintenance Practices — A Longitudinal Case Study"*
- **Authors:** Cleber Mange Esteves (lead, owner of the source dissertation) + Heitor Oliveira Goncalves (co-author, the user of this directory)
- **Target venue:** Journal of Quality in Maintenance Engineering (JQME) — Emerald, Q2
- **Status (2026-04-29):** **NOT STARTED.** Only planning/skill scaffolding exists. Do not begin writing the manuscript without explicit instruction.

There is no build, no test suite, no lint command. Work happens by editing Markdown/LaTeX/BibTeX once those files exist, and by invoking the skills below.

## Source-of-truth files

- [ANÁLISE CRÍTICA DA IMPLEMENTAÇÃO PREMATURADE ENGENHARIA DE CONFIABILIDADE.pdf](ANÁLISE%20CRÍTICA%20DA%20IMPLEMENTAÇÃO%20PREMATURADE%20ENGENHARIA%20DE%20CONFIABILIDADE.pdf) — Cleber's dissertation (UCP, defended 2026-01-10). **The only authorized content source for the article.** Read it with the `Read` tool's `pages:` parameter (>10 pages → mandatory page range, max 20 pages per call).
- [titulos.md](titulos.md) — historical title brainstorm and venue shortlist. Title 5 + JQME were chosen; the rest is reference only.
- [.claude/skills/](/.claude/skills/) — see below.

## The skill system (project workflow)

[.claude/skills/README.md](.claude/skills/README.md) is the index. The substantive project context lives inside the skills — **do not duplicate it here**, read the SKILL.md when you need it:

- [`dissertacao-contexto`](.claude/skills/dissertacao-contexto/SKILL.md) — auto-loaded when the user mentions Cleber, dissertação, Pirâmide, EC, RQ, disponibilidade, etc. Contains the dissertation's RQs, framework (Wireman pyramid + 5×10 maturity + sequential protocol + metrics), case-study results, and the Bow-Tie mapping for the article. **This is the base context — read it first whenever the work touches the article's content.**
- [`submissao-jqme`](.claude/skills/submissao-jqme/SKILL.md) — JQME/Emerald submission rules (PDF + LaTeX as Supplementary File, structured abstract, Harvard citations, ScholarOne flow).

User-invocable via slash commands:

| Command | Purpose |
| --- | --- |
| `/pesquisar-referencias [tema]` | Add references to the article BibTeX (Scopus/WoS/IEEE/Emerald only) |
| `/validar-referencias` | Detect orphan citations, broken labels, uncited entries |
| `/validar-coerencia [secoes-ou-all]` | Check abstract↔conclusion↔RQ↔Bow-Tie consistency |
| `/revisar-qualidade [secao]` | Academic-quality review (scope, citations, RQ flow, Emerald house style, word count) |
| `/detectar-redundancia` | Find duplicated content (the article must fit ~7–8k words) |
| `/verificar-siglas-glossario` | Verify acronyms defined on first mention; consistent terminology |

## Hard rules (do not violate)

These are not style preferences — they are project invariants. Violating them silently corrupts the article.

1. **Zero-Invention.** Never invent data, statistics, studies, citations, or DOIs. If something is not in the dissertation PDF or in references the user has explicitly added, do not include it. If unsure, say so.
2. **ROI divergence is a known landmine.** The dissertation states ROI = 685% (PT resumo / Tabela 1.3) but ROI = 8.582% (EN abstract). **The article uses 685% / 46-day payback** (Tabela 1.3, the primary source with per-line decomposition). Flag any draft text using 8.582% as an error. Confirm with Cleber before submission.
3. **The dissertation does NOT use Bow-Tie.** Bow-Tie is the *new* analytical lens added by the article — it organizes the dissertation's existing framework as preventive barriers (Lines 1–4 implemented sequentially) and mitigative barriers (protocol + metrics + maturity). Do not attribute Bow-Tie analysis to the dissertation.
4. **Scope discipline.** The article re-frames the dissertation's empirical core through Bow-Tie. It does not extend the case study, add new data, or broaden the framework. Question additions that go beyond this.
5. **Communication style with the user.** Direct, pragmatic, academic but not robotic. Treat the user as a senior peer. Always connect work back to the four RQs and the sequential-vs-simultaneous Bow-Tie frame.

## Reading the dissertation PDF

The PDF is large (>10 pages → `pages:` is mandatory, max 20 per call). Useful map of where things live (per `dissertacao-contexto`):

- Cap 1 — Introduction, RQs, objectives, **Tabela 1.3 (ROI per line, the canonical financial table)**
- Cap 2 — Literature review, Wireman pyramid, gap analysis
- Cap 3 — Methodology (longitudinal case study, sequential protocol)
- Cap 4 — Framework development (pyramid + 5×10 maturity + protocol)
- Cap 5 — Statistical validation (ANOVA, Tukey, regression, triangulation)
- Cap 6 — Results & discussion (per-RQ findings, diminishing returns)
- Cap 7 — Conclusion

## When the article scope changes

Update [`dissertacao-contexto/SKILL.md`](.claude/skills/dissertacao-contexto/SKILL.md) first. Update [`submissao-jqme/SKILL.md`](.claude/skills/submissao-jqme/SKILL.md) only if the venue changes. The validation skills (referencias / coerencia / qualidade / redundancia / siglas) are generic and rarely need updates.
