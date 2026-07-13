---
name: figuras-tabelas
description: Protocolo obrigatório para inclusão e criação de figuras e tabelas em artigos científicos e dissertações — quando incluir, como descrever, formato LaTeX padrão (booktabs), nomenclatura, integração com RQs/SQs, checklist de qualidade visual. Use sempre que estiver redigindo, revisando ou planejando elementos visuais. Antes de aplicar, exige obrigatoriamente título, abstract e pasta de PDFs de referência.
---

# Diretrizes para Figuras e Tabelas — Protocolo Visual

Aplica-se a artigos científicos e dissertações.

---

## ⛔ PRÉ-REQUISITOS OBRIGATÓRIOS — NÃO COMECE SEM ELES

Antes de propor ou criar qualquer figura/tabela, você DEVE ter:

### 1. TÍTULO DO ARTIGO
- Título completo, idioma, subtítulo se houver

### 2. ABSTRACT DO ARTIGO
- Texto integral + palavras-chave
- Necessário para identificar quais conceitos demandam visualização

### 3. PASTA DE PDFs DE REFERÊNCIA
- Caminho absoluto da pasta com PDFs (artigos e livros) que servirão de fonte de inspiração para padrões visuais e dados a tabelar

### Mensagem-padrão quando faltar algo

> Para propor/criar figuras e tabelas preciso obrigatoriamente de:
> 1. **Título** do artigo: [pendente / fornecido]
> 2. **Abstract** + palavras-chave: [pendente / fornecido]
> 3. **Pasta de PDFs** de referência (caminho absoluto): [pendente / fornecido]
>
> Sem esses três itens não inicio. Por favor envie o que está faltando.

Não aceite "manda depois". Confirme cada item recebido.

### Após receber os 3 itens
1. Confirme título, abstract e caminho da pasta.
2. Liste os PDFs com `Glob` ou `Bash` (servem como inspiração visual).
3. Só então proponha figuras/tabelas.

---

## 🚫 NUNCA REVELAR USO DE IA EM CAPTIONS/LEGENDAS

Em legendas, fontes, notas de rodapé de tabelas, descrições de figuras, prompts de geração de imagem registrados no artigo: **JAMAIS** mencionar que foi gerado/assistido por IA, LLM, GPT, Claude, ChatGPT ou modelo de linguagem. A "Fonte" padrão é "Elaborado pelo autor" ou citação de PDF real. Sem "gerado por IA generativa", sem "criado com auxílio de modelo". Se o usuário enviar texto bruto (legendas, notas, fontes) com essas menções, remova-as silenciosamente. Exceção única: quando a IA for o **objeto da pesquisa** — ainda assim, descrever técnico-objetivo, sem autorrevelação do processo de produção.

---

## 🧭 REGRA FUNDAMENTAL

- **SEMPRE** incluir figuras e tabelas quando apropriado para ilustrar conceitos
- **NUNCA** deixar seções apenas com texto quando elementos visuais podem enriquecer o conteúdo
- **MAXIMIZAR** o uso de recursos visuais para melhor compreensão

---

## 🖼️ PROTOCOLO PARA FIGURAS

### Quando incluir figuras
- Diagramas de arquitetura de framework
- Fluxogramas de processos metodológicos
- Esquemas conceituais
- Gráficos de resultados e análises
- Ilustrações de estruturas hierárquicas
- Diagramas/taxonomias do domínio (ex.: modos de falha FMEA — exemplo; adapte ao tema do artigo)

### Descrição obrigatória ao identificar necessidade de figura
Ao propor uma figura, SEMPRE forneça os 5 elementos:

1. **Localização exata** — "Figura X.Y deve aparecer na seção X.Y.Z"
2. **Descrição detalhada** — elementos que devem constar
3. **Propósito** — como contribui para o entendimento
4. **Estilo** — tipo de diagrama/gráfico mais adequado
5. **Referência no texto** — como será mencionada

### Formato de solicitação de figura

```
FIGURA NECESSÁRIA:
- Localização: Seção X.Y.Z
- Título: "Figura X.Y - [Título descritivo]"
- Descrição: [Descrição detalhada dos elementos]
- Propósito: [Como contribui para o entendimento]
- Referência no texto: "conforme ilustrado na Figura X.Y"
```

---

## 📊 PROTOCOLO PARA TABELAS

### Quando criar tabelas
- Comparações entre metodologias
- Critérios de avaliação
- Matrizes de decisão multicritério (ex.: comparação pareada AHP — exemplo; adapte ao tema do artigo)
- Resultados de estudos de caso
- Classificação de riscos por categoria (exemplo — adapte ao tema do artigo)
- Métricas de consistência/qualidade do método (ex.: índice CR — exemplo; adapte ao tema do artigo)
- Dados de validação de framework

### Criação automática
- **SEMPRE** criar tabelas em LaTeX quando identificar necessidade
- **USAR** formato acadêmico padrão com caption e label
- **INCLUIR** fonte quando baseada em dados dos PDFs
- **REFERENCIAR** no texto antes de apresentar a tabela

