# Conselho de IA — "O manuscrito RESS está pronto para submeter?" (2026-07-13)

Sessão do `llm-council` sobre a decisão de submeter o `artigo_RESS/main.tex` à
Reliability Engineering & System Safety (Elsevier, Q1). 5 conselheiros
independentes → revisão por pares anonimizada → síntese do presidente.
Run: wf_d85dcf37-b00.

## Veredito do presidente (síntese)

**NÃO submeter hoje. Unânime.** Os cinco convergiram por caminhos independentes.

- **Placeholders são bloqueadores duros**, não cosméticos (Editorial Manager barra
  DOI/ética; editor desk-rejeita no 1º clique). — *já corrigido: removidos todos.*
- **O CSV que não reproduz nenhum número do artigo é RISCO DE INTEGRIDADE**, não
  pendência editorial (4 de 5 conselheiros, independentes): base 23 (JQME) vs 16
  (RESS); F=47,83 vs 48,21; 93,81 vs 93,40; cinco médias não fecham o modelo misto.
- **A prontidão é *downstream* do Cleber**: anuência de coautoria, nº de ética,
  verba, base de 16 bruta e painel mensal — todos são dele.
- **Produto incompatível com o alvo**: virou "estudo de caso honesto"; a RESS compra
  "método validado".

**Recomendação: SEGURAR** (não submeter, não pivotar ainda) numa sequência forçada:
1. Verificar qual base regenera os números-manchete (100% do Heitor, antes de tudo).
2. UM email binário ao Cleber (anuência + ética + 682/685 + justificativa 23→16 +
   "o painel mensal vem, sim/não, em quanto tempo?").
3. Prazo-gatilho (~6 semanas) com o rascunho 100% pronto atrás.
4. Painel vem → RESS com validação preditiva de volta ao título. Não vem → PSEP +
   retitular (tirar "Quantitative Modelling" da manchete).

**Primeira coisa a fazer:** pegar os dados brutos e verificar se F=48,21 / disp.
93,40% / ROI 682% / as cinco médias do modelo misto REALMENTE se regeneram a partir
da base de 16 itens. Todos assumiram 16=certo, 23=errado; ninguém verificou. Se a
base de 16 não regenera → não é bug de dados, é problema de integridade no artigo.

## Pontos cegos que só a revisão por pares pegou

- **Ninguém verificou qual base é canônica** (Olhar Externo + Executor).
- **O "porquê 23→16" é metodológico** (critério de exclusão / viés de seleção), não
  encanamento (Cético).
- **Os dois artigos publicarão números diferentes para sempre** (685%/23 no JQME vs
  682%/16 no RESS) — flag de integridade cross-paper que disclosure não apaga.
- **n=16 pode não sustentar um paper na RESS mesmo com holdout** (Primeiros Princípios).
- **Salami/dupla publicação: a ordem de submissão importa** (Olhar Externo).
- Movimentos gratuitos não propostos: *pre-submission inquiry* ao editor; painel
  mensal habilita BN *dinâmica* (contribuição nova, maior que "validado").

---

## Respostas dos conselheiros (íntegra)

### O Cético
Não. O perigo não é a validação; é o que tratam como "detalhe editorial". Falha
fatal: os CSVs públicos são da base de 23 e não reproduzem um único número do artigo
(F 47,83 vs 48,21; 93,81 vs 93,40; cinco médias que não fecham o modelo misto de 64
obs). Em Q1 de reliability, dados públicos que contradizem o texto não geram
desk-reject — geram suspeita de integridade: isca de retratação com seu nome nela.
Segundo: sem anuência formal do Cleber (o PDF listava só ele), submeter obra e dado
de terceiro é violação de autoria — A é impossível hoje. Terceiro: os 2 travados
(#1, #7) são a contribuição; os 8 "corrigidos" eram redação. Quarto: a "revisão
simulada" que aprovou hoje é o réu julgando a própria defesa. Todo bloqueador
depende do Cleber — exija os 16 itens brutos e o consentimento por escrito.

### O Pensador de Primeiros Princípios
Pergunta errada. "Pronto?" pressupõe que a submissão é sua para decidir hoje — não
é. (1) Cleber é autor líder e dono dos dados, e a anuência está pendente; os dados
que travam #1/#7 são dele. (2) O CSV que não bate é bloqueador de INTEGRIDADE, não
editorial. (3) Consertaram o gargalo errado: virou "estudo de caso", mas a RESS
compra "método validado" — mismatch de produto. A prontidão é downstream de uma
decisão do Cleber: faça UMA pergunta binária — "o painel mensal vem, sim/não, em
quanto tempo?". Vem → B. Não vem → case study → alvo errado → PSEP.

### O Expansionista
Estão discutindo qual versão do mesmo artigo pequeno submeter. O prêmio escondido é
o painel mensal: não é bloqueador, é a chave que multiplica por 5 o teto. Com o
holdout, deixa de ser "case study" (cita 30x, morre) e vira método validado em RESS
(IF~11), template por uma década. Opção B, por ambição. Enquanto espera: (1)
construa o pipeline versionado da base de 16 (ativo, vira data descriptor); (2)
prazo-gatilho no Cleber com rascunho pronto; (3) posicione os dois artigos como
programa coordenado. Submeter hoje trava o teto.

### O Olhar Externo
Leio como o editor leria. Fatal: os dados publicados não reproduzem NENHUM número
(CSV 23, artigo 16). O revisor pensa "os dados não sustentam o paper". Segundo: o
título promete o que o corpo retira — "Quantitative Modelling" vs o corpo admitindo
que o produto de PFDs é pior caso e a invariância da BN é artefato. Bait-and-switch;
tirem "Quantitative Modelling" da manchete. Terceiro: placeholders literais gritam
"submeteram sem terminar". E o PDF listava só o Cleber. NÃO está pronto; reconcilie
os números e retitule antes de discutir timing/alvo.

### O Executor
Não hoje — por coisas que travam o botão de submit. Não se sobe manuscrito com DOI
"[10.xxxx]" e ética "[TO BE COMPLETED]": o Editorial Manager barra. Passo 1
(bloqueador legal): anuência formal do Cleber — um email. Passo 2 (mesmo email): nº
de ética, 682 vs 685, painel mensal. A e B dependem do mesmo email. Passo 3 (no seu
colo): o pipeline versionado da base de 16 — hoje você não regenera seus próprios
números. Passo 4: declaração de IA (5 min). Dispare o email e o pipeline hoje; o
alvo se resolve na resposta do Cleber.

## Revisões por pares (resumo)

- **Mais forte:** empate — 2× "C" (Primeiros Princípios/Executor: dissolve o binário
  A-vs-B; a resposta do Cleber decide o alvo), 2× "B" (Cético/Olhar Externo:
  reconciliar e mirar o artigo validado), 1× "A" (Expansionista).
- **Maior ponto cego:** unânime em "A" — romantiza o teto do painel enquanto a
  fundação (dados públicos + anuência) está rachada.
- **O que todos perderam:** ninguém *verificou* qual base é a verdade (16 vs 23);
  o "porquê 23→16"; os dois artigos com números divergentes permanentes.
