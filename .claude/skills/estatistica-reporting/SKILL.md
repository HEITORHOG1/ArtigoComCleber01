---
name: estatistica-reporting
description: Audita e orienta o reporting estatístico do artigo — escolha do teste, premissas (normalidade, homocedasticidade, independência), tamanho de efeito (Cohen's d, Hedges' g, η², r, OR, RR), intervalos de confiança, correção para múltiplas comparações (Bonferroni, BH/FDR), análise de poder, regressão (assumptions checking), reporte de software, interpretação além do p-valor. Use quando o artigo tem análise quantitativa empírica. Antes de iniciar, exige obrigatoriamente título, abstract e pasta de PDFs de referência.
---

# Estatística e Reporting Estatístico

Skill para garantir rigor estatístico publicável em Q1. Reviewers estatísticos matam papers em: ausência de effect size, p-hacking suspeito, premissas não checadas, correção ausente para múltiplas comparações, interpretação errada de p > 0.05.

---

## ⛔ PRÉ-REQUISITOS OBRIGATÓRIOS — NÃO COMECE SEM ELES

Antes de auditar/orientar análise estatística, você DEVE ter:

### 1. TÍTULO DO ARTIGO
- Título completo, idioma

### 2. ABSTRACT DO ARTIGO
- Texto integral + palavras-chave

### 3. PASTA DE PDFs DE REFERÊNCIA
- Caminho absoluto da pasta

### Mensagem-padrão quando faltar algo

> Para auditar/orientar análise estatística preciso obrigatoriamente de:
> 1. **Título** do artigo: [pendente / fornecido]
> 2. **Abstract** + palavras-chave: [pendente / fornecido]
> 3. **Pasta de PDFs** de referência (caminho absoluto): [pendente / fornecido]
>
> Sem esses três itens não inicio. Por favor envie o que está faltando.

Marque cada item como `[fornecido]` apenas quando o usuário entregar de fato. Não aceite promessas ("já mando depois") — aguarde a entrega.

Adicional necessário: **dados ou descrição do desenho** (n, variáveis, escalas), **hipóteses** (se houver), **software** usado.

### Após receber os 3 itens
1. Confirme em uma mensagem o que recebeu (título exato, primeiras linhas do abstract, caminho da pasta).
2. Liste os PDFs encontrados na pasta usando `Glob` ou `Bash`.
3. Só então comece a auditoria/orientação estatística.

---

## 🚫 NUNCA REVELAR USO DE IA

**Regra inviolável:** seção de Métodos estatísticos, código, output, tabelas e qualquer descrição **JAMAIS** mencionam que foram preparados/auditados por IA, LLM, GPT, Claude, ChatGPT ou modelo de linguagem. Sem disclosures, sem agradecimentos a ferramentas de IA. Atenção especial em **comentários de código** e **scripts compartilhados** (limpar antes de commit). Se o usuário enviar texto bruto com essas menções, remova-as silenciosamente. Exceção única: quando a IA for o **objeto da pesquisa** — ainda assim, descrever técnico-objetivo, sem autorrevelação do processo de produção.

---

## 🎯 PRINCÍPIOS-CHAVE

1. **p < 0.05 não é descoberta** — é uma **decisão**. Reportar effect size + IC sempre.
2. **"Significativo" é palavra perigosa** — diga "estatisticamente significativo" sempre, e considere se a magnitude é praticamente relevante.
3. **Premissas precedem testes** — testar antes de aplicar.
4. **Múltiplas comparações exigem correção** — Bonferroni, Holm, FDR/BH.
5. **Pré-especificar análises primárias** — análises post hoc são exploratórias, marcar como tal.
6. **n pequeno ≠ p alto** — pode haver efeito real subdetectado. Reporte poder.
7. **Distribuição de p valores em múltiplos testes deve ser checada** — se todos p ≈ 0.04, suspeitar p-hacking.

---

## 📚 REFERÊNCIA TÉCNICA — `references/tabelas-estatisticas.md`

O detalhamento tabular completo vive em `references/tabelas-estatisticas.md`. Consulte a seção correspondente conforme o teste identificado, no passo indicado do fluxo de trabalho:

