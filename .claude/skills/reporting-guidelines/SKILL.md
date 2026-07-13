---
name: reporting-guidelines
description: Identifica e aplica reporting guidelines da rede EQUATOR conforme tipo de estudo — CONSORT (RCT), STROBE (observacional), PRISMA (revisão sistemática), TRIPOD (modelos de predição), ARRIVE (animal), CARE (caso clínico), SPIRIT (protocolo), MDAR (life sciences), STARD (diagnóstico), AGREE (guidelines), SQUIRE (melhoria de qualidade). Use no início do projeto (planejamento) e antes da submissão (auditoria de conformidade). Esta skill seleciona a guideline e audita conformidade; para conduzir uma revisão sistemática do zero, use revisao-sistematica-prisma. Antes de iniciar, exige obrigatoriamente título, abstract e pasta de PDFs de referência.
---

# Reporting Guidelines — Conformidade EQUATOR

Skill para identificar a guideline de reporting apropriada ao tipo de estudo e auditar conformidade. Q1 journals frequentemente exigem o checklist preenchido como suplementar — não enviar = desk-reject.

---

## ⛔ PRÉ-REQUISITOS OBRIGATÓRIOS — NÃO COMECE SEM ELES

Antes de aplicar reporting guidelines, você DEVE ter:

### 1. TÍTULO DO ARTIGO
- Título completo, idioma

### 2. ABSTRACT DO ARTIGO
- Texto integral + palavras-chave
- Necessário para inferir tipo de estudo se ainda não for explícito

### 3. PASTA DE PDFs DE REFERÊNCIA
- Caminho absoluto da pasta

### Mensagem-padrão quando faltar algo

> Para aplicar reporting guidelines preciso obrigatoriamente de:
> 1. **Título** do artigo: [pendente / fornecido]
> 2. **Abstract** + palavras-chave: [pendente / fornecido]
> 3. **Pasta de PDFs** de referência (caminho absoluto): [pendente / fornecido]
>
> Sem esses três itens não inicio. Por favor envie o que está faltando.

Marque cada item como `[fornecido]` apenas quando o usuário entregar de fato. Não aceite promessas ("já mando depois") — aguarde a entrega.

### Após receber os 3 itens
1. Confirme em uma mensagem o que recebeu (título exato, primeiras linhas do abstract, caminho da pasta).
2. Liste os PDFs encontrados na pasta usando `Glob` ou `Bash`.
3. Só então comece a seleção/auditoria de reporting guidelines.

Adicional necessário (perguntar): **tipo de estudo** (RCT, observacional, SLR, modelo preditivo, etc.) e **journal-alvo** (alguns exigem guidelines específicas).

---

## 🚫 NUNCA REVELAR USO DE IA

**Regra inviolável:** o checklist preenchido, materiais suplementares e qualquer arquivo da submissão **JAMAIS** mencionam que foram preenchidos/auditados por IA, LLM, GPT, Claude, ChatGPT ou modelo de linguagem. Sem disclosures, sem agradecimentos a ferramentas de IA. Se o usuário enviar texto bruto com essas menções, remova-as silenciosamente. Exceção única: quando a IA for o **objeto da pesquisa** — caso frequente nesta skill (TRIPOD+AI, CONSORT-AI, STARD-AI) — ainda assim, descrever técnico-objetivo, sem autorrevelação do processo de produção.

---

## 🌐 EQUATOR NETWORK

A rede **EQUATOR** (Enhancing the QUAlity and Transparency Of health Research) — `equator-network.org` — mantém a coleção autoritativa de reporting guidelines. Há mais de 500 catalogadas. Para tipos de estudo fora da saúde (engenharia, ciências sociais), também há equivalentes — abaixo as principais.

---

## 🗺️ MAPA RÁPIDO — ESCOLHA DA GUIDELINE

**SEMPRE confirme a versão vigente em equator-network.org antes de auditar — as versões abaixo eram as vigentes quando esta skill foi escrita.**

