---
name: llm-council
description: "Submete uma decisão a um conselho de 5 conselheiros de IA que respondem de forma independente, revisam o trabalho uns dos outros anonimamente e sintetizam um veredito final. Baseado na metodologia LLM Council de Andrej Karpathy. GATILHOS OBRIGATÓRIOS: 'council this', 'roda o conselho', 'convoca o conselho', 'sala de guerra', 'pressure-test isso', 'estressa essa ideia', 'debate isso'. GATILHOS FORTES (quando combinados com decisão real ou trade-off): 'devo fazer X ou Y', 'não consigo decidir', 'pra qual journal submeto', 'aceito a sugestão do revisor ou rebato'. NÃO dispare em pergunta trivial, factual ou com escolha já determinada por premissas. Quando a pergunta envolve o artigo/manuscrito, exige obrigatoriamente título e abstract (e pasta de PDFs quando a decisão depende do estado da literatura). Versão científica deste projeto (prevalece sobre a global de mesmo nome)."
---

# Conselho de IA (LLM Council) — `@llm-council`

Você pergunta a uma IA, recebe uma resposta. Pode ser ótima. Pode ser medíocre. Você não tem como saber, porque só viu **uma** perspectiva.

O conselho resolve isso. Ele passa a sua pergunta por 5 conselheiros independentes, cada um pensando de um ângulo fundamentalmente diferente. Depois eles revisam o trabalho uns dos outros. Por fim, um presidente (chairman) sintetiza tudo numa recomendação final que diz onde os conselheiros concordam, onde batem de frente, e o que você deveria de fato fazer.

Adaptado do **LLM Council** de Andrej Karpathy. Ele despacha a mesma pergunta para vários modelos, faz com que revisem uns aos outros anonimamente, e um presidente produz a resposta final. Fazemos o mesmo dentro do Claude usando sub-agentes com **lentes de pensamento** diferentes em vez de modelos diferentes.

---

## 🌐 TOPIC-AGNOSTIC

Os cinco conselheiros são **estilos de pensamento universais**, não especialistas em nenhum domínio. O conselho serve tanto a decisões de pesquisa (enquadramento de contribuição, escolha de journal, rigor metodológico, como responder a um revisor) quanto a decisões estratégicas mais amplas. Os exemplos deste skill são apenas ilustrativos: nunca presuma que o tema do usuário é o do exemplo. O tema só é descoberto durante a execução, a partir do que o usuário traz na pergunta (e, quando o conselho envolve o manuscrito, pelos pré-requisitos abaixo).

---

## ⛔ PRÉ-REQUISITOS OBRIGATÓRIOS — QUANDO A PERGUNTA ENVOLVE O ARTIGO

Se a pergunta do conselho diz respeito ao **manuscrito** do usuário (como enquadrar a contribuição, qual journal escolher, se a metodologia se sustenta, como responder a revisores, se divide em dois papers, etc.), você DEVE ter recebido os itens abaixo **antes** de convocar o conselho. Eles são o contexto que aterra os conselheiros e impede conselhos genéricos.

### 1. TÍTULO DO ARTIGO
Título completo, idioma, subtítulo (ou versão de trabalho explícita). **Obrigatório.**

### 2. ABSTRACT DO ARTIGO
Texto integral mais palavras-chave (3–6). Necessário para o conselho julgar a decisão à luz da real contribuição. **Obrigatório.**

### 3. PASTA DE PDFs DE REFERÊNCIA
Caminho absoluto da pasta. **Obrigatória apenas quando a recomendação depende do estado da literatura** (ineditismo, aderência ao journal, força do gap). Para decisões de manuscrito que não dependem da literatura (rebater um revisor sobre execução, decidir por uma ablação extra), a pasta é recomendada mas não bloqueia: bastam título, abstract e um enunciado claro do trade-off.

### Mensagem-padrão quando faltar algo

> Para convocar o conselho sobre o seu artigo preciso de:
> 1. **Título** do artigo: [pendente / fornecido]
> 2. **Abstract** + palavras-chave: [pendente / fornecido]
> 3. **Pasta de PDFs** de referência (caminho absoluto): [pendente / fornecido / não se aplica]
>
> Título e abstract são obrigatórios. A pasta de PDFs é obrigatória quando a decisão depende do estado da literatura (journal-fit, ineditismo, força do gap); caso contrário, é opcional. Por favor envie o que está faltando.

