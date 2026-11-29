# Ensino superior no DF | Base para Tableau

A série de 2016 a 2024 usa o recorte do DF dos [agregados publicados pelo Observatório Nacional da Educação Superior](https://github.com/esidiao/observatorio-educacao-superior/blob/main/data/series/ufs.json), derivados do [Censo da Educação Superior do Inep](https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/microdados/censo-da-educacao-superior). O blob consultado foi `e6691758a58a4d0967b4547aca22fc1d08b6cad6`. A extração seleciona os nove registros do DF e confere se as contagens são inteiras e não negativas.

**[CSV pronto para o Tableau](ensino_superior_df_2016_2024.csv)**

## Perguntas e gráficos

| Pergunta | Visual | Campos |
|---|---|---|
| Como mudou o volume de matrículas por modalidade? | Linhas por ano, com um traço para presencial e outro para EAD por polo | ano, matriculas_presencial, matriculas_ead_por_polo |
| O volume presencial voltou a crescer após 2023? | Comparação 2023 × 2024 com variação por indicador | ano, matriculas_presencial, ingressantes_presencial, concluintes_presencial |
| Como evoluíram ingresso e conclusão presenciais? | Dois painéis de série com a mesma faixa de anos | ano, ingressantes_presencial, concluintes_presencial |

## Leituras para abrir o painel

- De 2016 a 2024, as matrículas presenciais passaram de 185.114 para 135.051 (−27,0%). As matrículas EAD contadas pelos polos do DF passaram de 36.098 para 113.282.
- De 2023 a 2024, as matrículas presenciais subiram de 132.502 para 135.051 (+1,9%). Os ingressantes presenciais passaram de 44.630 para 46.729 (+4,7%). Já os concluintes presenciais caíram de 22.543 para 20.290 (−10,0%).

## Limites de interpretação

A série é territorial e não representa indicadores da UnDF. A contagem de EAD se refere aos polos do DF. Ingressantes e concluintes do mesmo ano podem pertencer a gerações diferentes. Taxas de desistência e de conclusão por coorte exigem a [base de Indicadores de Trajetória do Inep](https://www.gov.br/inep/pt-br/acesso-a-informacao/dados-abertos/indicadores-educacionais/indicadores-de-trajetoria-da-educacao-superior). Assistência estudantil da UnDF é um recorte institucional separado, documentado no [estudo de oferta de auxílios](ESTUDO.md#assistência-estudantil-da-undf-em-dados-públicos).
