# Transcrição do Conselho de IA — Plano de publicação RESS

**Data:** 2026-07-13  •  **Pergunta:** o plano em PLANO-PUBLICACAO-RESS.md está correto e completo para submeter o manuscrito Bow-Tie quantitativo à RESS? O que os artigos publicados na RESS têm que o nosso não tem?

**Método:** 5 conselheiros independentes (com acesso aos arquivos da pasta) → revisão por pares anonimizada (A=Executor, B=Cético, C=Olhar Externo, D=Expansionista, E=Primeiros Princípios) → síntese do presidente. Nas 5 revisões por pares, a resposta E (Primeiros Princípios) foi eleita a mais forte por unanimidade.

---

## Veredito do Presidente

## Onde o Conselho Concorda

Cinco vozes independentes, um mesmo diagnóstico — e todas as cinco revisões por pares elegeram a mesma resposta como a mais forte:

1. **O plano é logística, não ciência.** Ele resolve abstract, Zenodo, CRediT e formulários — e não contém uma única linha respondendo às objeções que decidem um desk review de 5 dias na RESS. Cético, Primeiros Princípios e Olhar Externo chegaram a isso separadamente.
2. **"Empirical Validation" no título é a vulnerabilidade central.** Os PFDs são estimados dos mesmos 12 meses cuja melhoria o modelo depois "explica". Isso é calibração, não validação. A Seção 5 valida o *programa de manutenção* (+31 pp), não o *modelo Bow-Tie/BN*. Um revisor da linhagem Khakzad formula essa pergunta em 10 minutos.
3. **A exclusão de 7 de 23 equipamentos (30% de atrito) será lida como viés de seleção**, agravada pela divergência 93,40% vs 93,81% entre os dois manuscritos — a mesma planta produzindo números diferentes em dois papers é aparência de instabilidade dos dados.
4. **A cover letter precisa da frase "o que era impossível antes?"** — "vender a metodologia" sem essa frase é instrução vazia.
5. **Ninguém do projeto ainda leu o manuscrito como revisor** — os sintomas (PFD=0,00 contradizendo o próprio tratamento anti-zero, p<10⁻¹⁶, "Table 2" sem Table 1) indicam que a leitura adversarial nunca aconteceu, e o plano não a prevê.

## Onde o Conselho Diverge

**Um paper ou dois.** Primeiros Princípios sustenta que a premissa dos dois manuscritos é o erro-raiz: um paper Q1 forte com a base cheia elimina o problema 93,40/93,81 pela raiz e vale mais que dois médios cross-citados sob risco de redundância. O Expansionista responde que fundir destrói o portfólio: as contribuições são genuinamente distintas (framework qualitativo vs BN quantitativo), a sobreposição declarada vira duas citações garantidas, e o paper #3 (dynamic Bow-Tie) já está latente no future work. Ambos são razoáveis porque otimizam coisas diferentes: risco de misconduct/desk vs produtividade de carreira.

**Velocidade vs direção.** O Executor quer 3 bloqueantes mortos esta semana (Zenodo, abstract, revisores). Três revisões o acusaram de "acelerar rumo ao desk rejection": executar logística antes de resolver a epistemologia da validação é otimizar o vetor errado — e o Zenodo é o caso agudo, porque um DOI com o dataset de 16 equipamentos **trava publicamente a amostra contestada** antes de a decisão 16-vs-23 ser tomada.

**O caso de manufatura: defeito ou argumento de venda.** O plano trata como risco; o Expansionista inverte — exportar o aparato de barreiras do safety-critical para risco econômico-operacional abre um domínio de aplicação, e a cover letter deve vender isso, não pedir desculpas. Ninguém refutou; mas o Cético implicitamente responde que narrativa não sobrevive se a validação for circular.

## Pontos Cegos que o Conselho Pegou

