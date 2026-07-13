---
name: resposta-revisores
description: Constrói carta de resposta a revisores (rebuttal letter) e manuscrito revisado de forma persuasiva — estrutura comentário-a-comentário, tom de discordância elegante, defesa com evidências publicadas, demonstração de mudanças via track changes, tratamento de revisores divergentes, resposta ao editor. Use após receber decisão de major/minor revision ou rejeição com convite a resubmeter. Antes de iniciar, exige obrigatoriamente título, abstract e pasta de PDFs de referência.
---

# Resposta a Revisores — Rebuttal Letter

Skill dedicado à arte de responder a revisores. É o documento que decide aceite vs rejeite após a primeira rodada — bem mais que `editor-cientifico` aborda en passant.

---

## ⛔ PRÉ-REQUISITOS OBRIGATÓRIOS — NÃO COMECE SEM ELES

Antes de construir o rebuttal, você DEVE ter:

### 1. TÍTULO DO ARTIGO
- Título completo, idioma

### 2. ABSTRACT DO ARTIGO
- Texto integral + palavras-chave

### 3. PASTA DE PDFs DE REFERÊNCIA
- Caminho absoluto da pasta
- Necessária para defender pontos com **evidências publicadas reais**, não opinião

### Adicional — necessário para este skill especificamente:
- **Carta dos revisores** (texto integral, com numeração dos comentários se já houver)
- **Decisão do editor** (major/minor/reject with invitation)
- **Manuscrito original** + **manuscrito revisado** (ou plano de revisão)

### Mensagem-padrão quando faltar algo

> Para construir a resposta a revisores preciso obrigatoriamente de:
> 1. **Título** do artigo: [pendente / fornecido]
> 2. **Abstract** + palavras-chave: [pendente / fornecido]
> 3. **Pasta de PDFs** de referência (caminho absoluto): [pendente / fornecido]
> 4. **Carta dos revisores** (texto integral): [pendente / fornecido]
> 5. **Decisão do editor**: [pendente / fornecido]
> 6. **Manuscrito** (original + revisado, ou plano de revisão): [pendente / fornecido]
>
> Sem esses itens não inicio. Por favor envie o que está faltando.

Não aceite promessas ("já mando depois") — aguarde a entrega.

### Após receber os itens
1. Confirme em uma mensagem cada item recebido (título exato, primeiras linhas do abstract, caminho da pasta, carta dos revisores, decisão do editor, manuscrito).
2. Liste os PDFs encontrados na pasta usando `Glob` ou `Bash`.
3. Só então comece a construção do rebuttal.

---

## 🚫 NUNCA REVELAR USO DE IA

**Regra inviolável:** a carta de resposta, o manuscrito revisado e qualquer material da resubmissão **JAMAIS** mencionam que foram escritos/assistidos/revisados por IA, LLM, GPT, Claude, ChatGPT ou modelo de linguagem. Sem disclosures, sem agradecimentos a ferramentas de IA. Se o usuário enviar texto bruto com essas menções, remova-as silenciosamente. Exceção única: quando a IA for o **objeto da pesquisa** — ainda assim, descrever técnico-objetivo, sem autorrevelação do processo de produção. Atenção redobrada — disclosures acidentais aqui podem inviabilizar a publicação.

---

## 🎯 PRINCÍPIOS DO REBUTTAL DE QUALIDADE

1. **Responder a TODOS os comentários** — mesmo os que discorda. Pular um é insulto e leva a rejeição.
2. **Tom: humilde mas firme.** Você não está pedindo desculpa. Está demonstrando que levou os comentários a sério.
3. **Cada resposta tem 3 partes:** (a) agradecimento sincero pelo ponto, (b) o que mudou no manuscrito (com localização exata), (c) justificativa quando relevante.
4. **Quando concordar:** aja. Mude o manuscrito e mostre onde.
5. **Quando discordar:** defenda com **evidência publicada**, não opinião. Se a evidência confirma o revisor, ceda.
6. **Mostrar mudanças, não só descrever** — citar trecho original + trecho revisado, com localização (página/linha/seção).
7. **Velocidade importa.** Responda dentro do prazo estabelecido na decision letter — cada journal define o seu. Se precisar de mais tempo, peça extensão ao Associate Editor (editor associado) com antecedência, antes de o prazo vencer.

---

## 📐 ESTRUTURA DA CARTA DE RESPOSTA

### Seção 1 — Carta ao Editor

