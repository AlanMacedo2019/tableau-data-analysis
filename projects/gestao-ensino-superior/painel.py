"""Gera um painel HTML independente a partir dos indicadores do pipeline."""

import argparse
import csv
from html import escape
from pathlib import Path

from pipeline import BASE, executar


def tabela(pasta, nome, campos):
    with (pasta / f"{nome}.csv").open(encoding="utf-8", newline="") as entrada:
        registros = list(csv.DictReader(entrada))
    cabecalho = "".join(f"<th scope='col'>{escape(titulo)}</th>" for _, titulo in campos)
    linhas = []
    for registro in registros:
        celulas = []
        for campo, _ in campos:
            valor = registro[campo]
            if campo.endswith("_pct"):
                valor = f"{float(valor):.2f}%".replace(".", ",") if valor else "Indisponível"
            celulas.append(f"<td>{escape(valor)}</td>")
        linhas.append("<tr>" + "".join(celulas) + "</tr>")
    return f"<table><thead><tr>{cabecalho}</tr></thead><tbody>{''.join(linhas)}</tbody></table>"


def gerar(pasta):
    ocupacao = tabela(pasta, "ocupacao", [
        ("semestre", "Semestre"), ("campus", "Campus"), ("vagas", "Vagas"),
        ("ingressantes", "Ingressantes"), ("matriculas_ativas", "Matrículas ativas"),
        ("ocupacao_pct", "Ocupação"),
    ])
    cobertura = tabela(pasta, "cobertura", [
        ("semestre", "Semestre"), ("campus", "Campus"), ("modalidade", "Auxílio"),
        ("solicitacoes", "Solicitações"), ("elegiveis", "Elegíveis"), ("atendidos", "Atendidos"),
        ("elegiveis_sem_atendimento", "Elegíveis sem atendimento"), ("cobertura_pct", "Cobertura"),
    ])
    return f"""<!doctype html>
<html lang="pt-BR">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Indicadores de gestão universitária</title>
<style>
body{{font:16px/1.55 system-ui,sans-serif;background:#eef4f5;color:#152c3a;margin:0}}
header{{background:#122733;color:white;padding:2.5rem max(1.25rem,calc((100% - 66rem)/2))}}
main{{max-width:66rem;margin:2rem auto;padding:0 1rem}}
h1{{margin:0;font-size:clamp(1.8rem,5vw,3rem)}}
section{{background:white;padding:1.25rem;margin-bottom:1.25rem;border:1px solid #c9dadd;border-radius:12px}}
.scroll{{overflow-x:auto}}
table{{border-collapse:collapse;width:100%;font-variant-numeric:tabular-nums}}
th,td{{padding:.6rem;text-align:left;border-bottom:1px solid #dbe6e7}}
th{{background:#e3f3ef;color:#15473e}}
</style>
<header>
<h1>Indicadores de gestão universitária</h1>
<p>Demonstração de portfólio com dados exclusivamente fictícios.</p>
</header>
<main>
<section><h2>Oferta e ingresso</h2>
<p>Ocupação é a razão entre o total de ingressantes e o total de vagas ofertadas no semestre e campus.</p>
<div class="scroll" tabindex="0" role="region" aria-label="Tabela de ocupação">{ocupacao}</div></section>
<section><h2>Assistência estudantil</h2>
<p>Cobertura é a proporção de elegíveis atendidos em cada modalidade. Os números são contagens por modalidade.</p>
<div class="scroll" tabindex="0" role="region" aria-label="Tabela de cobertura">{cobertura}</div></section>
</main>
</html>"""


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--entrada", type=Path, default=BASE)
    parser.add_argument("--saida", type=Path, default=Path("indicadores"))
    args = parser.parse_args()
    executar(args.entrada, args.saida)
    destino = args.saida / "painel.html"
    destino.write_text(gerar(args.saida), encoding="utf-8")
    print(destino.resolve())