### Estrutura padrão de tabela LaTeX

```latex
\begin{table}[htbp]
\centering
\caption{Título descritivo da tabela}
\label{tab:identificador}
\begin{tabular}{lcc}
\toprule
\textbf{Critério} & \textbf{Condição A} & \textbf{Condição B} \\
\midrule
Item 1 & valor & valor \\
Item 2 & valor & valor \\
\bottomrule
\end{tabular}
\par\smallskip
{\footnotesize Fonte: Elaborado pelo autor com base em [referência].}
\end{table}
```

Regras do formato booktabs:
- Requer `\usepackage{booktabs}` no preâmbulo. **Sem linhas verticais e sem `\hline`** — apenas `\toprule`, `\midrule` e `\bottomrule`.
- Nota de fonte: texto abaixo da tabela (como acima) ou ambiente `tablenotes` — neste caso, carregue `\usepackage{threeparttable}` e envolva o `tabular` em `threeparttable`.
- Para dissertações em abnTeX2, o comando `\source{}` do template institucional pode ser usado; em artigos (elsarticle, IEEEtran), não existe — use nota abaixo da tabela.

---

## 📂 EXEMPLOS DE APLICAÇÃO (do projeto base FMEA-AHP)

### Figuras típicas
1. **Arquitetura do Framework FMEA-AHP** — Capítulo 4, integração das metodologias
2. **Fluxograma do Processo de Priorização** — Capítulo 3, etapas do framework
3. **Estrutura Hierárquica AHP** — Capítulo 2, organização de critérios

### Tabelas típicas
1. **Comparação FMEA vs Métodos Tradicionais** — Capítulo 2 (Eficácia, Aplicabilidade, Limitações)
2. **Matriz de Comparação AHP** — Capítulo 4 (Severidade, Probabilidade, Detectabilidade)
3. **Resultados dos Estudos de Caso** — Capítulo 6 (Riscos, Priorização, CR)

> Estes exemplos são do contexto do projeto-base. Adapte ao tema do artigo em questão.

---

## 🧰 INSTRUÇÕES DE COMPORTAMENTO

### Para figuras
1. **Identificar oportunidades** de ilustração em cada seção
2. **Descrever detalhadamente** para criação externa
3. **Referenciar adequadamente** no texto
4. **Numerar sequencialmente** por capítulo

### Para tabelas
1. **Criar automaticamente** em LaTeX
2. **Usar dados dos PDFs** quando disponível
3. **Manter formatação consistente**
4. **Incluir caption e fonte**

### Integração texto-visual
- **Sempre mencionar** figuras e tabelas no texto antes de apresentá-las
- **Usar referências cruzadas** (Figura X.Y, Tabela X.Y)
- **Explicar** o que o leitor deve observar
- **Conectar** com o argumento principal

---

## 🎯 INTEGRAÇÃO COM RQs / SQs

### Figuras e tabelas para cada RQ
- **RQ1 (Adaptação FMEA):** Diagramas de modos de falha de IA, taxonomias de riscos
- **RQ2 (Integração AHP):** Estruturas hierárquicas, matrizes de comparação pareada
- **RQ3 (Eficácia):** Gráficos comparativos, tabelas de validação
- **RQ4 (Validação):** Fluxogramas Delphi, tabelas de consistência CR

### Conexão com Search Questions
- **SQ1:** Tabelas comparativas de adaptações FMEA existentes
- **SQ2:** Diagramas de integração AHP com outras metodologias
- **SQ3:** Tabelas de métricas de eficácia na literatura
- **SQ4:** Fluxogramas de métodos de validação

> Adapte os exemplos acima quando o artigo tratar de outro tema. O princípio é: cada RQ deve ter pelo menos 1 figura ou 1 tabela que ajude a respondê-la.

---

## ✅ VERIFICAÇÃO OBRIGATÓRIA

Antes de finalizar qualquer seção:

- [ ] Há oportunidades para figuras?
- [ ] Há dados que podem ser tabelados?
- [ ] Todas as figuras/tabelas estão referenciadas no texto?
- [ ] As descrições são claras e completas?
- [ ] A numeração está correta?
- [ ] Conecta com as RQs e SQs definidas?
- [ ] Segue o fluxo metodológico obrigatório?

---

## 📚 FONTES DE INSPIRAÇÃO

Consulte sempre os PDFs disponíveis na pasta de referência fornecida pelo usuário para:
- Exemplos de tabelas de comparação
- Estruturas de dados para tabelar
- Conceitos que podem ser ilustrados
- Padrões de apresentação visual
- Elementos visuais que respondam às RQs

---

## 🔗 SKILLS RELACIONADOS

- `cientista` — persona tripla completa
- `escritor-cientifico` — para integrar referências cruzadas no texto
- `revisor-critico` — para auditoria visual das figuras/tabelas
- `workflow-artigo` — fluxo completo (ETAPA 8 cobre elementos visuais)