1. **A objeção fatal tem correção barata com os dados existentes — e nenhum conselheiro a propôs na primeira rodada.** Três revisões convergiram nela: *holdout temporal* (calibrar PFDs nos trimestres 1–2, predizer a trajetória de disponibilidade dos trimestres 3–4; N=64 equipamento-trimestres comporta) e/ou usar **os 7 equipamentos excluídos como out-of-sample gratuito** (calibrar nos 16, predizer os 7). Isso converte a circularidade em validação genuína, legitima o título, responde "que decisão o modelo mudou?" e neutraliza simultaneamente a acusação de viés de sobrevivência. É o achado mais valioso de todo o conselho.
2. **Consentimento da planta para publicar os dados.** "Zenodo hoje" pressupõe autorização documentada para liberar 1.247 OSs e disponibilidade por equipamento de uma planta brasileira identificável. Sem isso, é o único item do plano que vira problema jurídico, não editorial.
3. **A dissertação da UCP é publicação prévia.** O risco de text recycling não é só o irmão JQME — a dissertação pública precisa ser declarada como trabalho anterior.
4. **Ninguém sequenciou as recomendações entre si** — a ordem correta é decisão (validação + base + um-vs-dois) *antes* de depósito e logística.
5. **Ninguém abriu de fato um artigo publicado na RESS** para comparação lado a lado, apesar de a pergunta pedir exatamente isso e as ferramentas estarem disponíveis.

## A Recomendação

**O plano, como está, não é suficiente — e executá-lo na ordem proposta é o caminho mais rápido para queimar o venue.** Ele resolve 100% da conformidade e 0% da pergunta que o editor de triagem fará. A resposta direta à pergunta trazida: *não*, o plano não está completo; falta a camada científica, e ela vem antes da logística.

Reordene assim:

1. **Resolva a epistemologia da validação primeiro.** Rode o holdout temporal (Q1–Q2 → prediz Q3–Q4) e, se os dados dos 7 excluídos permitirem, a predição out-of-sample deles. Se o modelo prediz, "Empirical Validation" no título é honesto e o paper ganha exatamente a seção que o diferencia do que a RESS desk-rejeita. Se não prediz, troque para "Calibration/Demonstration" e considere PSEP como alvo primário — antes de gastar a RESS.
2. **Mantenha dois papers, mas com uma única base.** Discordo parcialmente de Primeiros Princípios: as contribuições são distintas o bastante para dois manuscritos legítimos, *desde que* ambos usem o mesmo dataset e o mesmo número de disponibilidade (decisão 16-vs-23 tomada uma vez, com o Cleber, e a exclusão dos 7 defendida com análise de sensibilidade no texto), com sobreposição declarada nas duas cover letters, cross-citação e a dissertação declarada como trabalho prévio. Dois números divergentes é a única configuração inaceitável.
3. **Só então a logística do Executor** — que está correta em tudo: mensagem única ao Cleber com prazo e gatilho, abstract ≤200, contagem de palavras real, revisores propostos para veto (linhagem Khakzad/Landucci, países distintos). O Zenodo entra *depois* da decisão de base, com consentimento da planta documentado, e no formato ambicioso do Expansionista (pacote de reprodutibilidade com notebooks, não checkbox) — mas só após auditar B3=0,00 e o p-valor contra a saída do R.
4. **Antes de submeter:** leitura adversarial completa (os defeitos mapeados são sintoma, não a lista toda), comparação lado a lado com 3–5 artigos recentes da RESS, e cover letter cuja primeira frase responde "o que era impossível antes": *quantificação de barreiras para falha de programa de manutenção — um risco econômico-operacional, não de segurança — com inferência diagnóstica reversa, domínio que a linhagem Bow-Tie/BN nunca cobriu*.

## A Primeira Coisa a Fazer

**Rodar o teste de holdout temporal com os CSVs já existentes em `data/`: calibrar os PFDs por barreira nos trimestres 1–2 e verificar se o modelo prediz a trajetória de disponibilidade dos trimestres 3–4.** O resultado desse único teste decide o título, a seção de validação, o venue primário e o conteúdo da mensagem ao Cleber — tudo o mais no plano é downstream dele. Se os CSVs locais não bastarem, o próprio bloqueio define o pedido exato de dados/scripts que vai na mensagem única ao Cleber.

---

## Respostas dos conselheiros (1ª rodada)

### O Cético

