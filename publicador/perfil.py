"""Muestra los datos públicos del perfil de @toros.smash (bio, nombre, link) y las últimas publicaciones.

Lo corre a mano el workflow "Ver perfil". Usa el secreto IG_TOKEN y nunca lo imprime.
Solo imprime datos que ya son públicos en Instagram.
"""

import json
import os
import sys
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from publicar import ErrorApi, cuenta, pedir  # noqa: E402

SALIDA = Path(os.environ.get("SALIDA", "perfil"))


def main():
    ig_id = cuenta()
    SALIDA.mkdir(exist_ok=True)
    try:
        p = pedir("GET", ig_id, {"fields": "username,name,biography,website,followers_count,follows_count,media_count,profile_picture_url"})
    except ErrorApi as e:
        raise SystemExit(f"Instagram no devolvió el perfil: {e}")
    print("== PERFIL ==")
    for k in ("username", "name", "website", "followers_count", "follows_count", "media_count"):
        print(f"{k}: {p.get(k)}")
    print("biography:")
    print(p.get("biography", ""))
    foto = p.get("profile_picture_url")
    if foto:
        try:
            urllib.request.urlretrieve(foto, SALIDA / "foto-perfil.jpg")
        except Exception as e:  # noqa: BLE001
            print(f"No se pudo bajar la foto: {e}")
    try:
        m = pedir("GET", f"{ig_id}/media", {"fields": "media_type,media_product_type,caption,timestamp,permalink,like_count,comments_count,thumbnail_url,media_url", "limit": "12"})
    except ErrorApi as e:
        raise SystemExit(f"Instagram no devolvió las publicaciones: {e}")
    print("== ÚLTIMAS 12 (grilla) ==")
    for i, x in enumerate(m.get("data", [])):
        cap = (x.get("caption") or "").split("\n")[0][:80]
        print(f"{i+1}. {x.get('timestamp','')[:10]} {x.get('media_product_type')}/{x.get('media_type')} likes={x.get('like_count')} com={x.get('comments_count')} | {cap}")
        img = x.get("thumbnail_url") or (x.get("media_url") if x.get("media_type") == "IMAGE" else None)
        if img:
            try:
                urllib.request.urlretrieve(img, SALIDA / f"grilla-{i+1:02d}.jpg")
            except Exception:  # noqa: BLE001
                pass
    (SALIDA / "perfil.json").write_text(json.dumps({"perfil": {k: v for k, v in p.items() if k != "profile_picture_url"}}, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
