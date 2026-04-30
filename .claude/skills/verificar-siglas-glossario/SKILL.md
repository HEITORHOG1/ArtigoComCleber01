---
name: verificar-siglas-glossario
description: Verifica se todas as siglas estao explicadas na primeira mencao do artigo Bow-Tie e se a terminologia e consistente. Use com /verificar-siglas-glossario
allowed-tools: Read Grep Glob Bash
effort: high
---

# Skill: Verificacao de Siglas e Terminologia (Artigo Bow-Tie - Cleber)

## Regra para Artigo Cientifico

- Sigla deve ser explicada **na primeira mencao do manuscrito** (artigo nao tem capitulos como dissertacao - so uma definicao por sigla)
- Formato: "Reliability Engineering (RE)" na primeira vez, depois so "RE"
- Siglas usadas em tabelas/figuras tambem precisam estar explicadas no texto proximo
- Para o abstract: como JQME nao define abreviacoes no abstract, evite siglas no abstract a menos que sejam universalmente conhecidas (e.g., ISO)

## Siglas Esperadas no Artigo

| Sigla | Significado Completo | Onde Definir |
|-------|---------------------|-------------|
| RE / EC | Reliability Engineering / Engenharia de Confiabilidade | Introduction (1a mencao) |
| WCM | World Class Maintenance (Pyramid) | Introduction ou Literature Review (1a mencao) |
| Bow-Tie | (geralmente nao se abrevia, mas se usar BTA) | Methodology (1a mencao) |
| BTA | Bow-Tie Analysis | Methodology (1a mencao) |
| MTBF | Mean Time Between Failures | Methodology ou Findings (1a mencao) |
| MTTR | Mean Time To Repair | Methodology ou Findings (1a mencao) |
| MTTF | Mean Time To Failure | (se mencionada) |
| OEE | Overall Equipment Effectiveness | (se mencionada) |
| CMMS | Computerized Maintenance Management System | Methodology (1a mencao) |
| RCM | Reliability-Centered Maintenance | Literature Review (1a mencao) |
| CBM | Condition-Based Maintenance | Literature Review (1a mencao) |
| FMEA | Failure Mode and Effects Analysis | (se mencionada na revisao) |
| FTA | Fault Tree Analysis | (se mencionada na revisao) |
| LOPA | Layer of Protection Analysis | (se mencionada como correlato) |
| ROI | Return on Investment | (se usado, geralmente comum o suficiente para nao definir) |
| ANOVA | Analysis of Variance | Methodology / Validation (1a mencao) |
| L1, L2, L3, L4 | Linhas 1-4 da Piramide (Procedures, Planning, Materials, Proactive) | Literature Review |
| %UD | Percentual de Uptime / Availability | (em ingles, usar "Availability (%)" sem sigla) |
| ISO 55000 | (padrao formal, nao abrevia mais) | citar conforme aparecer |

## Verificacao Automatizada

Para o manuscrito, buscar siglas usadas sem definicao previa:

```bash
cd "g:/ArtigoComCleber01"

# Verificar primeira mencao de cada sigla central
for sigla in "RE" "WCM" "MTBF" "MTTR" "OEE" "CMMS" "RCM" "CBM" "Bow-Tie" "BTA" "ANOVA"; do
  echo "=== $sigla ==="
  grep -n "$sigla" manuscript.tex 2>/dev/null | head -3
  echo ""
done
```

Verificar tambem que cada sigla aparece no formato "Termo Completo (SIGLA)" na primeira ocorrencia:

```bash
# Padrao "Reliability Engineering (RE)" - primeira mencao com forma completa
grep -n "Reliability Engineering (RE)" manuscript.tex
grep -n "World Class Maintenance" manuscript.tex
grep -n "Mean Time Between Failures (MTBF)" manuscript.tex
```

## Verificacao de Terminologia Consistente

Procurar por inconsistencias terminologicas:

- [ ] "Bow-Tie" (com hifen, nao "Bowtie" nem "Bow Tie") - escolher uma forma e manter?
- [ ] "World Class Maintenance" (com ou sem hifen entre "World" e "Class") - manter consistente?
- [ ] "availability" (lowercase no texto, mas "Availability" em titulo de coluna/figura) - consistente?
- [ ] "preventive barriers" vs "prevention barriers" - escolher uma?
- [ ] "mitigative barriers" vs "mitigation barriers" - escolher uma?
- [ ] "sequential implementation" vs "phased implementation" - manter consistente?
- [ ] "premature implementation" vs "early implementation" - manter consistente (premature e o termo do Cleber)?

```bash
# Exemplos de buscas de inconsistencia
grep -ni "bowtie\|bow tie\|bow-tie" manuscript.tex | head
grep -n "preventive\|prevention" manuscript.tex | head
grep -n "mitigative\|mitigation" manuscript.tex | head
```

## Glossario / Lista de Siglas

JQME nao exige lista de siglas separada (diferente de dissertacao). Verifique apenas que cada sigla e definida na primeira mencao.

Se o artigo for longo (>9k palavras) e houver muitas siglas, considere uma "Notation" box no inicio - mas e excecao, nao a regra.

## Formato do Relatorio

```markdown
## Relatorio de Siglas e Terminologia - Artigo Bow-Tie

### Siglas Sem Definicao na Primeira Mencao
| Sigla | Linha da 1a mencao | Status |
|-------|-------------------|--------|
| RE | manuscript.tex:45 | Usada sem definir |

### Inconsistencias Terminologicas
1. "Bow-Tie" usado N vezes, "Bowtie" usado M vezes - padronizar para "Bow-Tie"
2. "preventive barriers" usado X vezes, "prevention barriers" usado Y vezes - padronizar

### Siglas Definidas Mas Pouco Usadas (avaliar remocao)
1. Sigla X definida mas usada so 1 vez - escrever por extenso

### Acoes Recomendadas
1. Adicionar definicao de [sigla] na linha X
2. Padronizar "Bow-Tie" em todo o texto (replace de "Bowtie")
```