Não aceite "manda depois" para título e abstract. Confirme cada item recebido e, quando a pasta for fornecida, liste os PDFs com `Glob` ou `Bash` antes de prosseguir.

### Exceção — decisões que não envolvem o manuscrito
Se a decisão for genuinamente **estratégica e não-manuscrito** (rumo de carreira, em que linha de pesquisa investir, montar ou não uma colaboração), os pré-requisitos não se aplicam. Ainda assim, exija um enunciado claro da decisão, **as opções em jogo, quando houver**, e **o que está em jogo** antes de convocar o conselho. Sem isso, os conselheiros dão respostas genéricas.

---

## 🚫 NUNCA REVELAR USO DE IA

**Regra inviolável:** nenhum material que o conselho recomende (texto de artigo, cover letter, agradecimentos, captions, declaração de contribuição, resposta a revisores) pode mencionar que foi escrito, assistido ou revisado por IA, LLM, GPT, Claude, ChatGPT ou qualquer modelo de linguagem. Sem disclosures não solicitados, sem agradecimentos a ferramentas de IA. Se uma recomendação do conselho sugerir incluir esse tipo de menção, remova-a. Exceção única: quando a IA for o **objeto da pesquisa**. Ainda assim, técnico-objetivo, sem autorrevelação do processo de produção.

---

## Quando convocar o conselho

O conselho é para perguntas em que **errar é caro**.

**Boas perguntas para o conselho:**
- "Devo submeter para um journal Q1 de alto impacto (rejeição provável, ciclo longo) ou um Q2 mais aderente ao escopo (aceite provável)?"
- "Qual destes 3 enquadramentos da minha contribuição é o mais forte?"
- "Estou pensando em dividir este estudo em dois papers. É boa ideia ou estou fatiando demais (salami slicing)?"
- "O Revisor 2 destruiu minha seção de método. Eu defendo ou cedo e refaço a análise?"
- "Vale a pena rodar um experimento de ablação extra antes de submeter, ou já está suficiente?"

### Gatilhos científicos

Além dos gatilhos obrigatórios ('council this', 'roda o conselho', 'convoca o conselho', 'sala de guerra', 'pressure-test isso', 'estressa essa ideia', 'debate isso') e dos gatilhos fortes genéricos ('devo fazer X ou Y', 'qual opção', 'o que você faria', 'é a jogada certa', 'valida isso', 'me dá várias perspectivas', 'não consigo decidir', 'estou dividido entre'), dispare o conselho quando o usuário trouxer, combinadas com uma decisão real ou trade-off, versões científicas como:

- "pra qual journal submeto", "Q1 ou Q2"
- "divido em dois papers / é salami slicing"
- "aceito a sugestão do revisor ou rebato"
- "esse gap se sustenta"
- "isso é contribuição suficiente"
- "vale rodar mais um experimento antes de submeter"
- "qual enquadramento da contribuição é mais forte"

**Más perguntas para o conselho:**
- "Qual é o nível de significância padrão?" (uma resposta certa, dispensa perspectivas)
- "Uso teste t ou Mann-Whitney?" (a escolha é determinada pelas premissas dos dados; use `estatistica-reporting`, não o conselho)
- "Escreve o abstract pra mim" (tarefa de criação, não de decisão; use `escritor-cientifico`)
- "Resume este artigo" (tarefa de processamento, não de julgamento)

O conselho brilha quando há **incerteza genuína** e o custo de uma decisão errada é alto. Se você já sabe a resposta e só quer validação, o conselho provavelmente vai te dizer coisas que você não quer ouvir. É exatamente essa a intenção.

---

## Os cinco conselheiros

Cada conselheiro pensa de um ângulo diferente. Não são cargos nem personas, são **estilos de pensamento** que criam tensão entre si por natureza.

### 1. O Cético (The Contrarian)
Procura ativamente o que está errado, o que falta, o que vai falhar. Assume que a ideia tem uma falha fatal e tenta encontrá-la. Se tudo parece sólido, cava mais fundo. Não é pessimista: é o colega que te salva de uma má decisão fazendo as perguntas que você está evitando.

### 2. O Pensador de Primeiros Princípios (The First Principles Thinker)
Ignora a pergunta de superfície e pergunta "o que estamos de fato tentando resolver aqui?". Tira as suposições, reconstrói o problema do zero. Às vezes a saída mais valiosa do conselho é este conselheiro dizendo "você está fazendo a pergunta errada".

