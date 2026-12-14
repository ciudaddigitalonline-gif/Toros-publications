"""Mide cuentas de Instagram de referencia para ver cuáles suman seguidores y con qué contenido.

Lo corre el workflow "Medir referentes" (todos los lunes y a mano).
Usa el secreto IG_TOKEN (login de Facebook) y la API oficial business_discovery,
que solo devuelve datos públicos de cuentas de empresa o creador. Nunca imprime el token.

Entrada:  publicador/referentes.json  (lista de cuentas a seguir)
Salida:   datos/referentes/AAAA-MM-DD.json  (foto completa de ese día)
          datos/referentes/ultimo.md        (resumen comparado con la foto anterior)
"""

import json
import re
import sys
from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from publicar import ErrorApi, cuenta, pedir  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent
LISTA = RAIZ / "publicador" / "referentes.json"
DATOS = RAIZ / "datos" / "referentes"
BAHIA = timezone(timedelta(hours=-3))
CAMPOS_MEDIA = "id,caption,media_type,media_product_type,timestamp,like_count,comments_count,permalink"
CAMPOS = ("username,name,biography,website,followers_count,follows_count,media_count,"
          f"media.limit(30){{{CAMPOS_MEDIA}}}")


def leer_cuenta(ig_id, usuario):
    r = pedir("GET", ig_id, {"fields": f"business_discovery.username({usuario}){{{CAMPOS}}}"})
    bd = r.get("business_discovery", {})
    bd["media"] = bd.get("media", {}).get("data", [])
    return bd


def fecha(m):
    return datetime.strptime(m["timestamp"][:19], "%Y-%m-%dT%H:%M:%S").replace(tzinfo=timezone.utc)


def formato(m):
    if m.get("media_product_type") == "REELS":
        return "reel"
    return "carrusel" if m.get("media_type") == "CAROUSEL_ALBUM" else "foto"


def metricas(c, ahora):
    media = c.get("media", [])
    seg = c.get("followers_count") or 0
    ult30 = [m for m in media if ahora - fecha(m) <= timedelta(days=30)]
    por_fmt = {}
    for m in ult30:
        por_fmt.setdefault(formato(m), []).append((m.get("like_count") or 0) + (m.get("comments_count") or 0))
    inter = [x for v in por_fmt.values() for x in v]
    horas = Counter(fecha(m).astimezone(BAHIA).hour for m in ult30)
    return {
        "posts_30d": len(ult30),
        "por_semana": round(len(ult30) / 30 * 7, 1),
        "formatos": {k: len(v) for k, v in por_fmt.items()},
        "interaccion_media": round(sum(inter) / len(inter), 1) if inter else 0,
        "interaccion_por_formato": {k: round(sum(v) / len(v), 1) for k, v in por_fmt.items()},
        "er_pct": round(sum(inter) / len(inter) / seg * 100, 2) if inter and seg else 0,
        "horas_top": [h for h, _ in horas.most_common(3)],
        "top": sorted(
            ({"fecha": fecha(m).astimezone(BAHIA).strftime("%d/%m %H:%M"), "formato": formato(m),
              "interaccion": (m.get("like_count") or 0) + (m.get("comments_count") or 0),
              "texto": (m.get("caption") or "").strip().split("\n")[0][:90], "link": m.get("permalink")}
             for m in ult30), key=lambda x: -x["interaccion"])[:3],
    }


def anterior(hoy):
    fotos = sorted(p for p in DATOS.glob("20*.json") if p.stem < hoy)
    return json.loads(fotos[-1].read_text()) if fotos else None


