# Video con IA desde foto real (gratis)

- Modelo: espacio Hugging Face `zerogpu-aoti/wan2-2-fp8da-aoti-faster` (Wan 2.2, image-to-video). Token gratis guardado en el entorno (el proxy lo inyecta). Cupo gratis ~100 s de GPU por día: un clip de 5 s usa ~105 s, uno de 3,5 s ~80 s.
- Entrada vertical: `ffmpeg -i fotos/X.jpg -vf "scale=-2:1000,crop=720:1000,pad=720:1280:0:140:color=0x0b0b0b" X-v2.jpg`
- Generar: `python3 generar_wan.py X-v2.jpg "<prompt>" salida.mp4 5`
  - Prompt: manos con guantes de nitrilo negro, carne bien cocida marrón sin rosado, una sola burger.
- Armar reel: `./armar_reel.sh salida.mp4 reel.mp4 <inicio_musica> "linea 1" "linea 2" "<filtro de color>"`
  - Color para sacar el rosado: cheddar `huesaturation=hue=22:saturation=-0.35:intensity=-0.12:colors=r+m:strength=1.5`; Mexicana `huesaturation=hue=25:saturation=-0.45:intensity=-0.15:colors=r+m:strength=2`.
- Caption: incluir "🎬 Video hecho con IA a partir de foto real de nuestra burger."

## Dos reels por clip (más frecuencia con el cupo gratis)
- Reel A: el clip completo (`armar_reel.sh clip.mp4 ...`).
- Reel B: `variante_b.sh clip.mp4 clip-b.mp4` (primer plano del queso estirándose, cámara lenta 0,7x) y después `armar_reel.sh clip-b.mp4 ...` con otro gancho y otro inicio de música.
- Días abiertos: cierre con firma de marca (CARD por defecto). Semana cerrada 21–27/12: `CARD=publicador/video-ia/cierre`.
- TikTok: versión 1,2x (`setpts=PTS/1.2`, `atempo=1.2`) programada en Metricool a la misma hora, con `isAigc: true`.
- Acciones permitidas (la burger siempre ENTERA, sin cortar ni abrir: la IA inventa el interior y queda irreal, ver 15/12): acercamiento lento de cámara o leve giro alrededor; queso derretido cayendo lento por el costado; humo/vapor suave; mano con guante negro que apoya o levanta la burger entera; salsa que cae por arriba. Prohibido: cuchillo, cortar al medio, separar mitades, levantar la tapa.
