"""Gera os dados da proposta V4 direto da planilha original (mesma lógica do verify.py) e confere os totais."""
import sys, math, json, openpyxl, pandas as pd
import os
ARQ=sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','dados_originais','Base_de_dados_SINTETICA.xlsx'); SE="Solicitação de Empréstimo"
wb=openpyxl.load_workbook(ARQ,data_only=True); L=[]
for ws in wb.worksheets[1:]:
    cab=[c.value for c in ws[1]]
    for r in ws.iter_rows(min_row=2,values_only=True):
        if r[0] is None: continue
        d=dict(zip(cab,r)); d['aba']=ws.title; L.append(d)
df=pd.DataFrame(L).rename(columns={'Motivo_original':'motivo','Atendidas':'vol','Resolut.':'res','Receptivo_CSAT':'csat'}); df['motivo']=df.motivo.str.strip()
g=(df.assign(rv=df.vol*df.res,cv=df.vol*df.csat).groupby(['aba','motivo'],as_index=False)
   .agg(vol=('vol','sum'),rv=('rv','sum'),cv=('cv','sum'),hc=('csat',lambda s:s.notna().any())))
g['res']=g.rv/g.vol; g['csat']=(g.cv/g.vol).where(g.hc)
se=g[g.motivo==SE]; g=g[g.motivo!=SE].copy(); g['nr']=g.vol*(1-g.res); g['ns']=g.vol*(1-g.csat)
NR,NS=g.nr.sum(),g.ns.sum()
nice=lambda a:a.replace('BU ','')
bus=[];foco={}
for aba,d in g.groupby('aba'):
    d=d.copy(); hc=d.csat.notna().any(); pnr=d.nr/d.nr.sum(); pns=d.ns/d.ns.sum() if hc else pnr
    d['imp']=(pnr+pns)*100 if hc else pnr*100
    d=d.sort_values('imp',ascending=False).reset_index(drop=True)
    n1=math.ceil(.2*len(d)); top=d.head(n1)
    anr=d.nr.cumsum()/d.nr.sum(); ans=d.ns.cumsum()/d.ns.sum() if hc else anr
    k=n1
    for j in range(n1):
        if anr[j]>.5 and ans[j]>.5: k=j+1; break
    f=d.head(k); foco[nice(aba)]=list(f.motivo)
    s=se[se.aba==aba]
    bus.append(dict(bu=nice(aba),n=len(d),n1=n1,nf=k,v=int(d.vol.sum()),res=round(d.rv.sum()/d.vol.sum(),4),
      csat=round(d.cv.sum()/d[d.csat.notna()].vol.sum(),4) if hc else None,nr=round(d.nr.sum()),ns=round(d.ns.sum()) if hc else None,
      n1nr=round(top.nr.sum()/d.nr.sum(),4),n1ns=round(top.ns.sum()/d.ns.sum(),4) if hc else None,
      fnr=round(f.nr.sum()/d.nr.sum(),4),fns=round(f.ns.sum()/d.ns.sum(),4) if hc else None,fnrAbs=round(f.nr.sum()),
      se=int(s.vol.sum()) if len(s) else None,
      foco=[[r.motivo,int(r.vol),round(r.res,4),None if pd.isna(r.csat) else round(r.csat,4),round(r.nr),None if pd.isna(r.ns) else round(r.ns),round(r.imp,1)] for r in f.itertuples()],
      curve=[round(x,4) for x in anr]))
t=g.groupby('motivo').agg(vol=('vol','sum'),rv=('rv','sum'),cv=('cv','sum'),nr=('nr','sum'),ns=('ns','sum'),nbu=('aba','nunique'),bl=('aba',lambda s:sorted(nice(x) for x in s)))
cvol=g[g.csat.notna()].groupby('motivo').vol.sum()
t['imp']=(.5*t.nr/NR+.5*t.ns/NS)*100; t=t.sort_values('imp',ascending=False); t['rk']=range(1,len(t)+1)
n53=math.ceil(.2*len(t))
th=[]
for m,r in t.iterrows():
    fb=[b for b,l in foco.items() if m in l]
    t53=r.rk<=n53; sh=r.nbu>=2
    th.append(dict(m=m,rk=int(r.rk),v=int(r.vol),res=round(r.rv/r.vol,4),csat=round(r.cv/cvol[m],4) if m in cvol and cvol[m]>0 else None,
      nr=round(r.nr),ns=round(r.ns),imp=round(r.imp,2),nbu=int(r.nbu),bus=r.bl,foco=fb,t53=bool(t53),sh=bool(sh),c36=bool(t53 and sh),c11=bool(t53 and sh and len(fb)>=2)))
n44=sum(len(v) for v in foco.values()); n36=sum(x['c36'] for x in th); n17=sum(x['t53'] and not x['sh'] for x in th); n11=sum(x['c11'] for x in th)
assert (len(g),n44,len(t),n53,n36,n17,n11)==(543,44,264,53,36,17,11),(len(g),n44,len(t),n53,n36,n17,n11)
f44nr=sum(sum(x[4] for x in b['foco']) for b in bus)
tot=dict(planilha=int(df.vol.sum()),linhas0=len(df),v=int(g.vol.sum()),nr=round(NR),ns=round(NS),vcsat=int(g[g.csat.notna()].vol.sum()),se=int(se.vol.sum()),
  f44nr=round(f44nr),n36nr=round(sum(x['nr'] for x in th if x['c36'])),n17nr=round(sum(x['nr'] for x in th if x['t53'] and not x['sh'])),
  n11nr=round(sum(x['nr'] for x in th if x['c11'])),n11v=sum(x['v'] for x in th if x['c11']))
hist={}
for x in th:
    if x['c36']: hist[len(x['foco'])]=hist.get(len(x['foco']),0)+1
tot['hist36']=hist
print(json.dumps(tot,ensure_ascii=False))
linhas=[[nice(r.aba),r.motivo,int(r.vol),round(r.res,4),round(r.nr)] for r in g.itertuples()]
r11=[x for x in th if x['c11']]; tot['n11rate']=round(sum(x['nr'] for x in r11)/sum(x['v'] for x in r11),4); tot['rate']=round(NR/g.vol.sum(),4)
json.dump(dict(bus=bus,th=th,tot=tot,linhas=linhas),open('v4data.json','w'),ensure_ascii=False,separators=(',',':'))
