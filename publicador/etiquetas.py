"""Busca las publicaciones de Instagram donde etiquetaron a @toros.smash y baja sus archivos.

Lo corre a mano el workflow "Buscar etiquetas" (Actions → Buscar etiquetas → Run workflow).
Usa el mismo secreto IG_TOKEN que el publicador y nunca lo imprime.
Los archivos quedan como artefacto de la corrida (se borran solos al día siguiente).

Variables opcionales:
  FILTRO  parte del usuario que etiquetó (ej. "balta"); vacío = todos.
  SOLO_VIDEOS  "1" para bajar solo videos.
"""

import json
import os
import sys
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from publicar import ErrorApi, cuenta, pedir  # noqa: E402

SALIDA = Path(os.environ.get("SALIDA", "etiquetas"))
CAMPOS = "id,username,caption,media_type,media_url,permalink,timestamp,children{media_type,media_url}"


def main():
    filtro = os.environ.get("FILTRO", "").strip().lstrip("@").lower()
    solo_videos = os.environ.get("SOLO_VIDEOS") == "1"
    ig_id = cuenta()
    SALIDA.mkdir(exist_ok=True)
    datos = {"fields": CAMPOS, "limit": "50"}
    items, ruta, paginas = [], f"{ig_id}/tags", 0
    while ruta and paginas < 10:
        try:
            r = pedir("GET", ruta, datos)
        except ErrorApi as e:
            raise SystemExit(f"Instagram no devolvió las etiquetas: {e}")
        items += r.get("data", [])
        despues = r.get("paging", {}).get("cursors", {}).get("after")
        ruta = ruta if despues and r.get("paging", {}).get("next") else None
        datos["after"] = despues or ""
        paginas += 1

    usuarios = sorted({i.get("username", "?") for i in items})
    print(f"Publicaciones con etiqueta: {len(items)} de {len(usuarios)} cuentas")
    (SALIDA / "cuentas.json").write_text(json.dumps(usuarios, ensure_ascii=False))  # no va al log: el repo es público

    resumen = []
    for it in items:
        usuario = it.get("username", "?")
        if filtro and filtro not in usuario.lower():
            continue
        partes = it.get("children", {}).get("data") or [it]
        for n, p in enumerate(partes):
            tipo = p.get("media_type")
            url = p.get("media_url")
            if not url or (solo_videos and tipo != "VIDEO"):
                continue
            ext = ".mp4" if tipo == "VIDEO" else ".jpg"
            nombre = f"{it['timestamp'][:10]}-{usuario}-{it['id']}-{n}{ext}"
            try:
                urllib.request.urlretrieve(url, SALIDA / nombre)
            except Exception as e:  # noqa: BLE001
                print(f"No se pudo bajar un archivo: {type(e).__name__}")
                continue
            resumen.append({"archivo": nombre, "usuario": usuario, "fecha": it["timestamp"],
                            "tipo": tipo, "link": it.get("permalink"),
                            "caption": (it.get("caption") or "")[:300]})
            print(f"Bajado: {tipo} del {it['timestamp'][:10]}")
    (SALIDA / "resumen.json").write_text(json.dumps(resumen, indent=1, ensure_ascii=False))
    print(f"Total bajados: {len(resumen)}")


if __name__ == "__main__":
    main()