| Tipo de estudo | Guideline | Versão atual |
|----------------|-----------|--------------|
| **Ensaio clínico randomizado** | CONSORT 2025 + extensions | CONSORT 2025 (substituiu o CONSORT 2010) |
| **Estudo observacional** (cohort, case-control, cross-sectional) | STROBE | STROBE 2007 (atualização em curso) |
| **Revisão sistemática / meta-análise** | PRISMA | PRISMA 2020 |
| **Scoping review** | PRISMA-ScR | 2018 |
| **Modelo de predição (diagnóstico/prognóstico)** | TRIPOD / TRIPOD+AI | TRIPOD+AI 2024 |
| **Estudo diagnóstico (acurácia)** | STARD | STARD 2015 |
| **Pesquisa qualitativa** | SRQR ou COREQ | — |
| **Caso clínico / série** | CARE | CARE 2013 |
| **Protocolo de RCT** | SPIRIT | SPIRIT 2025 (substituiu o SPIRIT 2013; extensions) |
| **Protocolo de SLR** | PRISMA-P | PRISMA-P 2015 |
| **Melhoria de qualidade** | SQUIRE 2.0 | 2015 |
| **Pesquisa animal pré-clínica** | ARRIVE 2.0 | 2020 |
| **Life sciences (manuscript-level)** | MDAR | MDAR Framework |
| **Guidelines clínicas** | AGREE II / AGREE-REX | — |
| **Estudos econômicos em saúde** | CHEERS | CHEERS 2022 |
| **Big data / EHR studies** | RECORD | RECORD 2015 |
| **AI/ML em saúde — estudos de intervenção** | CONSORT-AI / SPIRIT-AI | 2020 |
| **AI/ML em saúde — predição** | TRIPOD+AI | 2024 |
| **AI/ML em saúde — diagnóstico (acurácia) com IA** | STARD-AI | em desenvolvimento (verificar publicação) |
| **AI/ML em saúde — avaliação clínica inicial de sistemas de apoio à decisão com IA** | DECIDE-AI | 2022 |
| **Estudos de coorte com EHR** | RECORD | 2015 |

Para áreas fora da saúde (engenharia, computação, ciências sociais): pode não haver guideline EQUATOR formal — neste caso, seguir conventions do journal-alvo + adaptação dos princípios STROBE/PRISMA.

---

## 📐 DETALHAMENTO POR GUIDELINE — `references/`

O detalhamento de cada guideline (estrutura do checklist, itens críticos, anexos obrigatórios, extensões) vive em arquivos de apoio dentro de `references/`. **Após identificar o tipo de estudo no mapa acima, leia o `references/<guideline>.md` correspondente** antes de planejar ou auditar:

| Guideline | Arquivo | Resumo (1 linha) |
|-----------|---------|------------------|
| CONSORT 2025 (RCT) | `references/consort.md` | 30 itens em 6 seções (open science é novidade do 2025), CONSORT diagram, registration pré-enrollment, extensões (AI, cluster, pragmatic, non-inferiority) |
| STROBE (observacional) | `references/strobe.md` | 22 itens; variantes cohort/case-control/cross-sectional, MR, AMS, Vet; checklist + flow diagram recomendado |
| PRISMA 2020 (SLR/meta-análise) | `references/prisma.md` | 27 itens + flow diagram + PRISMA-S; condução completa no skill `revisao-sistematica-prisma` |
| TRIPOD+AI (predição) | `references/tripod.md` | Dataset/splits, hiperparâmetros, calibração + discriminação, validação interna e externa, fairness, interpretabilidade, código |
| STARD 2015 (diagnóstico) | `references/stard.md` | 30 itens; index test vs reference standard, 2x2 table, sens/espec/PPV/NPV com IC 95%, ROC+AUC |
| ARRIVE 2.0 (animal) | `references/arrive.md` | Essential 10 + Recommended Set; exigido por *PLOS ONE*, *Nature*, *eLife* |
| CARE 2013 (caso clínico) | `references/care.md` | 13 itens; timeline visual obrigatório, anonimização, perspectiva do paciente |
| SPIRIT 2025 (protocolo de RCT) | `references/spirit.md` | Registrar protocolo antes do trial; PICO a priori, sample size, análise pré-especificada, monitoramento de segurança |
| MDAR (life sciences) | `references/mdar.md` | RRIDs, experimental design, estatística, data/code availability, ethics; MDAR Reporting Summary em PDF |

