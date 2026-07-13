# Risco de Viés e Bases de Dados

Arquivo de apoio do skill `revisao-sistematica-prisma`. Leia este arquivo ao escolher as bases de dados (Etapa 3) e ao avaliar risco de viés (Etapa 7).

## Ferramentas de avaliação de risco de viés por tipo de estudo

Use a ferramenta apropriada ao tipo de estudo:

| Tipo de estudo | Ferramenta |
|----------------|-----------|
| RCT | **RoB 2** (Cochrane, 2019) |
| Observacional não-randomizado de intervenção | **ROBINS-I** |
| Observacional de exposição | **ROBINS-E** |
| Estudos diagnósticos | **QUADAS-2** |
| Estudos de prognóstico | **QUIPS** |
| Modelos de predição | **PROBAST** |
| Reviews já existentes | **AMSTAR-2** ou **ROBIS** |
| Qualitativos | **CASP**, **JBI** |
| Mistos | **MMAT** |

Reportar avaliação por estudo + visão agregada (traffic-light plot via `robvis` em R).

## Bases de dados por área (mínimo 3, ideal 4–6)

- **Saúde:** PubMed/MEDLINE, Embase, Cochrane CENTRAL, CINAHL, PsycINFO, Web of Science, Scopus
- **Engenharia:** Scopus, Web of Science, IEEE Xplore, ACM Digital Library, Engineering Village (Compendex), ScienceDirect
- **Ciências Sociais:** Scopus, Web of Science, PsycINFO, Sociological Abstracts, ERIC, Business Source
- **Multidisciplinar:** Google Scholar (sempre como complemento, nunca como única fonte)
- **Cinza:** OpenGrey (descontinuado, alternativas: BASE, CORE, ProQuest Dissertations)