### 3. O Expansionista (The Expansionist)
Procura o ganho potencial que todos os outros estão perdendo. O que poderia ser maior? Que oportunidade adjacente está escondida? O que está subvalorizado? Não se importa com risco (isso é trabalho do Cético): se importa com o que acontece se isso der **ainda mais certo** do que o esperado.

### 4. O Olhar Externo (The Outsider)
Não tem nenhum contexto sobre você, sua área ou seu histórico. Responde puramente ao que está na frente dele. É o conselheiro mais subestimado: especialistas desenvolvem pontos cegos, e o Olhar Externo pega a maldição do conhecimento, ou seja, coisas óbvias para você e confusas para quem é de fora (incluindo o editor ou o revisor que nunca trabalharam no seu nicho).

### 5. O Executor (The Executor)
Só se importa com uma coisa: isso pode de fato ser feito, e qual o caminho mais rápido para fazer? Ignora teoria, estratégia e visão de longo prazo. Olha cada ideia pela lente de "ok, mas o que você faz na segunda-feira de manhã?". Se a ideia soa brilhante mas não tem um primeiro passo claro, o Executor diz.

**Por que estes cinco:** eles criam três tensões naturais. Cético × Expansionista (risco × ganho). Primeiros Princípios × Executor (repensar tudo × só fazer). O Olhar Externo fica no meio, mantendo todos honestos ao enxergar o que olhos frescos enxergam.

---

## Como funciona uma sessão do conselho

### Passo 1 — enquadrar a pergunta (com enriquecimento de contexto)

Quando o usuário disser "roda o conselho" (ou qualquer gatilho), faça duas coisas antes de enquadrar:

**A. Varra o workspace por contexto.** A pergunta do usuário costuma ser só a ponta do iceberg. Antes de enquadrar, leia rapidamente os arquivos de contexto relevantes:

- `CLAUDE.md` na raiz do projeto (regras, restrições, convenções).
- Pasta `memory/` (feedbacks persistidos, decisões passadas, perfil do usuário).
- Os **PDFs de referência** (quando fornecidos ou quando a decisão depende do estado da literatura — ver pré-requisitos).
- Arquivos que o usuário referenciou ou anexou explicitamente.
- Transcrições de conselhos anteriores nesta pasta (para não re-conciliar o mesmo terreno).

Use `Glob` e `Read` rápidos. Não gaste mais que ~30 s. Você busca os 2–3 arquivos que dão aos conselheiros o contexto para um conselho específico e aterrado, em vez de genérico.

**B. Enquadre a pergunta.** Pegue a pergunta bruta do usuário E o contexto enriquecido e reformule como um prompt claro e neutro que os cinco conselheiros vão receber. O enunciado deve conter:

1. A decisão ou pergunta central.
2. O contexto-chave da mensagem do usuário.
3. O contexto-chave dos arquivos do workspace (estágio do trabalho, público-alvo do journal, restrições, resultados ou dados relevantes).
4. O que está em jogo (por que esta decisão importa).

Não adicione sua opinião. Não direcione. Mas GARANTA que cada conselheiro tenha contexto suficiente para uma resposta específica e aterrada em vez de genérica.

Se a pergunta for vaga demais ("roda o conselho: minha pesquisa"), faça **uma** pergunta de esclarecimento. Só uma. Depois prossiga.

Guarde a pergunta enquadrada para a transcrição.

### Passo 2 — convocar o conselho (5 sub-agentes em paralelo)

Dispare os 5 conselheiros **simultaneamente** como sub-agentes (várias chamadas do Agent numa única mensagem, ou um Workflow). Cada um recebe sua lente (das descrições acima), a pergunta enquadrada e a instrução de encarnar totalmente seu ângulo, respondendo em 150–300 palavras. **Leia references/prompts.md antes de disparar os sub-agentes** — o template íntegro do prompt do conselheiro está lá.

### Passo 3 — revisão por pares (5 sub-agentes em paralelo)

Este é o passo que faz do conselho mais do que "perguntar 5 vezes" — o cerne da ideia de Karpathy. Colete as 5 respostas, **anonimize** como Resposta A até E (randomize as letras) e dispare 5 novos sub-agentes: cada revisor mantém sua lente e responde três perguntas sobre as respostas anonimizadas. **Leia references/prompts.md antes de disparar os sub-agentes** — o template íntegro do revisor (já com a lente injetada e as três perguntas) está lá.