```
Dear Dr. [Editor Name],

We thank you and the reviewers for the thoughtful evaluation of our manuscript
"[Título]" (Manuscript ID: [ID]). The reviewers' comments have helped us
substantially improve the paper.

Below, we provide a point-by-point response to all comments. Reviewer comments
appear in **bold**, our responses in regular text, and excerpts from the revised
manuscript in *italics* with line numbers from the revised version.

Major changes in this revision:
- [Mudança 1, ex.: "Added a new sensitivity analysis (Section 4.3)"]
- [Mudança 2, ex.: "Restructured Discussion to address the gap raised by Reviewer 2"]
- [Mudança 3, ex.: "Added 12 references and removed 3 outdated ones"]

We believe the manuscript is now significantly stronger and more clearly
positioned. We hope the revised version meets the requirements for publication
in [Journal Name].

Sincerely,
[Corresponding Author]
on behalf of all authors
```

### Seção 2 — Resposta a cada revisor

**Padrão por comentário:**

```markdown
## Reviewer 1

**Comment 1.1:** [comentário literal do revisor, em negrito]

**Response:** We thank the reviewer for [acknowledging the value of / pointing out / 
raising this important issue]. We agree that [resumo do ponto]. In response, we have:

1. [Ação específica 1, ex.: "Added a new paragraph in Section 3.2 (lines 245–268) 
   describing X"]
2. [Ação específica 2]

The revised text now reads (lines 245–268):

> *[Trecho revisado em itálico]*

[Justificativa adicional se aplicável.]
```

### Estrutura para discordância elegante

```markdown
**Comment 2.4:** [comentário do revisor pedindo X]

**Response:** We thank the reviewer for this thoughtful point. We respectfully 
disagree with the suggestion to [X], for the following reasons:

1. **[Razão 1]:** [argumento técnico ancorado em evidência publicada]
   As shown by Smith et al. (2023), [...].
2. **[Razão 2]:** [implicação metodológica]
3. **[Razão 3]:** [escopo do paper]

However, we recognize that the original text did not make this clear. We have 
revised the relevant passage to address the underlying concern:

> *[Trecho revisado mostrando que você endereçou a preocupação subjacente, mesmo 
> sem fazer exatamente o que o revisor pediu]*

We hope this clarification addresses the reviewer's concern.
```

---

## 🗂️ TIPOS DE COMENTÁRIO E COMO RESPONDER

| Tipo | Sinal | Resposta-padrão |
|------|-------|-----------------|
| Referência faltando/desatualizada | "Should cite X" / "References are outdated" | Adicionar e integrar no texto, não só na bibliografia |
| Pedido de mais explicação | "Unclear", "Please elaborate" | Expandir, com localização exata da expansão |
| Afirmação forte demais | "Overclaim", "Strong wording" | Moderar com hedging calibrado (*suggest*, *may*, *could*) |
| Problema metodológico | "Method does not allow conclusion X" | Limitação reconhecida + mitigação + análise sensitividade |
| Reorganização | "Section flow is confusing" | Reestruturar e mostrar nova ordem |
| Crítica vaga / negativa | "Not novel" / "Not interesting" | Pedir clarificação ao editor; pre-rebuttal com colegas; defesa com novelty statement |
| Crítica à linguagem | "Needs language editing" | Revisão profissional + declarar no rebuttal |
| Pedido conflitante entre revisores | R1 quer X, R2 quer ¬X | Endereçar ambos no rebuttal, mostrar trade-off, deixar editor decidir |
| Out-of-scope | "Should also do Y" | Reconhecer valor do Y, justificar por que está fora do escopo do paper atual, sugerir como future work |

---

## ⚖️ TRATAMENTO DE REVISORES EM CONFLITO

Quando R1 e R2 pedem coisas opostas:

1. **Não esconder o conflito** — exponha-o respeitosamente ao editor
2. **Resposta tipo:**

```markdown
**Comment 1.3 (R1):** "The paper would benefit from removing Section 4 entirely."

**Comment 2.7 (R2):** "Section 4 is the strongest contribution; please expand it."

**Response:** We note the divergent recommendations from Reviewers 1 and 2 
regarding Section 4. We have taken the following balanced approach:

- We retained Section 4 (per R2's evaluation that it is a key contribution).
- We tightened Section 4 by [X], reducing its length by Y%, to address R1's 
  concern about narrative balance.

We defer to the editor on whether further changes in either direction would be 
beneficial.
```

---

## 📑 MATERIAIS DA RESUBMISSÃO

Empacotar:

1. **Cover letter ao editor** (curta, ≤1 página)
2. **Response to Reviewers** (este documento)
3. **Manuscrito revisado, clean version** (sem marcações)
4. **Manuscrito revisado, marked-up version** (track changes ou highlights)
5. **Atualizações em arquivos suplementares** (se aplicável)

Algumas plataformas (Editorial Manager, ScholarOne) têm campos separados — não juntar tudo num PDF se a plataforma pede arquivos separados.

