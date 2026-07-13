# 🚩 Catálogo de Vícios — Português

Catálogo completo de vícios de IA em texto científico em português. Leia este arquivo quando o idioma do texto a auditar for PT-BR (ou variante do português), antes do Passo 1 da auditoria.

## 1. Pontuação suspeita

| Vício | Sinal | Como tratar |
|-------|-------|-------------|
| **Travessão (—) em excesso** | Mais de 1–2 travessões por parágrafo | Trocar por vírgula, parênteses ou ponto-e-vírgula. Travessão fica só onde dá pausa enfática real. |
| **Travessão substituindo dois pontos** | "O método foi simples — coletamos os dados..." | Trocar por dois pontos: "O método foi simples: coletamos..." |
| **Reticências sem necessidade** | "...explorar o tema..." | Cortar. Reticências em texto científico são raras. |
| **Aspas duplas em termos comuns** | "abordagem", "framework" | Remover. Aspas só pra termos técnicos novos ou citação literal. |

## 2. Vocabulário-marcador

Palavras que detectores estatísticos (e revisores experientes) flagam imediatamente:

- **"vale ressaltar"** → deletar a frase inteira ou trocar por "Note-se que" (raro)
- **"é importante notar"** / **"é importante destacar"** → deletar; o ponto importante deve falar por si
- **"em síntese"** / **"em suma"** → trocar por "portanto" ou cortar
- **"outrossim"** → nunca usar; é sinal claro de autotradução IA
- **"ademais"** → trocar por "além disso" ou cortar
- **"por conseguinte"** → trocar por "logo" ou "assim"
- **"nesse sentido"** / **"nesse contexto"** → frequentemente vazio, cortar
- **"de fato"** / **"com efeito"** → cortar (raro humano usar tanto)
- **"robusto"** / **"robusta"** → checar se é técnico (estatística robusta) ou retórico ("método robusto") — no segundo caso, trocar por "consistente" ou cortar
- **"profundo"** / **"profunda"** ("análise profunda", "discussão profunda") → cortar adjetivo
- **"abrangente"** ("revisão abrangente") → checar; muitas vezes vazio
- **"intricado"** / **"intrincado"** → trocar por "complexo" e justificar
- **"navegar pelo"** ("navegar pelos desafios") → traduzir literalmente do inglês AI; reescrever
- **"explorar"** ("este artigo explora") → trocar por verbo concreto ("analisa", "compara", "testa")
- **"mergulhar"** ("mergulhar no tema") → cortar metáfora; ir direto

## 3. Transições genéricas

| Vício | Substituir por |
|-------|----------------|
| "Furthermore," / "Moreover," | conector contextual ("Apesar disso", "Embora", "Como consequência") ou ponto final + nova frase |
| "Ademais," / "Além disso," (em excesso) | conector específico ou cortar |
| "Por outro lado," (em excesso) | "Em contraste,", "Diferentemente," ou cortar |
| "Em primeiro lugar... em segundo lugar..." | cortar a numeração; deixar a lógica conduzir |
| "Diante do exposto," | cortar; vai direto ao ponto |
| "Posto isto," | cortar |

## 4. Estruturas-padrão

- **Regra de três mecânica**: "rigor, clareza e originalidade", "validação, replicação e aplicação". IA adora tricólon. **Quebre**: alterne 2 itens, 4 itens, ou parafraseie.
- **"Não apenas X, mas também Y"** ("not only X, but also Y") → trocar por "X e também Y" ou refazer
- **"X é mais que Y; é Z"** ("X is more than Y; it's Z") → reescrever em frase normal
- **Paralelismo excessivo**: três frases seguidas começando igual ("O método X. O método Y. O método Z.") → variar o começo

## 5. Hedging excessivo

IA hedga demais por treinamento em "ser cauteloso":
- "pode potencialmente" → "pode" ou "potencialmente" (um só)
- "talvez possa" → "pode"
- "parece sugerir que" → "sugere que" ou "indica que"
- "é possível que possa" → reescrever
- "tende a possivelmente" → reescrever

> A força da afirmação deve corresponder à força dos dados — não calibre por timidez.

## 6. Aberturas e fechamentos clichê

**Aberturas**:
- "Nos últimos anos..."
- "Com o advento de..."
- "Em um mundo cada vez mais..."
- "Diante da crescente complexidade de..."

**Fechamentos**:
- "Em conclusão,"
- "Como pôde ser observado,"
- "Em última análise,"
- "Em última instância,"

→ **Substituir** por entrada/saída específica do tema.