**A falha fatal: o plano é de logística, não de ciência.** Ele resolve abstract, DOI e formulários — mas a pergunta era "está no nível do que a RESS publica?", e o plano não contém uma única comparação com artigo publicado na RESS, nem antecipação das objeções científicas que decidem a revisão. Três objeções que um revisor Q1 fará e o plano ignora:

1. **"Empirical Validation" no título é circular.** Os PFDs são estimados dos mesmos 12 meses que depois "validam" o modelo. Não há out-of-sample, não há checagem preditiva. E o salto conceitual central — conformidade operacional ≡ falha da barreira sob demanda — é assumido, não demonstrado. Isso derruba a contribuição inteira, não uma seção.

2. **O desenho é antes-depois, caso único, sem controle, com 30% de atrito** (7 de 23 equipamentos excluídos). O manuscrito-irmão, com a base cheia, dá 93,81% vs 93,40% — ou seja, o resultado é sensível à exclusão. O plano trata isso como "documentar qual base"; um revisor tratará como viés de seleção. Pior: dois artigos publicados com números divergentes do mesmo caso não é risco de redundância, é aparência de instabilidade dos dados.

3. **A novidade é incremental sobre uma linhagem de 2012–2013.** Wilson, Jeffreys, LOPA-β e conversão BN são peças padrão. A RESS desk-rejeita exatamente isso em 5 dias. A cover letter precisa responder "o que era impossível antes?" — o plano manda "vender a metodologia" sem dizer qual é a frase.

Sintoma agravante: um manuscrito "90–95% pronto" com PFD=0,00 contradizendo o próprio tratamento anti-zero e p<10⁻¹⁶ reportado (amadorismo; use p<0,001) sugere que ninguém ainda o leu como revisor. Façam isso antes de gastar o venue — a escada de fallbacks não devolve os meses perdidos.

### O Pensador de Primeiros Princípios

Vocês estão perguntando "o plano está completo?" quando a pergunta certa é: **o que este artigo permite prever que os dados brutos já não diziam?** O plano é excelente em conformidade (abstract, DOI, numeração de tabelas) — e conformidade não é o que mata um paper na RESS.

Desmontando até o alicerce: o método define pfd = 1 − taxa de conformidade, estima essas taxas dos mesmos 12 meses de dados cuja melhoria de disponibilidade o modelo pretende explicar, e chama isso de "Empirical Validation" no título. Isso não é validação — é **calibração**. Não há predição out-of-sample, não há teste do modelo contra dado independente; a Seção 5 valida o *programa de manutenção* (o +31 pp), não o *modelo Bow-Tie/BN*. Um revisor da linhagem Khakzad fará exatamente esta pergunta em 10 minutos, e nenhum item do checklist P0–P6 a responde. O manuscrito já tem os ingredientes da defesa (sensibilidade ao expoente k, banda ±0,15, hedge do proxy) — mas o plano não tem uma fase "escrever o parágrafo que responde 'o que o BN prevê além da re-descrição das estatísticas de conformidade em linguagem de barreiras?'". Se esse parágrafo não puder ser escrito honestamente, o título precisa trocar "Validation" por "Calibration/Demonstration" e o alvo primário talvez seja PSEP, não fallback.

Segunda suposição não examinada: que devem existir dois manuscritos. A pergunta não é "em que ordem submeter", é **"o irmão JQME deveria existir?"** Um paper Q1 forte com o caso inteiro vale mais que dois médios se cross-citando sob risco de redundância — e elimina o problema 93,40% vs 93,81% pela raiz (uma base, um número).

O plano está 95% certo sobre 60% do problema. Os 40% restantes — epistemologia da validação e estratégia de um-vs-dois papers — são o que decide o desk.

### O Expansionista

Três ganhos enterrados no plano que ninguém está monetizando:

**1. O "defeito" do caso de manufatura é o argumento de venda.** O plano trata "sistema menos complexo do escopo" como risco a mitigar. Inverta: a RESS está saturada de nuclear/offshore/químico. Este artigo *exporta* o aparato de barreiras (PFD, LOPA, BN) do safety-critical para risco econômico-operacional — um domínio ordens de magnitude maior em número de plantas. A cover letter deve vender "abrimos um mercado novo para a linhagem Khakzad", não pedir desculpas pelo caso. Papers que abrem domínio de aplicação viram âncora de citação.

