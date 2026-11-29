"""Confere e consolida a oferta pública de auxílios da UnDF."""
import csv
from html import escape


def ler_csv(pasta, nome):
    with (pasta / nome).open(encoding="utf-8-sig", newline="") as arquivo:
        return list(csv.DictReader(arquivo))


def numero_br(valor, casas=1):
    return f"{valor:.{casas}f}".replace(".", ",")


def gerar_oferta_publica(pasta):
    historico = ler_csv(pasta, "oferta_publica_historico.csv")
    modalidades = ler_csv(pasta, "assistencia_undf_oferta_publica.csv")
    ciclos = [r["ciclo"] for r in historico]
    if len(ciclos) != 2 or ciclos != sorted(set(ciclos)):
        raise ValueError("Informe dois ciclos históricos distintos em ordem.")
    anterior, atual = [int(r["vagas_ofertadas"]) for r in historico]
    vagas = [int(r["vagas_ofertadas"]) for r in modalidades]
    nomes = [r["modalidade"] for r in modalidades]
    fontes = {r["fonte"] for r in modalidades}
    if (anterior <= 0 or atual <= 0 or not vagas or min(vagas) < 0
            or sum(vagas) != atual or len(nomes) != len(set(nomes))
            or len(fontes) != 1 or any(r["ciclo"] != ciclos[-1] for r in modalidades)):
        raise ValueError("Oferta por modalidade diverge do ciclo ou do total publicado.")
    ganho = atual - anterior
    variacao = 100 * ganho / anterior
    barras = []
    for registro, quantidade in zip(modalidades, vagas):
        mensal = int(registro["valor_mensal_centavos"])
        if mensal <= 0:
            raise ValueError("Valor mensal precisa ser positivo.")
        moeda = f"R$ {numero_br(mensal / 100, 2)}"
        tamanho = 100 * quantidade / max(vagas)
        barras.append(
            f'<li><div class="row"><strong>{escape(registro["modalidade"])}</strong>'
            f'<span>{quantidade} vagas · {moeda}/mês</span></div>'
            f'<div class="track" aria-hidden="true"><i style="width:{tamanho:.2f}%"></i></div></li>'
        )
    edital = escape(fontes.pop(), quote=True)
    sag = escape(historico[-1]["fonte"], quote=True)
    return f"""
<section class="oficial" aria-labelledby="oficial">
<p class="label">DADOS PÚBLICOS · OFERTA POR EDITAL</p>
<h2 id="oficial">Assistência estudantil na UnDF</h2>
<div class="metrics">
<div><strong>{anterior} → {atual}</strong><span>Vagas ofertadas · {ciclos[0]} → {ciclos[1]}</span></div>
<div><strong>{ganho:+d}</strong><span>Vagas ofertadas</span></div>
<div><strong>{numero_br(variacao)}%</strong><span>Variação no período</span></div>
</div>
<h3>Distribuição das {atual} vagas no ciclo {ciclos[-1]}</h3>
<ul class="bars">{''.join(barras)}</ul>
<p><strong>Leitura para a gestão.</strong> A oferta ampliada ajuda a planejar capacidade e orçamento.
Para medir cobertura, faltam contagens comparáveis de elegíveis e atendidos.</p>
<p class="sources">Fontes: <a href="{edital}">Edital UnDF nº 07/2025, Quadro 1</a>
 · <a href="{sag}">Relatório do SAG da SEEC</a>.</p>
</section>
"""