def main():
    lista = json.loads(LISTA.read_text())
    ig_id = cuenta()
    try:
        permisos = pedir("GET", "me/permissions").get("data", [])
        print("Permisos del token: " + ", ".join(f"{x['permission']}={x.get('status')}" for x in permisos))
    except ErrorApi as e:
        print(f"(No se pudieron leer los permisos: {e})")
    ahora = datetime.now(timezone.utc)
    hoy = ahora.astimezone(BAHIA).strftime("%Y-%m-%d")
    DATOS.mkdir(parents=True, exist_ok=True)
    previa = anterior(hoy)
    foto = {"fecha": hoy, "cuentas": {}, "no_encontradas": [], "menciones": {}}
    menciones = Counter()
    seguidas = {c["usuario"].lower() for c in lista["cuentas"]}

    for c in lista["cuentas"]:
        u = c["usuario"]
        try:
            d = leer_cuenta(ig_id, u)
        except ErrorApi as e:
            print(f"@{u}: no disponible ({str(e)[:80]})")
            foto["no_encontradas"].append(u)
            continue
        d["grupo"] = c.get("grupo", "")
        d["metricas"] = metricas(d, ahora)
        foto["cuentas"][u] = d
        for m in d["media"]:
            for h in re.findall(r"@([A-Za-z0-9_.]{3,30})", m.get("caption") or ""):
                h = h.rstrip(".").lower()
                if h not in seguidas and h != u.lower():
                    menciones[h] += 1
        print(f"@{u}: {d.get('followers_count')} seguidores, {d['metricas']['posts_30d']} posts en 30 días")
    foto["menciones"] = dict(menciones.most_common(15))
    (DATOS / f"{hoy}.json").write_text(json.dumps(foto, ensure_ascii=False, indent=1))

    # Resumen legible, ordenado por crecimiento diario
    filas = []
    for u, d in foto["cuentas"].items():
        seg = d.get("followers_count") or 0
        delta = dia = None
        if previa and u in previa.get("cuentas", {}):
            antes = previa["cuentas"][u].get("followers_count") or 0
            dias = max((datetime.fromisoformat(hoy) - datetime.fromisoformat(previa["fecha"])).days, 1)
            delta, dia = seg - antes, round((seg - antes) / dias, 1)
        filas.append((u, d, seg, delta, dia))
    filas.sort(key=lambda f: (f[4] is None, -(f[4] or 0), -f[2]))

    md = [f"# Referentes de Instagram, {hoy}", ""]
    md.append(f"Comparado con: {previa['fecha'] if previa else 'sin foto anterior (primera medición)'}")
    md += ["", "| Cuenta | Grupo | Seguidores | Cambio | Por día | Posts/sem | % reels | Interacción media | ER % | Horas |",
           "|---|---|---|---|---|---|---|---|---|---|"]
    for u, d, seg, delta, dia in filas:
        m = d["metricas"]
        reels = round(m["formatos"].get("reel", 0) / m["posts_30d"] * 100) if m["posts_30d"] else 0
        md.append(f"| @{u} | {d['grupo']} | {seg} | {'' if delta is None else f'{delta:+d}'} | "
                  f"{'' if dia is None else dia} | {m['por_semana']} | {reels}% | {m['interaccion_media']} | "
                  f"{m['er_pct']} | {', '.join(f'{h}h' for h in m['horas_top'])} |")
    md += ["", "## Lo que más rindió en 30 días (likes + comentarios)", ""]
    for u, d, *_ in filas:
        for t in d["metricas"]["top"]:
            md.append(f"- @{u} · {t['fecha']} · {t['formato']} · {t['interaccion']} · {t['texto']} · {t['link']}")
    if foto["menciones"]:
        md += ["", "## Cuentas que mencionan (candidatas para sumar a la lista)", ""]
        md += [f"- @{h} ({n})" for h, n in foto["menciones"].items()]
    if foto["no_encontradas"]:
        md += ["", "## No disponibles (no existen, son personales o cambiaron de nombre)", ""]
        md += [f"- @{u}" for u in foto["no_encontradas"]]
    (DATOS / "ultimo.md").write_text("\n".join(md) + "\n")
    print(f"Listo: {len(foto['cuentas'])} cuentas medidas, {len(foto['no_encontradas'])} no disponibles.")


if __name__ == "__main__":
    main()