**2. O depósito Zenodo está subdimensionado.** O plano trata como checkbox ("depositar CSVs"). Transforme em pacote de reprodutibilidade completo: CSVs + notebooks que regeneram o Monte Carlo B=10.000, os intervalos Wilson/Jeffreys e a inferência BN, com DOI versionado e README. O manuscrito já promete "code implementing the propagation are released" (linha ~1468 do texto extraído) — cumprir isso em grande estilo neutraliza o risco de desk rejection por "aplicação sem novidade" e é exatamente o que diferencia os artigos RESS mais citados. Custo: 1-2 dias. Retorno: reprodutibilidade citável independente do paper.

**3. Isto não é um artigo, é o primeiro de uma série.** O §7/future work já contém o paper #3: atualização Bayesiana sequencial online (Beta-conjugada, dynamic Bow-Tie) — a fronteira quente de manutenção prescritiva/digital twin. Nomeie isso explicitamente na conclusão como agenda, e o par RESS+JQME (cross-citado, declarado) vira portfólio autorreferente: cada aceite puxa o outro. O "risco de sobreposição" bem declarado é, na verdade, duas citações garantidas.

Bônus: os 4 revisores sugeridos devem vir da linhagem direta (Khakzad, Landucci, grupos de dynamic Bow-Tie) — são quem mais ganha citando e estendendo o método.

O que falta no plano não é correção; é ambição empacotada.

### O Olhar Externo

Li o plano e o abstract como quem nunca viu o projeto. Três coisas saltam aos olhos de fora — e nenhuma está no plano.

**1. A história que um estranho lê não é a que vocês contam.** Para um leitor fresco, o enredo é: "uma fábrica mal gerida (62% de disponibilidade!) começou a fazer manutenção direito e melhorou". O aparato Bow-Tie/BN parece parafuso bonito em cima de um turnaround gerencial. A pergunta óbvia de quem chega de fora — e que o editor de triagem de 5 dias fará — é: **que decisão o modelo mudou que o antes-depois estatístico não mudaria?** Se a inferência diagnóstica da BN não altera nenhuma escolha concreta no caso, o artigo é exatamente o que a própria revista filtra: aplicação re-descrevendo um resultado. O plano lista abstract, Zenodo, CRediT — e não tem uma única linha atacando essa pergunta.

**2. "Empirical Validation" no título, mas o caso valida a intervenção, não o método.** O texto até hedgeia ("analytically generalisable demonstration"), mas o título promete mais do que a conclusão entrega. Estranho nota a dissonância em 30 segundos.

**3. Números que gritam "bom demais".** ROI 682%, payback 47 dias, +31 pp — de fora, isso soa a prospecto de investimento, não a artigo Q1. E 7 de 23 equipamentos descartados por "data-completeness" é a primeira coisa que eu, sem contexto, chamaria de viés de sobrevivência. Cadê a análise mostrando que os excluídos não destruiriam o resultado?

**O que falta no plano:** ele é 100% logística de formulário. Falta a etapa que importa: colocar o manuscrito lado a lado com 3–5 artigos recém-publicados na RESS e uma leitura cega por alguém de fora do projeto. Vocês verificaram os limites de palavras; ninguém verificou se um estranho acredita na história.

### O Executor

O plano é bom — mas está inteiro pendurado no Cleber (P0), e o plano não diz o que fazer se o Cleber demorar. Segunda-feira de manhã:

1. **Uma única mensagem ao Cleber, hoje**, com as 5 decisões (ROI, autoria, ordem RESS/JQME, base 16/23 vs. 23, coautoria) **+ pedido do `.tex` + da saída do R**. Não em 5 conversas — em uma, com prazo: "se não responder até sexta, começo o porte pelo plano B". Portar de PDF custa dias; esperar indefinidamente custa semanas. Fixe o gatilho agora.