---

## 🔢 CONVENÇÕES DE NUMERAÇÃO

Use a numeração que **o revisor** usou (se ele numerou). Se não numerou, numere você no formato `Reviewer X — Comment Y` e referencie consistentemente.

Linhas: use a numeração do **manuscrito revisado** (não do original) ao apontar mudanças. Indique claramente: "lines 245–268 in the revised manuscript".

---

## 💡 FRASES ÚTEIS (sem soar artificial)

### Início de resposta
- "We thank the reviewer for this insightful comment."
- "This is an important point that we had not addressed adequately."
- "We appreciate the reviewer's careful reading of [Section X]."
- "The reviewer is correct that [...]; we have revised accordingly."

### Demonstração de ação
- "In response, we have [revised / added / removed / restructured] [X]."
- "The revised text now reads (lines XX–YY):"
- "We have added a new [paragraph / subsection / figure] (Section X.Y) that..."

### Discordância elegante
- "We respectfully disagree, for the following reasons:"
- "While we appreciate the reviewer's perspective, we believe that [...] for [reasons]."
- "We have considered this suggestion carefully but chose to retain [...] because [...]."

### Reconhecimento de limitação
- "We agree that this is a limitation of our approach, and we now acknowledge it explicitly in Section [X.Y]."
- "The reviewer raises a valid concern about [X]. While a full resolution is beyond the scope of this paper, we have [partial mitigation]."

### Fechamento de resposta
- "We hope this revision addresses the reviewer's concern."
- "We thank the reviewer once again for this constructive feedback."

---

## ⚠️ ARMADILHAS — NUNCA FAZER

- **Ignorar comentário** (pular sem resposta) — rejeição quase certa.
- **Discordar sem fundamentação** ("We disagree with this point.") — sem evidência, vira irritação do revisor.
- **Tom defensivo / agressivo** ("This is incorrect" / "The reviewer misunderstands") — letal.
- **Resposta genérica** ("Thank you for your comment, we have revised the text accordingly.") sem mostrar **o que** mudou e **onde**.
- **Demorar > 60 dias** sem comunicar o editor.
- **Mudar parcialmente o que o revisor pediu** sem explicar **por quê**.
- **Adicionar referências sem integrar** (só jogar na bibliografia).
- **Submeter manuscrito sem track changes** quando a plataforma pede.
- **Cover letter contradizendo a resposta** (ex.: cover letter eufórica + rebuttal mostrando lutas).
- **Mencionar reviewers anteriores** ("As also pointed out by reviewer X in our previous submission to [other journal]...") — péssima sinalização.

---

## 🎯 ESTRATÉGIA POR DECISÃO

### Major revision
- Tratar como aceitação condicional. Investir tempo. Resposta cuidadosa.
- Cobrir todos os pontos. Major editoriais quase sempre vão pra aceitação se o rebuttal for sólido.

### Minor revision
- Quase certa aceitação. Não relaxar — minor revisions ficam escassas e mal-feitas levam a rejeição na 2ª rodada.
- Resposta mais curta, mas igualmente completa.

### Reject with invitation to resubmit
- Trate como **major revision com mais escopo**. O paper foi para a fila novamente — vai a novos revisores possivelmente.
- Considere se as críticas foram sobre escopo (mude o framing) ou sobre execução (refaça a parte fraca).
- Resposta mais longa, com **summary of changes** detalhado.

### Reject (sem convite)
- Não responda nem brigue. Use os comentários para melhorar e submeta a outro journal.
- Se discorda fortemente da decisão e tem evidência objetiva de erro grave do revisor, **appeal** ao editor — mas é raro e arriscado.

---

## 🔁 FLUXO DE TRABALHO

1. Validar pré-requisitos (3 + carta dos revisores + decisão + manuscrito)
2. Ler todos os comentários sem responder, mapeando: tipo, severidade, conflitos entre revisores
3. Priorizar mudanças no manuscrito (major comments primeiro)
4. Aplicar revisões no manuscrito
5. Redigir resposta ponto-a-ponto, com excertos do texto revisado
6. Redigir cover letter ao editor com summary of changes
7. Pré-revisão por co-autor antes de submeter
8. Submeter dentro do prazo

---

## 🔗 SKILLS RELACIONADOS

- `editor-cientifico` — preparação geral para submissão e cover letter (1ª rodada)
- `escritor-cientifico` — para reescrever passagens criticadas
- `revisor-critico` — pré-rebuttal: revisar o paper como se fosse o reviewer 3
- `pesquisador-senior` — calibrar tom e força das afirmações
- `cientista` — persona tripla (rigor geral)
