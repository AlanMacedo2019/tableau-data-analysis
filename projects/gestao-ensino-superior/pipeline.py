"""Gera indicadores de gestão universitária a partir de dados agregados fictícios."""
import argparse
import csv
import re
import sqlite3
from pathlib import Path
from tempfile import TemporaryDirectory

BASE = Path(__file__).resolve().parent
ESQUEMAS = {
    "academico": (
        "semestre campus curso vagas ingressantes matriculas_ativas",
        "ingressantes <= vagas AND ingressantes <= matriculas_ativas",
    ),
    "assistencia": (
        "semestre campus modalidade solicitacoes elegiveis atendidos",
        "atendidos <= elegiveis AND elegiveis <= solicitacoes",
    ),
}
CONSULTAS = {
    "ocupacao": """
        SELECT semestre, campus, SUM(vagas) AS vagas, SUM(ingressantes) AS ingressantes,
               SUM(matriculas_ativas) AS matriculas_ativas,
               ROUND(100.0 * SUM(ingressantes) / NULLIF(SUM(vagas), 0), 2) AS ocupacao_pct
        FROM academico GROUP BY semestre, campus ORDER BY semestre, campus
    """,
    "cobertura": """
        SELECT semestre, campus, modalidade, solicitacoes, elegiveis, atendidos,
               elegiveis - atendidos AS elegiveis_sem_atendimento,
               ROUND(100.0 * atendidos / NULLIF(elegiveis, 0), 2) AS cobertura_pct
        FROM assistencia ORDER BY semestre, campus, modalidade
    """,
}


def carregar(db, pasta):
    for tabela, (campos, regra) in ESQUEMAS.items():
        colunas = campos.split()
        ids, numeros = colunas[:3], colunas[3:]
        definicoes = [f"{c} TEXT NOT NULL" for c in ids]
        definicoes += [f"{c} INTEGER NOT NULL CHECK ({c} >= 0)" for c in numeros]
        definicoes += [f"PRIMARY KEY ({', '.join(ids)})", f"CHECK ({regra})"]
        db.execute(f"CREATE TABLE {tabela} ({', '.join(definicoes)})")
        arquivo = pasta / f"{tabela}.csv"
        with arquivo.open(encoding="utf-8-sig", newline="") as entrada:
            leitor = csv.DictReader(entrada)
            if leitor.fieldnames != colunas:
                raise ValueError(f"{arquivo.name}: cabeçalho diferente do contrato")
            for linha in leitor:
                try:
                    if None in linha or any(v is None for v in linha.values()):
                        raise ValueError("quantidade incorreta de colunas")
                    chaves = [linha[c].strip() for c in ids]
                    if not all(chaves) or not re.fullmatch(r"[0-9]{4}\.[12]", chaves[0]):
                        raise ValueError("semestre ou chave inválida")
                    valores = [int(linha[c]) for c in numeros]
                    db.execute(f"INSERT INTO {tabela} VALUES (?, ?, ?, ?, ?, ?)", chaves + valores)
                except (ValueError, sqlite3.Error) as erro:
                    raise ValueError(f"{arquivo.name}:{leitor.line_num}: {erro}") from erro
            if leitor.line_num < 2:
                raise ValueError(f"{arquivo.name}: fonte sem registros")


def executar(entrada, destino):
    with sqlite3.connect(":memory:") as db:
        carregar(db, entrada)
        destino.mkdir(parents=True, exist_ok=True)
        with TemporaryDirectory(dir=destino) as temporario:
            for nome, consulta in CONSULTAS.items():
                resultado = db.execute(consulta)
                with (Path(temporario) / f"{nome}.csv").open("w", encoding="utf-8", newline="") as saida:
                    writer = csv.writer(saida)
                    writer.writerow([coluna[0] for coluna in resultado.description])
                    writer.writerows(resultado)
            for arquivo in Path(temporario).iterdir():
                arquivo.replace(destino / arquivo.name)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--entrada", type=Path, default=BASE)
    parser.add_argument("--saida", type=Path, default=Path("indicadores"))
    args = parser.parse_args()
    try:
        executar(args.entrada, args.saida)
    except (OSError, ValueError) as erro:
        parser.exit(1, f"{erro}\n")
    print(f"Indicadores gerados em {args.saida.resolve()}")
