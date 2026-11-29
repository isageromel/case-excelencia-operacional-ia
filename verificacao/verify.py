"""
Refaz do zero, a partir da planilha original, todos os números da Etapa 1.
Uso:  python verify.py [caminho/para/Base_de_dados_SINTETICA.xlsx]
Sem argumento, usa a planilha oficial guardada em ../dados_originais/ (ver LEIAME.md lá).
Precisa da planilha ORIGINAL do enunciado (colunas Motivo_original, Atendidas, Resolut., Receptivo_CSAT);
não funciona com Base_de_dados_SINTETICA_com_metricas.xlsx, que é derivada e tem outros nomes de coluna.
Precisa de: pandas e openpyxl  (pip install pandas openpyxl)

Regras (as mesmas do HTML):
- Linhas repetidas (mesma aba e mesmo motivo): volume somado; resolução e CSAT por média ponderada pelo volume.
- Solicitação de Empréstimo: separada (padrão atípico), fora do ranking.
- Não resolvidos (proxy de retrabalho) = atendimentos x (1 - resolução).
- Não satisfeitos (estimado)          = atendimentos x (1 - CSAT). Sem CSAT (Cartões Múltiplos) = ausente.
- Impacto = peso x (parte do retrabalho) + (1 - peso) x (parte da insatisfação). Sem CSAT: só a parte do retrabalho.
- Dentro de cada BU (priorização em dois níveis, inspirada no princípio de Pareto):
    nível 1 = os 20% de motivos de maior impacto (arredondando para cima);
    nível 2 = desses, seguindo a ordem de impacto, até passar do corte (50%) no retrabalho E na insatisfação da BU.
              Se o nível 1 inteiro não chegar ao corte, o foco é o nível 1 inteiro (não aconteceu nesta base).
- Banco inteiro: mesmo nome de motivo somado entre BUs -> temas; 20% de maior impacto; desses, os presentes em 2+ BUs.
- Prioridade máxima: temas compartilhados que são foco em 2+ BUs.
"""
import sys, math, openpyxl, pandas as pd

import os
ARQ = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "dados_originais", "Base_de_dados_SINTETICA.xlsx")
SE = "Solicitação de Empréstimo"

wb = openpyxl.load_workbook(ARQ, data_only=True)
linhas = []
for ws in wb.worksheets[1:]:                       # a 1ª aba é o LEIA-ME
    cab = [c.value for c in ws[1]]
    for r in ws.iter_rows(min_row=2, values_only=True):
        if r[0] is None: continue
        d = dict(zip(cab, r)); d["aba"] = ws.title; linhas.append(d)
df = pd.DataFrame(linhas).rename(columns={"Motivo_original": "motivo", "Atendidas": "vol",
                                          "Resolut.": "res", "Receptivo_CSAT": "csat"})
if "vol" not in df.columns:
    sys.exit("Esta não parece ser a planilha original do enunciado (faltam as colunas Atendidas / Resolut. / Receptivo_CSAT).")
df["motivo"] = df.motivo.str.strip()

print("== 1. Base original")
print(f"linhas {len(df)} | atendimentos {df.vol.sum():,}".replace(",", "."))
rep = df[df.duplicated(["aba", "motivo"], keep=False)]
print(f"linhas repetidas: {len(rep)} linhas em {rep.groupby(['aba','motivo']).ngroups} pares")

g = (df.assign(rv=df.vol * df.res, cv=df.vol * df.csat)
       .groupby(["aba", "motivo"], as_index=False)
       .agg(vol=("vol", "sum"), rv=("rv", "sum"), cv=("cv", "sum"), tem_csat=("csat", lambda s: s.notna().any())))
g["res"] = g.rv / g.vol
g["csat"] = (g.cv / g.vol).where(g.tem_csat)
se = g[g.motivo == SE]; g = g[g.motivo != SE].copy()
g["nr"] = g.vol * (1 - g.res)
g["ns"] = g.vol * (1 - g.csat)
print("\n== 2. Base tratada")
print(f"Solicitação de Empréstimo separada: {len(se)} linhas, {se.vol.sum():,} atendimentos".replace(",", "."))
print(f"linhas {len(g)} | atendimentos {g.vol.sum():,} | não resolvidos {g.nr.sum():,.0f} | não satisfeitos est. {g.ns.sum():,.0f} "
      f"(só nos {g[g.csat.notna()].vol.sum():,} atendimentos com CSAT)".replace(",", "."))

def rodar(peso=0.5, corte=0.5, mostrar=False):
    foco = {}
    for aba, d in g.groupby("aba"):
        d = d.copy(); tem = d.csat.notna().any()
        pnr = d.nr / d.nr.sum(); pns = d.ns / d.ns.sum() if tem else pnr
        d["imp"] = peso * pnr + (1 - peso) * pns if tem else pnr
        d = d.sort_values("imp", ascending=False)
        n1 = d.head(math.ceil(0.2 * len(d)))
        anr = n1.nr.cumsum() / d.nr.sum(); ans = n1.ns.cumsum() / d.ns.sum() if tem else anr
        sel = []
        for m, x, y in zip(n1.motivo, anr, ans):
            sel.append(m)
            if x > corte and y > corte: break
        foco[aba] = sel
        if mostrar:
            print(f"  {aba:20} {len(d):3} motivos -> nível 1: {len(n1):2} -> foco: {len(sel)}")
    t = g.groupby("motivo").agg(vol=("vol", "sum"), nr=("nr", "sum"), ns=("ns", "sum"), nbu=("aba", "nunique"))
    t["imp"] = peso * t.nr / t.nr.sum() + (1 - peso) * t.ns / t.ns.sum()
    t = t.sort_values("imp", ascending=False)
    top = t.head(math.ceil(0.2 * len(t)))
    comp = top[top.nbu >= 2]
    nfoco = {m: sum(m in v for v in foco.values()) for m in comp.index}
    onze = [m for m in comp.index if nfoco[m] >= 2]
    return foco, t, top, comp, onze

print("\n== 3. Dentro de cada BU (cenário-base: pesos 50/50, corte 50%)")
foco, t, top, comp, onze = rodar(mostrar=True)
print(f"total de motivos de foco: {sum(len(v) for v in foco.values())}")
print("\n== 4. Banco inteiro")
print(f"temas {len(t)} | 20% de maior impacto {len(top)} | em 2+ BUs {len(comp)} | de 1 BU só {len(top)-len(comp)}")
print(f"os {len(comp)} compartilhados: {comp.nr.sum()/g.nr.sum():.1%} do retrabalho")
print("\n== 5. Prioridade máxima:", len(onze), "temas"); print("  " + ", ".join(sorted(onze)))

print("\n== 6. Sensibilidade (9 cenários testados: pesos 50/50, 70/30, 30/70 x cortes 40/50/60%)")
cen = {(p, c): rodar(p, c)[4] for c in (0.4, 0.5, 0.6) for p in (0.5, 0.7, 0.3)}
for m in sorted(onze, key=lambda m: -sum(m in v for v in cen.values())):
    print(f"  {m:30} {sum(m in v for v in cen.values())}/9")
print("  temas por cenário:", {f"{int(p*100)}/{int(100-p*100)}|{int(c*100)}%": len(v) for (p, c), v in cen.items()})

print("\n== 7. Exemplo completo: Cópia de Contrato")
print(df[df.motivo == "Cópia de Contrato"][["aba", "vol", "res", "csat"]].to_string(index=False))
