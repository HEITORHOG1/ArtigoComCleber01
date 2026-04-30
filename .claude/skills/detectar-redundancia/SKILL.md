---
name: detectar-redundancia
description: Detecta conteudo redundante ou duplicado entre secoes do artigo Bow-Tie. Encontra paragrafos repetidos, explicacoes conceituais recorrentes, tabelas/figuras com sobreposicao. Use com /detectar-redundancia
allowed-tools: Read Grep Glob Bash
effort: high
---

# Skill: Deteccao de Redundancia entre Secoes (Artigo Bow-Tie - Cleber)

Em artigo de 7-8 mil palavras o orcamento e curto. Cada conceito e definido **uma vez** e referenciado depois. Esta skill encontra duplicacoes que custam palavras sem agregar.

## Tipos de Redundancia a Detectar

### 1. Explicacoes Conceituais Repetidas

Conceitos que sao explicados em mais de uma secao. Em artigo curto, **define-se UMA vez** e referencia-se depois.

Conceitos centrais a checar:

- **World Class Maintenance Pyramid** (Wireman, 2003) - definir uma vez (Literature Review)
- **Bow-Tie analysis** - definir uma vez (Methodology)
- **Top event / threats / consequences / barriers** - terminologia introduzida uma vez na Methodology
- **Linhas L1-L4** (Procedimentos, Planejamento, Materiais, Proativa) - definidas uma vez
- **Sequential vs. simultaneous implementation** - contraste explicado uma vez
- **MTBF, MTTR, %UD, OEE** - siglas definidas uma vez
- **Diminishing returns** (lei dos retornos decrescentes) - explicado uma vez
- **Maturidade 5x10** - explicado uma vez

**Regra:** Conceito e definido na **primeira ocorrencia logica** (geralmente Literature Review ou Methodology). Outras secoes podem referenciar ("as defined in Section X.Y") mas NAO re-explicar.

### 2. Tabelas / Figuras Duplicadas

Em artigo curto, evite:
- Tabela resumo que repete tabela completa
- Mesmo dado apresentado em tabela e tambem em figura
- Comparativos repetidos com formatacao diferente
- Diagrama Bow-Tie aparecendo duas vezes (versao simplificada + completa)

### 3. Numeros Repetidos sem Necessidade

Numeros centrais (62,13%, 93,81%, +31,68 pp, ROI 685%) podem aparecer:
- 1x no abstract (Findings)
- 1x na Introduction (justificativa do hook)
- 1x nos Findings (com detalhes)
- 1x na Conclusion (sintese)

**Aparecer em 5+ secoes e redundancia.** Idealmente: abstract + Findings (com numero completo); Introduction + Conclusion podem usar a forma reduzida ("from 62% to 94%").

### 4. Citacoes Repetidas Excessivamente

Mesma citacao usada em mais de 4-5 lugares geralmente indica que o argumento esta sendo refeito desnecessariamente. Especialmente:
- Wireman (2003) - usar onde a Piramide e o ponto central
- Esteves (2026) - usar onde dados especificos da dissertacao sao reportados
- Refs de Bow-Tie (e.g., Visser, 1995; CCPS) - usar onde a metodologia e introduzida

### 5. Secoes Estruturalmente Iguais

Secoes que cobrem o mesmo tema com palavras diferentes:
- "Justification" vs. "Motivation" dizendo a mesma coisa
- "Implications for managers" vs. "Practical implications" duplicando
- Discussion repetindo Findings em vez de interpretar

## Metodo de Deteccao

```bash
cd "g:/ArtigoComCleber01"

# Onde Bow-Tie e definido/explicado
grep -rn "Bow-Tie analysis is\|bowtie consists\|Bow-Tie was developed\|Bow-Tie methodology" . --include='*.tex' --include='*.md'

# Onde a Piramide da Manutencao e explicada
grep -rn "World Class Maintenance Pyramid\|maintenance pyramid consist\|Wireman.*propos\|10 lines\|ten lines" . --include='*.tex' --include='*.md'

# Onde o caso e descrito (organizacao, periodo, baseline)
grep -rn "Brazilian manufacturing\|850 employees\|January.*December 2025\|62.13\|baseline" . --include='*.tex' --include='*.md'

# Onde sequencial vs. simultaneo e contrastado
grep -rn "sequential implementation\|simultaneous implementation\|big bang\|phased rollout" . --include='*.tex' --include='*.md'

# Onde numeros centrais aparecem
grep -rn "62.13\|93.81\|31.68\|685%\|17.74\|8.22\|5.72" . --include='*.tex' --include='*.md'
```

## Formato do Relatorio

```markdown
## Relatorio de Redundancia - Artigo Bow-Tie

### Redundancias Criticas (eliminar)
1. **[Conceito]** definido em Sec X E Sec Y
   - Manter em: Sec X (logico para fluxo do artigo)
   - Remover de: Sec Y (substituir por referencia cruzada "as introduced in Section X")
   - Economia estimada: ~Z palavras

### Numeros Centrais Repetidos
- "62,13% -> 93,81%" aparece N vezes (alvo: 3-4)
- ROI 685% aparece M vezes (alvo: 2-3)

### Tabelas / Figuras com Sobreposicao
1. Tabela A vs. Figura B - ~70% de overlap nos dados
   - Acao: manter um, remover o outro

### Citacoes Excessivamente Repetidas
1. Wireman (2003): N citacoes (alvo: ~5)
2. Esteves (2026): M citacoes (manter onde dados especificos sao reportados)

### Secoes com Conteudo Estruturalmente Igual
1. Sec X "Justification" e Sec Y "Motivation" cobrem o mesmo
   - Acao: consolidar em uma

### Economia Total Estimada: ~K palavras

### Sugestoes de Referencia Cruzada
- Sec Z: substituir explicacao de Bow-Tie por "as defined in Section 3.X"
```
