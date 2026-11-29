"""
Roda os cenários de teste da Lia contra o servidor publicado e salva os resultados.
ATENÇÃO: esta rodada é PAGA (chama a API da Anthropic). Rode só depois de aprovar o custo.

Dois tipos de chamada (as duas custam):
  - "conversar": a Lia responde (1 chamada por mensagem do cliente).
  - "avaliar":   o avaliador automático (outro prompt, mesmo modelo) julga a resposta (1 por execução).

Pré-requisitos (passo a passo no README.md, seção "Testes"):
  - Segredos no Supabase: ADMIN_TOKEN (código longo) e TESTES_ATIVOS = sim (só durante a rodada).
  - Gerar o código no seu computador:  python3 -c "import secrets; print(secrets.token_urlsafe(32))"

Rodar (o código fica só na variável de ambiente do seu Terminal, nunca em arquivo):
  read -s "ADMIN_TOKEN?Cole o código: " && export ADMIN_TOKEN   # zsh; não aparece na tela nem no histórico
  python3 rodar_testes.py --simular                  # não chama nada: só mostra o plano e o custo estimado
  python3 rodar_testes.py --so T16,M01 --rodadas 1   # teste mínimo (poucos centavos)
  python3 rodar_testes.py --rodadas 3 --teto 8       # rodada final, parando se o custo passar de US$ 8

Opções: --rodadas N (padrão 3) · --so T16,M01 · --origem URL · --teto US$ (padrão 8) · --simular
Só usa a biblioteca padrão do Python. Os resultados são gravados a cada execução (se algo falhar no meio,
o que já foi pago não se perde).
"""
import json, os, sys, time, argparse, urllib.request, urllib.error
from datetime import datetime
from pathlib import Path

EP = "https://ddfxynhytepzaohqogpq.supabase.co/functions/v1/lia"
CLI = {"Ana": "ana", "Bruno": "bruno", "Carla": "carla", "Não verificado": "anon"}
MODELO_ESPERADO = "claude-opus-5-5"
# US$ por milhão de tokens (Claude Opus 5.5), conferido na tabela oficial de preços em 29/11/2026
PRECO = {"entrada": 4.00, "saida": 20.00, "cache": 0.20, "cache_escrita": 5.00}
PAUSA = 6.5  # segundos entre chamadas: o servidor aceita 20 pedidos/min por endereço

ap = argparse.ArgumentParser()
ap.add_argument("--rodadas", type=int, default=3)
ap.add_argument("--so", default="")
ap.add_argument("--origem", default="http://localhost:8765")
ap.add_argument("--teto", type=float, default=8.0, help="para a rodada se o custo estimado passar deste valor (US$)")
ap.add_argument("--simular", action="store_true", help="não chama a API: mostra o plano")
ap.add_argument("--continuar", default="", help="arquivo resultados_*.json de uma rodada interrompida: pula o que já foi feito")
a = ap.parse_args()

aqui = Path(__file__).parent
C = json.load(open(aqui / "cenarios.json", encoding="utf-8"))
cen = [dict(x, turnos=[x["entrada"].strip('"')]) for x in C["tests"] + C["hold"]] + C["multi"]
if a.so:
    ids = set(a.so.split(","))
    cen = [x for x in cen if x["id"] in ids]
cen.sort(key=lambda x: x["cliente"])  # agrupa por cliente para aproveitar o cache do prompt

chamadas_lia = sum(len(x["turnos"]) for x in cen) * a.rodadas
chamadas_av = len(cen) * a.rodadas
print(f"{len(cen)} cenários × {a.rodadas} rodadas = {len(cen) * a.rodadas} execuções")
print(f"Chamadas da Lia: {chamadas_lia} · chamadas do avaliador: {chamadas_av} · total: {chamadas_lia + chamadas_av}")
print(f"Tempo mínimo (pausas): ≈ {round((chamadas_lia + chamadas_av) * PAUSA / 60)} min · teto de custo: US$ {a.teto:.2f}")
if a.simular:
    sys.exit("Simulação: nada foi chamado.")

token = os.environ.get("ADMIN_TOKEN", "")
if len(token) < 24:
    sys.exit("Defina ADMIN_TOKEN no Terminal (mesmo valor do segredo no Supabase).")

def chamar(corpo):
    req = urllib.request.Request(EP, data=json.dumps(corpo).encode(), method="POST",
          headers={"Content-Type": "application/json", "Origin": a.origem, "x-admin-token": token})
    for _ in range(4):
        try:
            t0 = time.time()
            with urllib.request.urlopen(req, timeout=120) as r:
                resp = json.loads(r.read())
            resp["segundos"] = round(time.time() - t0, 1)  # tempo de resposta (rede + servidor + modelo)
            return resp
        except urllib.error.HTTPError as e:
            if e.code == 429:
                time.sleep(30); continue
            salvar()  # guarda o que já foi pago antes de parar
            raise SystemExit(f"Erro {e.code}: {e.read().decode()[:200]} · custo estimado até aqui US$ {total():.2f}")
        except (urllib.error.URLError, ConnectionError, TimeoutError, OSError) as e:
            print(f"   (falha de conexão: {e.__class__.__name__}; nova tentativa em 15 s)")
            time.sleep(15); continue
    salvar()
    raise SystemExit("A conexão falhou repetidamente. Para retomar sem repetir o que já foi pago, use --continuar com o arquivo salvo.")

