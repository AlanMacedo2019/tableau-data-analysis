# Oferta de vagas e assistência estudantil no ensino superior

Estudo demonstrativo no portfólio de Alan Macedo, inspirado na experiência com implantação de sistemas acadêmicos, BI e assistência estudantil na UnDF. Os dois campi, os registros e os números analisados são fictícios.

## Perguntas de gestão

- Em qual campus a relação entre ingressantes e vagas merece investigação?
- Em qual modalidade a cobertura dos elegíveis caiu ou a demanda sem atendimento aumentou?
- A melhora do indicador agregado esconde piora em alguma unidade?

## Método

Harmonizei as fontes pela chave semestre e campus. A base acadêmica tem uma linha por semestre, campus e curso. A assistência tem uma linha por semestre, campus e modalidade. Os indicadores são produzidos separadamente para evitar que um cruzamento de cursos e modalidades multiplique contagens. Na ocupação, uso a razão entre somas. Na assistência, mantenho a granularidade da modalidade. Denominadores iguais a zero são tratados como indisponíveis.

## Resultados do cenário fictício

| Indicador | 2024.1 | 2024.2 | Variação |
|---|---:|---:|---:|
| Ocupação total | 65/80 = 81,25% | 68/80 = 85,00% | +3,75 p.p. |
| Ocupação do Campus A | 45/50 = 90,00% | 50/50 = 100,00% | +10,00 p.p. |
| Ocupação do Campus B | 20/30 = 66,67% | 18/30 = 60,00% | −6,67 p.p. |
| Cobertura de Permanência no Campus B | 12/20 = 60,00% | 14/25 = 56,00% | −4,00 p.p. |
| Elegíveis sem Permanência no Campus B | 8 | 11 | +3 |

## Como eu usaria os indicadores

- **Oferta acadêmica.** A ocupação total melhora, mas a do Campus B cai. Antes de alterar a oferta, eu compararia candidaturas, convocações e matrículas efetivadas por turma para identificar em qual etapa houve perda.
- **Assistência estudantil.** O Campus B atende mais pessoas em Permanência no segundo semestre, mas a cobertura cai porque o número de elegíveis aumenta mais rapidamente. Eu conferiria o orçamento, a fila e a capacidade de processamento antes de propor ampliar a cobertura.
- **Limites.** Dois semestres e dois campi fictícios ilustram o método. Diagnósticos de evasão exigiriam acompanhar coortes. A cobertura por modalidade pode incluir a mesma pessoa em auxílios diferentes.

As fontes sintéticas, o pipeline e o gerador de painel estão nesta pasta. Os projetos de referência estão listados no [README](README.md).
