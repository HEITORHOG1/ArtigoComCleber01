# =====================================================================
# analysis.R — pipeline unico que REGENERA os numeros do artigo RESS
# a partir do painel por-equipamento preenchido com dados REAIS.
#
# NAO fabrica dados. Le os CSVs preenchidos pelo Cleber (dados reais do
# CMMS) e produz: trajetoria de disponibilidade, modelo misto (LMM),
# ANOVA/Tukey, intervalos Wilson/Jeffreys por barreira e ROI Monte-Carlo.
#
# Se rodar sobre o painel de 16 itens e os numeros NAO baterem com o
# manuscrito (disp. 0.9340; chi2(3)=80.51; F(3,60)=48.21; ROI 682%),
# entao um numero do ARTIGO precisa ser corrigido (aviso do conselho Q1),
# nao os dados. Este script existe para descobrir isso.
#
# Uso:  Rscript analysis.R
# Requer: R >= 4.1, pacotes: lme4, lmerTest, emmeans, car, lmtest, binom
# =====================================================================

suppressPackageStartupMessages({
  library(lme4); library(lmerTest); library(emmeans)
  library(car);  library(lmtest);   library(binom)
})

# ---- 1. Carregar e limpar (remove linhas de EXEMPLO) --------------------
panel <- read.csv("panel-template.csv", stringsAsFactors = FALSE)
panel <- panel[panel$status != "EXEMPLO_APAGAR" & panel$equipment_id != "EXAMPLE_DELETE", ]
comp  <- read.csv("barrier-compliance-template.csv", stringsAsFactors = FALSE)
comp  <- comp[comp$status != "EXEMPLO_APAGAR", ]

stopifnot(nrow(panel) > 0)  # falha cedo se so houver exemplos

# Base balanceada de 16 itens; fases = 5 checkpoints (baseline + B1..B4)
p16 <- subset(panel, retained_16 == 1)
p16$phase <- factor(p16$phase_active_barrier,
                    levels = c("baseline","B1","B2","B3","B4"))
p16$equipment_id <- factor(p16$equipment_id)

cat(sprintf("Equipamentos retidos: %d (esperado 16)\n",
            length(unique(p16$equipment_id))))

# ---- 2. Trajetoria de disponibilidade por fase --------------------------
traj <- aggregate(availability ~ phase, data = p16, FUN = mean)
cat("\n== Disponibilidade media por fase (esperado ~0.6213/0.7987/0.8807/0.8807/0.9340) ==\n")
print(traj)

# ---- 3. Modelo misto (primario) e ANOVA (secundario) --------------------
# obs: para o LMM de 64 obs do artigo, use os 4 checkpoints pos-baseline
p16m <- subset(p16, phase != "baseline"); p16m$phase <- droplevels(p16m$phase)
lmm  <- lmer(availability ~ phase + (1 | equipment_id), data = p16m, REML = TRUE)
lmm0 <- lmer(availability ~ 1     + (1 | equipment_id), data = p16m, REML = FALSE)
lrt  <- anova(refitML(lmm), lmm0)
cat("\n== LMM: teste de razao de verossimilhanca (esperado chi2(3)=80.51) ==\n")
print(lrt)

aov1 <- aov(availability ~ phase, data = p16m)
cat("\n== ANOVA secundaria (esperado F(3,60)=48.21) ==\n"); print(summary(aov1))
cat("\n== Tukey HSD (esperado B2 p=0.023; B4 p=0.233) ==\n"); print(TukeyHSD(aov1))

# ---- 4. PFD por barreira: Wilson (n>0 falhas) ou Jeffreys (0 falhas) -----
cat("\n== PFD por barreira (pfd = 1 - conforming/demands) ==\n")
for (i in seq_len(nrow(comp))) {
  n <- comp$demands_n[i]; x <- comp$conforming_n[i]; fails <- n - x
  if (fails == 0) {                         # zero-falhas -> Jeffreys Beta(0.5,0.5)
    med <- qbeta(0.5, 0.5, n + 0.5)
    lo  <- qbeta(0.025, 0.5, n + 0.5); hi <- qbeta(0.975, 0.5, n + 0.5)
    cat(sprintf("%s: pfd(Jeffreys)=%.2e  IC95%%=[%.2e, %.2e]  (n=%d, 0 falhas)\n",
                comp$barrier[i], med, lo, hi, n))
  } else {
    ci <- binom.confint(fails, n, methods = "wilson")
    cat(sprintf("%s: pfd=%.3f  IC95%%(Wilson)=[%.3f, %.3f]  (n=%d)\n",
                comp$barrier[i], fails/n, ci$lower, ci$upper, n))
  }
}

# ---- 5. ROI Monte-Carlo (triangular) ------------------------------------
# Preencha com os brutos reais; abaixo os do manuscrito para reproduzir 682%/47d.
set.seed(42)
B <- 10000
inv <- 4.4125; ben <- 34.513                # R$ milhoes (mode)
rtri <- function(n, a, m, b) {               # amostrador triangular
  u <- runif(n); fc <- (m-a)/(b-a)
  ifelse(u < fc, a + sqrt(u*(b-a)*(m-a)), b - sqrt((1-u)*(b-a)*(b-m)))
}
inv_s <- rtri(B, 4.0, inv, 5.7); ben_s <- rtri(B, 27.6, ben, 38.0)
roi_s <- 100 * (ben_s - inv_s) / inv_s
cat(sprintf("\n== ROI Monte-Carlo: mediana=%.0f%%  IQR=[%.0f, %.0f]  (ponto=682%%) ==\n",
            median(roi_s), quantile(roi_s,.25), quantile(roi_s,.75)))

cat("\nOK. Compare cada bloco com os numeros do manuscrito. Divergencia => corrigir o artigo.\n")