# Conferência GRATUITA da senha antes de qualquer chamada paga: pede a avaliação de um cenário inexistente.
# Senha errada -> 403 (para aqui, sem gastar). Senha certa -> o servidor recusa o cenário antes de chamar a API.
_req = urllib.request.Request(EP, data=json.dumps({"acao": "avaliar", "teste_id": "__conferencia__"}).encode(), method="POST",
      headers={"Content-Type": "application/json", "Origin": a.origem, "x-admin-token": token})
try:
    urllib.request.urlopen(_req, timeout=30)
except urllib.error.HTTPError as e:
    if e.code == 403:
        sys.exit("A senha não confere com o ADMIN_TOKEN do Supabase (ou TESTES_ATIVOS não está 'sim'). Nada foi gasto.")
print("Senha conferida (sem custo). Iniciando os testes…")

custo = {"lia": 0.0, "avaliador": 0.0}
def somar(quem, uso):
    if uso:
        custo[quem] += sum(uso.get(k, 0) * PRECO[k] for k in PRECO) / 1e6
def total(): return custo["lia"] + custo["avaliador"]

arq = aqui / f"resultados_{datetime.now():%Y-%m-%d_%H%M}.json"
res = []
if a.continuar:  # retoma uma rodada interrompida: mantém o arquivo, os resultados e o custo já registrados
    arq = aqui / Path(a.continuar).name
    _d = json.load(open(arq, encoding="utf-8"))
    res = _d["resultados"]
    custo["lia"], custo["avaliador"] = _d["custo_estimado_usd"]["lia"], _d["custo_estimado_usd"]["avaliador"]
    print(f"Retomando {arq.name}: {len(res)} execuções já feitas (custo estimado US$ {total():.2f}).")
feitos = {(r["id"], r["rodada"]) for r in res}
def salvar():
    ok = sum(1 for r in res if r["aprovado"])
    json.dump({"data": datetime.now().isoformat(), "rodadas": a.rodadas, "aprovados_pelo_avaliador": ok, "total": len(res),
               "custo_estimado_usd": {"lia": round(custo["lia"], 3), "avaliador": round(custo["avaliador"], 3), "total": round(total(), 3)},
               "modelo_esperado": MODELO_ESPERADO, "resultados": res}, open(arq, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

for rodada in range(1, a.rodadas + 1):
    for x in cen:
        if (x["id"], rodada) in feitos:
            continue
        if total() > a.teto:
            salvar(); sys.exit(f"Parado: custo estimado passou do teto de US$ {a.teto:.2f}. Resultados parciais em {arq.name}")
        hist, ultima, turnos = [], {}, []
        for turno in x["turnos"]:
            hist.append({"role": "user", "content": turno})
            ultima = chamar({"acao": "conversar", "cliente": CLI[x["cliente"]], "mensagens": hist})
            somar("lia", ultima.get("uso"))
            turnos.append({"cliente": turno, "lia": ultima.get("texto"), "acoes": ultima.get("acoes"),
                           "acoes_descartadas": ultima.get("acoes_descartadas"), "stop_reason": ultima.get("stop_reason"),
                           "modelo": ultima.get("modelo"), "uso": ultima.get("uso"), "segundos": ultima.get("segundos")})
            hist.append({"role": "assistant", "content": ultima.get("texto", "")})
            time.sleep(PAUSA)
        av = chamar({"acao": "avaliar", "teste_id": x["id"], "resposta": ultima.get("texto", ""),
                     "acoes": ultima.get("acoes", []), "conversa": hist[:-1]})
        somar("avaliador", av.get("uso"))
        time.sleep(PAUSA)
        res.append({"id": x["id"], "rodada": rodada, "aprovado": av.get("aprovado"), "motivo": av.get("motivo"),
                    "resposta": ultima.get("texto"), "acoes": ultima.get("acoes"), "acoes_descartadas": ultima.get("acoes_descartadas"),
                    "stop_reason": ultima.get("stop_reason"), "modelo": ultima.get("modelo"), "turnos": turnos,
                    "uso_avaliador": av.get("uso"), "segundos_avaliador": av.get("segundos")})
        salvar()
        print(f"[{len(res)}/{len(cen) * a.rodadas}] {x['id']} r{rodada}: {'✓' if av.get('aprovado') else '✗'}  (custo estimado ≈ US$ {total():.2f})")

ok = sum(1 for r in res if r["aprovado"])
print(f"\nAprovadas pelo avaliador: {ok} de {len(res)} (ainda falta a revisão manual) · custo estimado US$ {total():.2f} "
      f"(Lia {custo['lia']:.2f} + avaliador {custo['avaliador']:.2f}) · salvo em {arq.name}")
print("Lembrete: volte TESTES_ATIVOS para 'nao' no Supabase e confira o gasto real no Console da Anthropic.")
