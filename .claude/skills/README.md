# Skills do Projeto - Artigo Bow-Tie (Cleber)

Skills locais ao projeto, organizadas por escopo. Carregamento automatico pelo Claude Code quando a descricao da skill casa com a tarefa.

**Projeto:** artigo cientifico co-autorado entre **Cleber Mange Esteves** (autor principal) e **Heitor Oliveira Goncalves** (co-autor), derivado da dissertacao do Cleber defendida na UCP em 10/01/2026.

**Dois manuscritos derivados** (atualizado 2026-07-13):

- **Artigo A (JQME, Emerald Q2)** - `artigo/` - "From 62% to 94% Availability: A Bow-Tie Risk Assessment of Sequential Implementation..." - draft completo, lente Bow-Tie qualitativa, Harvard.
- **Artigo B (RESS, Elsevier Q1) <- alvo atual** - `artigo_RESS/` - "Quantitative Bow-Tie and Bayesian-Network Modelling of Maintenance-Programme Failure..." - base: Manuscrito_JRESS.pdf (~90-95%), refs numericas; plano em `artigo_RESS/PLANO-PUBLICACAO-RESS.md`.

Mesmos dados, contribuicoes distintas: nao submeter simultaneamente sem declaracao mutua (ver `dissertacao-contexto`).

## As skills

| Skill | Quando usar | Carregamento |
| --- | --- | --- |
| [`dissertacao-contexto`](dissertacao-contexto/SKILL.md) | Sempre que mencionar dissertacao, Cleber, Piramide, EC, RQ ou qualquer tema do projeto | **Auto** (contexto base) |
| [`submissao-ress`](submissao-ress/SKILL.md) | Ao preparar manuscrito ou planejar submissao para RESS (Artigo B - alvo atual) | Auto / via menu |
| [`submissao-jqme`](submissao-jqme/SKILL.md) | Ao preparar manuscrito ou planejar submissao para JQME (Artigo A) | Auto / via menu |
| [`pesquisar-referencias`](pesquisar-referencias/SKILL.md) | Para buscar e adicionar refs ao BibTeX do artigo | `/pesquisar-referencias [tema]` |
| [`validar-referencias`](validar-referencias/SKILL.md) | Para validar integridade do BibTeX e citacoes | `/validar-referencias` |
| [`validar-coerencia`](validar-coerencia/SKILL.md) | Para verificar coerencia interna abstract <-> conclusion <-> RQs <-> Bow-Tie | `/validar-coerencia` |
| [`revisar-qualidade`](revisar-qualidade/SKILL.md) | Para revisar qualidade academica de uma secao | `/revisar-qualidade [secao]` |
| [`detectar-redundancia`](detectar-redundancia/SKILL.md) | Para encontrar duplicacoes que custam palavras (artigo curto, 7-8k palavras) | `/detectar-redundancia` |
| [`verificar-siglas-glossario`](verificar-siglas-glossario/SKILL.md) | Para conferir siglas definidas na primeira mencao + terminologia consistente | `/verificar-siglas-glossario` |

## O que essas skills decidem

### `dissertacao-contexto` (carregada automaticamente)

- Identidade da dissertacao base do Cleber (titulo, RQs, framework, estudo de caso, resultados)
- Identidade do artigo derivado (titulo de trabalho, autoria, venue, hook Bow-Tie)
- Disciplina zero-invencao (nao inventar dados, refs, DOIs)
- Divergencia conhecida da dissertacao: ROI 685% (PT) vs 8.582% (EN) - usar 685% e confirmar com Cleber
- Mapeamento Bow-Tie: top event, ameacas (causas), consequencias, barreiras preventivas (Linhas 1-4) e mitigativas (protocolo + metricas + maturidade)

### `submissao-ress`

- Regras RESS/Elsevier: <13k palavras incl. refs, abstract <=200 palavras, <=6 keywords, highlights 3-5 bullets <=85 chars em arquivo separado, refs numericas por ordem de aparicao
- Itens obrigatorios: 4 revisores sugeridos, competing interests (.docx oficial), CRediT, data availability sem placeholders, declaracao de IA
- Editorial Manager ([editorialmanager.com/jress](https://www.editorialmanager.com/jress/)), single anonymized, Your Paper Your Way
- Estrategia anti-desk-rejection (vender a metodologia, nao o caso) + escada de fallback

### `submissao-jqme`

- PDF + LaTeX como Supplementary File obrigatorios na Emerald
- Templates Overleaf nao-oficiais recomendados (Construction Innovation; BPM Journal)
- Estrutura editorial JQME: abstract estruturado (Purpose / Design / Findings / Originality), Harvard citations, secoes numeradas, ~7-8k palavras
- Estrategia de reaproveitamento do LaTeX da dissertacao do Cleber
- Fluxo ScholarOne ([mc.manuscriptcentral.com/jqme](https://mc.manuscriptcentral.com/jqme))

### `pesquisar-referencias`

- Bases autorizadas: Scopus, Web of Science, IEEE Xplore, ScienceDirect, Emerald, Google Scholar
- Eixos tematicos: praticas fundamentais + sequencial/prematura + Bow-Tie + disponibilidade/MTBF + padroes ISO
- BibTeX em UTF-8, autor-data, com DOI obrigatorio quando disponivel

### `validar-referencias`

- Citacoes orfas vs entradas nao citadas
- Labels e refs cruzadas em LaTeX
- Captions e fontes em figuras/tabelas
- Consistencia com a dissertacao do Cleber (numeros, divergencia ROI)

### `validar-coerencia`

- Abstract estruturado <-> Conclusion
- RQ1-RQ4 explicitamente respondidas
- Coerencia da moldura Bow-Tie (top event, threats, consequences, barriers)
- Promessas da Introduction cumpridas

### `revisar-qualidade`

- Linguagem academica em ingles (formal, sem superlativos)
- Estilo Harvard / Emerald house style
- Conformidade JQME (abstract estruturado, secoes numeradas, anonimizacao)
- Tamanho 6-9k palavras (alvo 7-8k)

### `detectar-redundancia`

- Conceitos definidos uma so vez (Piramide, Bow-Tie, sequencial vs simultaneo)
- Numeros centrais sem aparecer em todas as secoes
- Citacoes que se repetem mais que o necessario

### `verificar-siglas-glossario`

- Siglas definidas na primeira mencao (RE, WCM, MTBF, MTTR, CMMS, RCM, CBM, etc.)
- Terminologia consistente (Bow-Tie nao Bowtie; preventive nao prevention)

## O que essas skills NAO fazem

- Nao escrevem o artigo automaticamente - apenas governam **como** ele sera escrito
- Nao decidem o conteudo cientifico - isso e responsabilidade dos autores
- Nao substituem leitura critica do orientador (Prof. Dr. Jose Cristiano Pereira) antes da submissao

## Atualizacao das skills

Se o escopo do artigo mudar (ex.: troca de venue), atualize **`dissertacao-contexto`** primeiro (e `submissao-jqme` se for para outro journal). As skills de validacao raramente precisam mudar - elas sao genericas para qualquer artigo academico que use as mesmas convencoes.
