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

## Assistência estudantil da UnDF em dados públicos

O [CSV de oferta pública](assistencia_undf_oferta_publica.csv) transcreve o Quadro 1 do [Edital UnDF nº 07/2025](https://universidade.df.gov.br/documents/9295213/40036598/Versao_LeituraEdital2025-1.pdf) para o ciclo 2025/2026. A unidade é vaga por modalidade, e o valor mensal nominal é armazenado em centavos.

| Modalidade | Vagas ofertadas | Valor mensal anunciado |
|---|---:|---:|
| Permanência | 310 | R$ 660 |
| Saúde mental | 80 | R$ 450 |
| Transporte | 60 | R$ 400 |
| Creche | 15 | R$ 485 |
| **Total** | **465** | — |

O [relatório do SAG da SEEC](https://www.economia.df.gov.br/documents/d/seec/principais-realizacoes-sag-4-bimestre-2025-1-pdf) registra que a oferta passou de **333 para 465 vagas** entre os editais 2024/2025 e 2025/2026, aumento de **132 vagas (39,6%)**. A [Agência Brasília](https://www.agenciabrasilia.df.gov.br/w/publicado-novo-edital-de-auxilios-estudantis-da-undf-1) informou **254 estudantes inicialmente contemplados** no edital anterior. Esse número descreve o alcance inicial em pessoas, enquanto 333 representa vagas de auxílio. Como benefícios podem ser acumulados, a divisão entre os dois números não mede cobertura nem ocupação.

As fontes consultadas não informam contagens comparáveis de elegíveis e atendidos por campus e modalidade. Por isso, a cobertura e a demanda sem atendimento nos CSVs e no painel demonstrativos continuam identificadas como simuladas. O CSV público é uma base complementar e não alimenta esses cálculos.
