# Assistência estudantil na UnDF | Engenharia de Dados

**333 → 465 vagas ofertadas (+39,6%)** entre os editais 2024/2025 e 2025/2026. O painel abre com a oferta pública por modalidade e, em uma seção identificada, apresenta uma simulação por campus.

**[Leia a análise e as fontes oficiais](ESTUDO.md#assistência-estudantil-da-undf-em-dados-públicos)** · [Painel HTML para baixar e abrir localmente](indicadores/painel.html)

O [módulo de oferta pública](oferta_publica.py) recalcula a comparação a partir dos [totais por edital](oferta_publica_historico.csv) e concilia as quatro modalidades com as 465 vagas do edital de 2025/2026. Execute `python painel.py` para reproduzir o painel.

Projeto de portfólio inspirado na atuação de Alan Macedo na UnDF com implantação de sistemas acadêmicos, BI e assistência estudantil. **Todos os CSVs e resultados são fictícios.** Os indicadores ilustram perguntas de gestão. A implementação e os números desta demonstração não são registros históricos da UnDF.

## Leia o estudo

- [Estudo completo: método, resultados e decisões de gestão](ESTUDO.md)
- [Código do pipeline](pipeline.py) e [gerador do painel](painel.py)
- Resultados reproduzidos: [ocupação](indicadores/ocupacao.csv) e [cobertura](indicadores/cobertura.csv)

Para abrir o painel no navegador, execute `py .\\painel.py` no Windows ou `python3 painel.py` em Linux/macOS e abra `indicadores/painel.html`.

## Perguntas que os dados ajudam a responder

| Pipeline | Granularidade da entrada | Indicador e uso |
|---|---|---|
| Oferta e ingresso | Semestre × campus × curso | Ingressantes ÷ vagas ofertadas, ponderado pelo volume de vagas. Ajuda a investigar cursos com baixa ocupação. Matrículas ativas são exibidas à parte. |
| Assistência estudantil | Semestre × campus × modalidade | Atendidos ÷ elegíveis e elegíveis sem atendimento. Ajuda a dimensionar a demanda de cada modalidade. A mesma pessoa pode aparecer em mais de uma modalidade. |

No cenário fictício, a ocupação do Campus B cai de 66,67% para 60% entre os semestres. Isso sinaliza onde investigar procura, convocação e matrícula. Na modalidade Permanência do mesmo campus, 14 de 25 elegíveis são atendidos no segundo semestre. Os 11 restantes ajudam a dimensionar a fila fictícia.

## Executar

Requer Python 3 com SQLite, sem pacotes adicionais. Entre nesta pasta e execute:

```powershell
py .\pipeline.py
```

Em Linux/macOS, use `python3 pipeline.py`. Importe `indicadores/ocupacao.csv` e `indicadores/cobertura.csv` no Tableau ou Power BI.

A rotina lê as duas fontes, valida cabeçalhos, unicidade e coerência das contagens, carrega as tabelas em SQLite e publica os agregados por consulta SQL. Os dois arquivos de saída são preparados antes da substituição. Divisores iguais a zero geram valores vazios. O exemplo não calcula evasão, que exigiria uma coorte acompanhada no tempo.

## Referências de arquitetura

- [brmunipanel](https://github.com/lucasguesse/brmunipanel): harmonização de bases com chaves estáveis.
- [educabR](https://github.com/SidneyBissoli/educabR): referência de acesso e padronização de dados educacionais.
- [Desafio de Engenharia de Dados Cloud](https://github.com/andersonesanto/igti-edc-desafio-final): separação entre entrada, tratamento e consumo.
- [edulearn](https://github.com/roxacarv/edulearn): análise de acessibilidade ao ensino superior.
- [Dados sobre Nível Superior](https://github.com/igorSilCar/dados-nivel-superior): exploração da oferta de cursos e vagas.

A implementação é independente e usa entradas agregadas sintéticas, Python e SQLite.

## Dados públicos da UnDF

Veja [a análise de oferta pública de auxílios no estudo](ESTUDO.md#assistência-estudantil-da-undf-em-dados-públicos) e o [CSV do Edital nº 07/2025](assistencia_undf_oferta_publica.csv). Essa base de vagas é complementar ao painel com dados simulados.
