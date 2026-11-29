"""
Refaz os números citados na V10 sobre os limites de 75% (CSAT) e 62% (resolução) da regra de cuidado da Lia.
Os limites são PREMISSAS EXPERIMENTAIS de desenho; este script só os compara com a distribuição da base.
Percentil ponderado por atendimentos: ordena os 264 temas pelo indicador e acumula o volume de cada tema
até alcançar a fração pedida (10% ou 25% dos atendimentos).
Uso:  python percentis.py [planilha original]      (precisa de pandas e openpyxl)
"""
import sys, os, openpyxl, pandas as pd
ARQ = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "dados_originais", "Base_de_dados_SINTETICA.xlsx")
SE = "Solicitação de Empréstimo"
L = []
for ws in openpyxl.load_workbook(ARQ, data_only=True).worksheets[1:]:
    cab = [c.value for c in ws[1]]
    for r in ws.iter_rows(min_row=2, values_only=True):
        if r[0] is not None: L.append(dict(zip(cab, r), aba=ws.title))
df = pd.DataFrame(L).rename(columns={"Motivo_original": "motivo", "Atendidas": "vol", "Resolut.": "res", "Receptivo_CSAT": "csat"})
df["motivo"] = df.motivo.str.strip()
# Cartões Múltiplos não tem CSAT: seu volume entra na resolução, mas não no CSAT.
df["vcsat"] = df.vol.where(df.csat.notna(), 0)
g = df.assign(rv=df.vol * df.res, cv=(df.vol * df.csat).fillna(0)).groupby(["aba", "motivo"], as_index=False).agg(vol=("vol", "sum"), vcsat=("vcsat", "sum"), rv=("rv", "sum"), cv=("cv", "sum"))
g = g[g.motivo != SE]
t = g.groupby("motivo").agg(vol=("vol", "sum"), vcsat=("vcsat", "sum"), rv=("rv", "sum"), cv=("cv", "sum"))
t["res"] = t.rv / t.vol; t["csat"] = t.cv / t.vcsat   # CSAT do tema = média ponderada só pelos atendimentos que têm CSAT
print(f"temas: {len(t)} | atendimentos: {int(t.vol.sum()):,}".replace(",", "."))
def pq(col, q):
    peso = "vcsat" if col == "csat" else "vol"
    d = t.sort_values(col); c = d[peso].cumsum() / d[peso].sum()
    return d[col][c >= q].iloc[0]
print(f"CSAT: p10 ponderado = {pq('csat', .10):.1%}")
print(f"Resolução: p10 = {pq('res', .10):.1%} | p25 = {pq('res', .25):.1%}")
for col, lim in (("csat", .75), ("res", .62)):
    ab = t[t[col] < lim]
    peso = "vcsat" if col == "csat" else "vol"
    print(f"{col} < {lim:.0%}: {len(ab)} de {len(t)} temas ({len(ab)/len(t):.0%}) | {ab[peso].sum()/t[peso].sum():.1%} dos atendimentos")
