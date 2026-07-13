# Tabelas Estatísticas — referência técnica do skill `estatistica-reporting`

Arquivo de apoio do SKILL.md. Consulte a seção correspondente conforme o teste identificado, no passo indicado no fluxo de trabalho da skill. As regras invioláveis (pré-requisitos, nunca revelar IA, topic-agnostic) vivem no SKILL.md principal.

---

## 📊 ESCOLHA DO TESTE — ÁRVORE DE DECISÃO

### Comparação de 2 grupos
| Cenário | Teste paramétrico | Teste não-paramétrico |
|---------|-------------------|------------------------|
| 2 grupos independentes | t de Student (independente) | Mann-Whitney U |
| 2 grupos pareados | t pareado | Wilcoxon signed-rank |
| Variâncias muito diferentes | Welch's t | Mann-Whitney U |

### Comparação de >2 grupos
| Cenário | Paramétrico | Não-paramétrico |
|---------|-------------|------------------|
| Independentes | ANOVA one-way | Kruskal-Wallis |
| Pareados / repetidas | ANOVA repeated-measures | Friedman |
| Múltiplos fatores | ANOVA factorial | ART (Aligned Rank Transform) |

### Pós-hoc (após ANOVA significativa)
- **Tukey HSD** (todos vs todos)
- **Dunnett** (todos vs controle)
- **Bonferroni** (poucas comparações pré-especificadas)
- **Games-Howell** (variâncias desiguais)
- **Dunn** (após Kruskal-Wallis)

### Associação entre variáveis
| Tipo | Teste |
|------|-------|
| Contínua × contínua, linear | Correlação de Pearson |
| Contínua × contínua, monotônica | Spearman / Kendall tau |
| Categórica × categórica | Chi-quadrado, Fisher exact (n pequeno) |
| Contínua × categórica binária | Point-biserial / t test |
| Concordância entre avaliadores | Cohen's kappa, Krippendorff's alpha, ICC |

### Modelagem
| Outcome | Modelo |
|---------|--------|
| Contínuo | Regressão linear (OLS); GLS se heterocedástico |
| Binário | Regressão logística |
| Contagem | Poisson; binomial negativa se overdispersion |
| Tempo até evento | Cox proportional hazards; Kaplan-Meier descritivo |
| Hierárquico/clustered | Linear mixed models, GEE |
| Não-linear | GAM, regressão polinomial |

---

## 🧪 PREMISSAS — DIAGNÓSTICOS POR TESTE

### Normalidade
- **Shapiro-Wilk** — teste padrão recomendado (mais potente)
- **Kolmogorov-Smirnov** — só com **correção de Lilliefors**; o K-S puro é inadequado quando média/DP são estimados da amostra
- **Anderson-Darling**
- **Visual:** Q-Q plot + histograma — frequentemente mais útil que teste formal
- ⚠️ Com n grande (>200), Shapiro detecta desvios irrelevantes

### Homocedasticidade (igualdade de variâncias)
- **Levene's test** (robusto a não-normalidade)
- **Bartlett** (assume normalidade)
- **Brown-Forsythe** (Levene com mediana)

### Independência dos resíduos
- **Durbin-Watson** (autocorrelação em séries temporais / regressão)
- Inspeção de resíduos × ordem de coleta

### Linearidade (regressão)
- Resíduos × fitted plot (sem padrão)
- Component+Residual plots

### Multicolinearidade (regressão múltipla)
- **VIF** (Variance Inflation Factor) — alarme em VIF > 5; crítico em VIF > 10
- Tolerância = 1/VIF

### Outliers e pontos influentes (regressão)
- **Cook's distance** > 1 (alarme); > 4/n (atenção)
- **Leverage** (valores > 2k/n com k = preditores)
- **Studentized residuals** > |3|

---

## 📏 EFFECT SIZES — CATÁLOGO COM CORTES DE COHEN

p-valor sozinho **não é suficiente**. Effect size diz **quanto**.

### Diferenças de média
| Nome | Quando | Interpretação |
|------|--------|---------------|
| **Cohen's d** | 2 grupos independentes | 0.2 small, 0.5 medium, 0.8 large |
| **Hedges' g** | Cohen's d com correção para n pequeno | mesma escala que d |
| **Glass's Δ** | Quando se quer usar SD do controle apenas | mesma escala |
| **Cliff's delta** | Não-paramétrico | -1 a +1; \|0.147\| small, \|0.33\| medium, \|0.474\| large |

### ANOVA
| Nome | Interpretação |
|------|---------------|
| **η² (eta-squared)** | 0.01 small, 0.06 medium, 0.14 large |
| **η²_p (partial eta-squared)** | mesma referência |
| **ω² (omega-squared)** | menos enviesado que η² em n pequeno |