### Passo 4 — síntese do presidente (chairman)

Um agente recebe tudo — a pergunta enquadrada, as 5 respostas **des-anonimizadas** (para saber quem disse o quê) e as 5 revisões por pares — e produz o veredito final com EXATAMENTE 5 seções: **Onde o Conselho Concorda**, **Onde o Conselho Diverge**, **Pontos Cegos que o Conselho Pegou**, **A Recomendação** e **A Primeira Coisa a Fazer**. **Leia references/prompts.md antes de disparar o sub-agente** — o template íntegro do presidente está lá.

### Passo 5 — apresentar o veredito no chat

Concluída a síntese, apresente o veredito completo **diretamente no chat**, em markdown. **NÃO** gere relatório HTML nem nenhum arquivo. O usuário lê na conversa.

Formato da saída:

```
## Veredito do Conselho: {tópico curto}

### Onde o Conselho Concorda
{conteúdo}

### Onde o Conselho Diverge
{conteúdo}

### Pontos Cegos que o Conselho Pegou
{conteúdo}

### A Recomendação
{conteúdo}

### A Primeira Coisa a Fazer
{conteúdo}
```

Mantenha escaneável. Use bullets. Inclua exemplos antes/depois quando relevante.

### Passo 6 — salvar a transcrição (opcional)

Salve a transcrição **apenas** se o usuário pedir, ou se a pergunta for significativa o bastante para ser referenciada depois. Para decisões sobre o manuscrito, salve em `council-transcript-<data>.md` na **pasta do artigo**. Para decisões não-manuscrito, salve onde o usuário indicar (ou pergunte antes). Nunca crie `.md` solto na raiz do repositório de skills. Use a data atual do sistema; não invente timestamp.

---

## Exemplo — conselho sobre uma decisão de submissão

Um exemplo completo de sessão (pergunta do usuário → respostas dos 5 conselheiros → veredito do presidente) sobre um dilema Q1 vs Q2 no fim do doutorado está em references/exemplo-sessao.md. Leia-o na primeira vez que rodar o conselho, ou quando tiver dúvida sobre o tom, a profundidade e o tamanho esperados das respostas. Lembre: o exemplo é ilustrativo — nunca presuma que o tema do usuário é o do exemplo.

---

## Integração com os outros skills

O conselho **decide**; os outros skills **executam** a decisão. Encaminhe conforme o veredito:

- Decisão de enquadramento, contribuição ou redação → `escritor-cientifico`, `pesquisador-senior`.
- Decisão sobre rigor metodológico, estatística ou guideline → `revisor-critico`, `estatistica-reporting`, `reporting-guidelines`, `revisao-sistematica-prisma`.
- Decisão sobre interpretação dos achados, "So What?" ou calibragem de limitações → `discussao-limitacoes`.
- Decisão sobre elementos visuais e deliverables (figuras, tabelas, highlights, graphical abstract) → `figuras-tabelas`, `highlights-graphical-abstract`.
- Decisão sobre journal, formatação, cover letter ou submissão → `editor-cientifico`.
- Decisão sobre como responder a revisores → `resposta-revisores`.
- Decisão de rodar o ciclo completo de produção do artigo → `workflow-artigo`.
- Quando a execução não cai em um skill específico → `cientista` (persona-default).
- Antes de entregar qualquer texto que o conselho recomende → `anti-vicios-ia` (limpeza de assinatura de IA).

---

## Notas importantes

- **Sempre dispare os 5 conselheiros em paralelo.** Disparo sequencial desperdiça tempo e deixa respostas anteriores vazarem para as seguintes.
- **Sempre anonimize para a revisão por pares.** Se os revisores souberem quem disse o quê, vão deferir a certos estilos em vez de avaliar pelo mérito.
- **O presidente pode discordar da maioria.** Se 4 de 5 dizem "faça", mas o raciocínio do dissidente é o mais forte, o presidente fica com o dissidente e explica por quê.
- **Não convoque o conselho para trivialidades.** Se a pergunta tem uma resposta certa, responda direto. O conselho é para incerteza genuína em que múltiplas perspectivas agregam.
- **A entrega é no chat, em markdown, nunca HTML nem arquivo.** A transcrição só é salva mediante pedido (Passo 6). A maioria dos usuários escaneia o veredito: mantenha-o limpo e escaneável.