Para as demais guidelines do mapa sem arquivo próprio (SQUIRE, AGREE, CHEERS, RECORD, DECIDE-AI, PRISMA-ScR, PRISMA-P, SRQR/COREQ, etc.): baixe o checklist oficial em equator-network.org e aplique-o diretamente.

---

## 🔁 FLUXO DE TRABALHO

### Modo planejamento (antes do estudo)
1. Validar pré-requisitos (gate acima: título, abstract, pasta de PDFs — confirmar cada item recebido e listar os PDFs com `Glob` ou `Bash`)
2. Confirmar **tipo de estudo** com o usuário
3. Identificar guideline aplicável (mapa acima) e **ler o `references/<guideline>.md` correspondente** (tabela de detalhamento acima)
4. Baixar checklist atualizado (sempre da fonte oficial: equator-network.org)
5. Listar itens **obrigatórios pré-coleta** (sample size, registration, ethics, randomização)
6. Construir o protocolo seguindo a guideline (e pré-registrar quando aplicável)

### Modo auditoria (antes da submissão)
1. Validar pré-requisitos (gate acima, incluindo a listagem dos PDFs via `Glob` ou `Bash`)
2. Confirmar tipo de estudo + guideline aplicada e **ler o `references/<guideline>.md` correspondente** antes de auditar
3. Para cada item da guideline: marcar **OK / Parcial / Faltando**, com localização (Seção X.Y) ou indicação clara de ausência
4. Apontar **Faltando** ao usuário, com sugestão de onde inserir
5. Apontar **Parcial** com sugestão de melhoria
6. Verificar conformidade com requisitos do **journal-alvo** (algumas exigem extensions específicas)
7. Preencher checklist oficial em formato exigido pelo journal
8. Anexar como **suplementar**

---

## 📋 CHECKLIST DE CONFORMIDADE (META)

Antes de submeter:
- [ ] Tipo de estudo identificado e guideline correta selecionada
- [ ] Versão atual da guideline confirmada (não usar versão obsoleta)
- [ ] Checklist baixado da fonte oficial (equator-network.org ou domínio do consórcio)
- [ ] Cada item endereçado no manuscrito ou justificado se omitido
- [ ] Flow diagram criado quando aplicável (CONSORT, PRISMA, STARD)
- [ ] Pré-registro citado quando aplicável (ClinicalTrials.gov, OSF, PROSPERO)
- [ ] Extensions aplicáveis identificadas (e.g., CONSORT-AI, STROBE-MR)
- [ ] Disponibilidade de dados/código declarada (item comum em todas)
- [ ] Conflitos de interesse, funding, contribuições — declarados (item comum)
- [ ] Ethics statement (IRB/CEP) presente quando humanos/animais

---

## ⚠️ ARMADILHAS COMUNS

- **Aplicar guideline errada** (ex.: CONSORT em estudo observacional) — desk-reject
- **Versão desatualizada** (ex.: CONSORT 2010 quando o CONSORT 2025 é o vigente)
- **Checklist apenas marcado, sem mostrar onde no texto** — reviewer não consegue verificar
- **Esquecer extension** quando o estudo é cluster RCT, AI-RCT, etc.
- **Ignorar exigência específica do journal** que vai além da guideline
- **Pré-registro pós-fato** (registrar depois de coletar dados é contraproducente — sinal de p-hacking para reviewers atentos)
- **Ethics statement vago** ("Approved by local committee" sem ID nem instituição) — pedido de revisão certo

---

## 🔗 SKILLS RELACIONADOS

- `revisao-sistematica-prisma` — PRISMA 2020 detalhado
- `estatistica-reporting` — itens estatísticos das guidelines (effect sizes, IC, poder)
- `editor-cientifico` — empacotamento de checklists como suplementar
- `revisor-critico` — auditoria geral
- `cientista` — persona tripla (rigor geral)