- **📊 Escolha do teste — árvore de decisão** (leia no passo 3): 2 grupos (t, Welch, Mann-Whitney, Wilcoxon), >2 grupos (ANOVA, Kruskal-Wallis, Friedman, ART), pós-hoc (Tukey, Dunnett, Games-Howell, Dunn), associação (Pearson, Spearman, χ², kappa, ICC) e modelagem (OLS, logística, Poisson, Cox, mixed models, GAM).
- **🧪 Premissas — diagnósticos por teste** (leia no passo 4): normalidade (Shapiro-Wilk, K-S com Lilliefors, Q-Q plot), homocedasticidade (Levene, Bartlett), independência (Durbin-Watson), linearidade, multicolinearidade (VIF) e outliers/influentes (Cook's distance, leverage).
- **📏 Effect sizes — catálogo com cortes de Cohen** (leia no passo 5): d, g, Glass's Δ, Cliff's delta, η², η²_p, ω², r, OR, RR, HR, NNT, Cramer's V, φ — sempre acompanhados de IC 95%.
- **🎚️ Correção para múltiplas comparações — métodos** (leia no passo 5): Bonferroni, Holm, Hochberg, BH/FDR, Tukey, Dunnett — o que cada um controla (FWER vs FDR) e quando usar.
- **🔌 Poder estatístico e tamanho de amostra** (leia nos passos 1–3): cálculo a priori (G*Power, `pwr`, Stata `power`), o que reportar, e por que post-hoc power é controverso (preferir IC 95% do effect size).
- **📝 Padrão de reporte APA/Q1** (leia nos passos 5–6): modelos prontos de frase para teste t, ANOVA, regressão linear/logística, correlação, χ² e sobrevida.
- **🛠️ Software — reportar versão** (leia nos passos 5 e 7): tabela de softwares recomendados (R, Python, Stata, JASP/jamovi, SPSS, Prism), reporte de versão/pacotes (`sessionInfo()`) e disclosure de código/sementes.

---

## 🚩 INTERPRETAÇÃO — ARMADILHAS COMUNS

- **"p > 0.05 significa que não há efeito" — ERRADO.** Pode haver efeito real com poder insuficiente. Reportar IC 95%: se inclui valores praticamente relevantes, é **inconclusivo**, não "ausente".
- **"p < 0.05 significa efeito grande" — ERRADO.** p mede evidência **contra H0**, não magnitude; com n grande, qualquer diferença trivial dá p < 0.001.
- **Comparar p-valores — ERRADO.** "p = 0.04 em A e p = 0.06 em B → A tem efeito, B não" é comparação inválida; só comparar effect sizes com IC.
- **"Resultados marginalmente significativos" (p ≈ 0.06) — ANTIPADRÃO.** Pré-especificou α = 0.05 → mantenha. Resultado é não-significativo; discuta poder.
- **Reportar só p-valor exato sem teste — INSUFICIENTE.** Reportar: estatística do teste (t, F, χ², U, etc.), df, n, p, effect size, IC.

---

## ⚠️ ARMADILHAS / SINAIS DE p-HACKING

Reviewers atentos suspeitam quando:

- Vários testes com p entre 0.04 e 0.05
- Outcomes "secundários" virando primários sem justificativa
- Subgrupos analisados ad hoc sem correção
- Outliers removidos sem critério a priori
- Trocas de teste estatístico após resultado inicial não-significativo
- Diferentes "doses" de cutoff até dar significância

→ Pré-registro + análises pré-especificadas + reporte transparente das decisões matam isso.

---

## 📋 CHECKLIST DE AUDITORIA ESTATÍSTICA

Antes de submeter:

### Planejamento
- [ ] Análises primárias **pré-especificadas** (idealmente registradas)
- [ ] Cálculo de tamanho de amostra documentado e justificado
- [ ] Hipóteses a priori distinguidas de análises exploratórias

### Premissas
- [ ] Normalidade testada (Shapiro-Wilk + Q-Q plot) **ou** justificado uso de não-paramétrico/robusto
- [ ] Homocedasticidade testada (Levene)
- [ ] Independência verificada (DW para regressão)
- [ ] Linearidade (regressão)
- [ ] Multicolinearidade (VIF para regressão múltipla)
- [ ] Outliers/influentes identificados e tratados (com justificativa)

### Análise principal
- [ ] Teste apropriado ao desenho e variáveis
- [ ] Effect size reportado **sempre** (não apenas p-valor)
- [ ] IC 95% reportado **sempre**
- [ ] Estatística do teste, df, n reportados
- [ ] p-valor exato (não "p < 0.05") salvo p < 0.001

### Múltiplas comparações
- [ ] Total de testes contado
- [ ] Método de correção declarado e aplicado
- [ ] p ajustado (q-valor para FDR) reportado

### Interpretação
- [ ] p > 0.05 não interpretado como "ausência de efeito" sem qualificação
- [ ] Magnitude prática avaliada (não só estatística)
- [ ] Resultados negativos não escondidos

### Reprodutibilidade
- [ ] Software + versão + pacotes reportados
- [ ] Sementes (seeds) reportadas
- [ ] Código disponível em repositório
- [ ] Dados disponíveis (ou justificada restrição)

### Visualização
- [ ] Gráficos com IC ou erro padrão visível
- [ ] Não usar barras quando dotplot/boxplot é mais informativo
- [ ] Cor acessível (daltonismo)

---

## 🔁 FLUXO DE TRABALHO

1. Validar pré-requisitos (3 + tipo de dado + software)
2. Mapear tipo de variáveis e desenho — se houver planejamento amostral, consulte "Poder estatístico" em `references/tabelas-estatisticas.md`
3. Recomendar testes apropriados — leia a árvore de decisão em `references/tabelas-estatisticas.md`
4. Verificar premissas — leia os diagnósticos por teste em `references/tabelas-estatisticas.md`
5. Executar testes + effect sizes + IC + correção para múltiplas — cortes de Cohen, métodos de correção e padrão de reporte em `references/tabelas-estatisticas.md`
6. Auditar interpretação no rascunho (armadilhas acima) e o formato das frases de resultado (padrão APA/Q1 no references)
7. Verificar conformidade com guideline aplicável (CONSORT/STROBE/etc.) e reporte de software/disclosure (tabela no references)
8. Recomendar visualização adequada (cair no skill `figuras-tabelas` ou `discussao-limitacoes` para limitações estatísticas)

---

## 🔗 SKILLS RELACIONADOS

- `reporting-guidelines` — itens estatísticos das guidelines (CONSORT, STROBE, TRIPOD)
- `revisao-sistematica-prisma` — meta-análise e effect sizes em SLR
- `figuras-tabelas` — visualização estatística (forest plot, ROC, Bland-Altman)
- `discussao-limitacoes` — limitações estatísticas (poder, generalização)
- `revisor-critico` — auditoria geral
- `cientista` — persona tripla (rigor geral)