2. **Zenodo hoje.** P3 não depende de ninguém — o plano até admite ("pode antecipar"), então antecipe. `data/` já tem CSVs e LICENSE. DOI reservado em 30 minutos, bloqueante nº 11 morto.

3. **Abstract ≤200 hoje.** Você tem o texto extraído; não precisa do `.tex` para reescrever 350→200 palavras. Bloqueante nº 6 morto.

4. **Contagem de palavras agora**, não em P6. Se está "no limite" (~13,6k), você provavelmente já estourou — descubra hoje quanto cortar e marque os candidatos (derivações → Appendix), senão P2 vira P2+P2b.

5. **`revisores-sugeridos.md` tem slots vazios.** Isso não é "preencher com Cleber" — proponha 4 nomes concretos (linhagem Khakzad/Landucci/Abimbola, países distintos) e mande para ele só vetar. Proposta pronta anda; slot vazio não.

Falha real que vejo: as correções 7 e 10 (p-valor, PFD de B3) **exigem os dados/scripts do R** — sem eles você não sabe qual número está certo e vai "harmonizar" no chute, o que é exatamente o tipo de coisa que revisor de RESS pega. Isso pertence ao item 1.

Resumo: 3 dos 7 bloqueantes morrem esta semana sem o Cleber. O resto é uma mensagem com prazo. Execute.

---

## Revisões por pares (respostas anonimizadas A–E; A=Executor, B=Cético, C=Olhar Externo, D=Expansionista, E=Primeiros Princípios)

### Revisão do Cético

**1. Mais forte: E.** É a única que ataca o alicerce e não o andaime: PFD calibrado nos mesmos 12 meses que "validam" o modelo não é validação — e nenhum item P0–P6 responde isso. E vai além de B (que faz diagnóstico parecido) ao questionar a premissa não examinada de que devem existir dois papers. B e C corroboram; E é a versão com decisão acionável (retitular ou escrever o parágrafo-defesa).

**2. Maior ponto cego: A.** É execução pura sobre um manuscrito presumido cientificamente pronto. Matar 3 bloqueantes esta semana só acelera a chegada ao desk reject se a objeção de circularidade (B/C/E) ficar sem resposta. "Zenodo hoje" é o exemplo perfeito: velocidade tratada como virtude onde o problema é conteúdo. D tem defeito parecido (monetiza forças ignorando o defeito estrutural), mas ao menos muda a narrativa; A só acelera a fila.

**3. O que todos deixaram passar:** ninguém perguntou **quem autoriza publicar os dados**. "Depositar CSVs no Zenodo hoje" pressupõe que a planta brasileira consentiu com liberação pública de dados operacionais (1.247 OSs, disponibilidade por equipamento) — sem esse consentimento documentado, o depósito é o único item do plano que pode virar problema jurídico, não editorial. E ninguém cobrou declarar a dissertação-fonte (documento público) como trabalho prévio — risco de text-recycling independente do irmão JQME.

### Revisão do Primeiros Princípios

**1. Mais forte: E.** É a única que desce ao alicerce epistemológico — PFD estimado dos mesmos 12 meses que "validam" o modelo é calibração, não validação — e a única que questiona a premissa estrutural de que devem existir dois manuscritos, em vez de otimizar a ordem de submissão. B faz a mesma crítica científica, mas E reformula o problema; B só o aponta.

**2. Maior ponto cego: A.** É pura logística de execução e assume que a ciência do plano está sã. Matar 3 bloqueantes esta semana acelera a chegada a um desk rejection: Zenodo, abstract e revisores não respondem "o que o BN previu que o antes-depois não mostrava?". A otimiza velocidade num vetor possivelmente errado. (D tem vício simétrico: só upside, ignora a circularidade.)

**3. O que todas perderam:** ninguém notou que a crítica central é **respondível com os dados existentes**: N=64 equipamento-trimestres em 4 trimestres permite holdout temporal — calibrar PFDs nos trimestres 1–2 e predizer a trajetória de disponibilidade dos trimestres 3–4. Isso converte "calibration" em validação genuína sem coletar nada novo, e decide entre o título atual e o rebaixamento para "Demonstration". Segundo ponto ausente: a dissertação da UCP é publicação prévia — o risco de text recycling não é só o irmão JQME.