### Correlação
| Nome | Interpretação (Cohen) |
|------|------------------------|
| **r de Pearson** | 0.10 small, 0.30 medium, 0.50 large |
| **ρ de Spearman** | mesma referência aproximada |
| **r²** | proporção de variância explicada |

### Categóricas / Logística
| Nome | Interpretação |
|------|---------------|
| **OR (Odds Ratio)** | reportar com IC 95% |
| **RR (Risk Ratio / Relative Risk)** | preferível a OR para outcomes comuns |
| **HR (Hazard Ratio)** | sobrevida |
| **NNT (Number Needed to Treat)** | clínica |
| **Cramer's V** | Chi-quadrado em tabelas r×c |
| **Phi (φ)** | Chi-quadrado em 2x2 |

### Sempre acompanhar effect size de **IC 95%**.

---

## 🎚️ CORREÇÃO PARA MÚLTIPLAS COMPARAÇÕES — MÉTODOS

Sem correção, fazer 20 testes a α=0.05 → ~64% de chance de pelo menos um falso positivo.

| Método | Controla | Quando usar |
|--------|----------|-------------|
| **Bonferroni** | FWER (Family-Wise Error Rate) | Poucas comparações (≤10), pré-especificadas |
| **Holm-Bonferroni** | FWER | Sequential, mais potente que Bonferroni |
| **Hochberg** | FWER | Step-up, se testes independentes |
| **BH / FDR (Benjamini-Hochberg)** | FDR (False Discovery Rate) | Muitas comparações (genômica, neuroimaging) |
| **Tukey HSD** | FWER | Pós-hoc ANOVA, todos pares |
| **Dunnett** | FWER | Pós-hoc ANOVA, vs controle |

Reportar: **número total de testes**, método de correção, **p ajustado** (q-valor para FDR).

---

## 🔌 PODER ESTATÍSTICO E TAMANHO DE AMOSTRA

Antes da coleta — calcular **n necessário** para detectar effect size esperado com poder 80% (convencional) e α 5%:

- **G*Power** (gratuito) — desktop, todos os testes principais
- **R: `pwr` package** — `pwr.t.test()`, `pwr.anova.test()`, `pwr.r.test()`, etc.
- **Stata `power`** suite

Reportar:
- Effect size esperado (de literatura ou piloto)
- α e poder usados
- n calculado
- Justificativa para qualquer desvio

Para estudo já feito com p > 0.05 — reportar **post-hoc power** é controverso (muitos estatísticos desaconselham); preferir **IC 95%** do effect size para mostrar "ausência de efeito" vs "evidência inconclusiva".

---

## 📝 PADRÃO DE REPORTE — APA/Q1

### Teste t
> *t*(48) = 2.43, *p* = 0.019, *d* = 0.70, 95% CI [0.12, 1.27]

### ANOVA
> *F*(2, 87) = 6.84, *p* = 0.002, η²_p = 0.14

### Regressão linear
> Para cada unidade adicional de X, Y aumentou em β = 0.42 unidades (95% CI [0.21, 0.63], *p* < 0.001), com R² = 0.36 (R²_adj = 0.34) explicando 36% da variância.

### Regressão logística
> OR = 2.15 (95% CI [1.34, 3.45], *p* = 0.001)

### Correlação
> *r*(98) = 0.42, *p* < 0.001, 95% CI [0.24, 0.57]

### Chi-quadrado
> χ²(2, *N* = 200) = 11.6, *p* = 0.003, Cramer's *V* = 0.24

### Sobrevida
> HR = 0.65 (95% CI [0.48, 0.89], *p* = 0.007)

---

## 🛠️ SOFTWARE — REPORTAR VERSÃO

Sempre reportar software, versão e pacotes-chave:

> Statistical analyses were performed in R v4.3.2 (R Core Team, 2023) using packages `lme4` v1.1-35 and `emmeans` v1.10.

Para reprodutibilidade total: **`sessionInfo()`** (base R) ou **`session_info()`** do pacote `sessioninfo` — anexar como suplementar.

### Recomendados
| Software | Notas |
|----------|-------|
| **R** | Padrão acadêmico; reprodutibilidade via `renv`/Docker |
| **Python** | `scipy`, `statsmodels`, `pingouin`, `scikit-learn` |
| **Stata** | Padrão em economia/saúde |
| **JASP / jamovi** | Alternativas point-and-click open-source |
| **SPSS** | Comum em saúde/social, menos transparente |
| **GraphPad Prism** | Bom para gráficos, limitado para análise complexa |

### Disclosure
- Código deve estar disponível (GitHub, OSF, Zenodo) para reprodutibilidade
- Sementes (`set.seed()`) reportadas