### Revisão do Expansionista

**1. Mais forte: E.** É a única que ataca o alicerce — pfd calibrado nos mesmos 12 meses que "validam" o modelo não é validação, é calibração — e a única que questiona a premissa dos dois manuscritos em vez de só ordená-los. B e C orbitam o mesmo ponto; E o formula como decisão acionável (trocar "Validation" no título ou escrever o parágrafo que o justifica).

**2. Maior ponto cego: E.** Trata a fraqueza como sentença, não como oportunidade. Fundir os dois papers destrói o portfólio (duas citações garantidas, a agenda dynamic-BN do paper #3 que D enxergou) e rebaixar o título a "Calibration" desvaloriza antes de tentar a correção barata: criar validação de verdade.

**3. O que TODOS perderam:** os dois maiores defeitos se anulam mutuamente — e ninguém viu. Os 7 equipamentos excluídos (a "sobrevivência enviesada" de B/C) são um conjunto out-of-sample **gratuito**: calibre o BN nos 16, prediga disponibilidade/comportamento dos 7 (ou faça holdout temporal: estime PFDs nos meses 1–9, prediga o trimestre 4). Isso transforma a objeção fatal de E em "Empirical Validation" legítima no título, responde o "que decisão o modelo mudou?" de C, e vira o diferencial que a RESS publica. Custo: dias. Ganho: o desk.

### Revisão do Olhar Externo

**1. Mais forte: E.** É a única que desce ao alicerce (PFD = 1 − conformidade estimado dos mesmos 12 meses que "validam" o modelo → calibração, não validação) **e** questiona a premissa que todos os outros aceitaram: que devem existir dois papers. B faz o mesmo diagnóstico científico, mas E o converte em decisão acionável (trocar "Validation" por "Calibration" no título, ou mudar o alvo primário).

**2. Maior ponto cego: A.** É um excelente plano de execução para acelerar rumo a um desk rejection. Matar 3 bloqueantes esta semana é inútil se B/C/E estão certos de que a circularidade da "validação" e o atrito de 30% derrubam o paper em 5 dias. A otimiza velocidade sem perguntar se a direção está certa. (D tem vício parecido: monetiza antes de consertar.)

**3. O que todos deixaram passar:** ninguém propôs a **correção concreta e barata da circularidade que os próprios dados permitem**: split temporal — calibrar PFDs nos dois primeiros trimestres, prever disponibilidade nos dois últimos (N=64 equipamento-trimestres já comporta isso). Isso transformaria a objeção fatal de B/C/E em análise nova e o título voltaria a ser honesto. E ninguém, apesar das ferramentas disponíveis, abriu de fato um artigo publicado na RESS para comparar — C recomendou, ninguém fez.

### Revisão do Executor

**1. Mais forte: E.** É a única cuja conclusão muda *o que você executa* — e vem com teste acionável de segunda-feira: tente escrever o parágrafo "o que o BN prevê além da re-descrição"; se não sair honesto, troca "Validation" por "Calibration" e o alvo vira PSEP. B faz o mesmo diagnóstico, mas E o converte em decisão binária com critério. A é o melhor complemento operacional (prazos, gatilhos), mas executa rumo a um destino que E mostra estar em aberto.

**2. Maior ponto cego: D.** "Pacote de reprodutibilidade em 1–2 dias" é inexecutável — os scripts R e os dados estão com o Cleber (a própria A mostra isso). Pior: publicar notebooks enquanto B3=0,00 e p<10⁻¹⁶ seguem sem resolução é expor o defeito com DOI versionado. D empacota ambição sobre números ainda não auditados.

**3. O que todos perderam: ninguém sequenciou as recomendações entre si.** A manda matar bloqueantes hoje (Zenodo, abstract); E manda decidir antes um-vs-dois papers e a base 16/23 vs 23. Executar A antes de E gera retrabalho: um DOI Zenodo com o dataset de 16 equipamentos *trava* a amostra contestada. Ordem correta: (1) inventário dados/scripts, (2) fork de E com o Cleber, (3) só então logística de A. Decisão antes de depósito.
