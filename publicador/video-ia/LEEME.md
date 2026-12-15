# Video con IA desde foto real (gratis)

- Modelo: espacio Hugging Face `zerogpu-aoti/wan2-2-fp8da-aoti-faster` (Wan 2.2, image-to-video). Token gratis guardado en el entorno (el proxy lo inyecta). Cupo gratis ~100 s de GPU por día: un clip de 5 s usa ~105 s, uno de 3,5 s ~80 s.
- Entrada vertical: `ffmpeg -i fotos/X.jpg -vf "scale=-2:1000,crop=720:1000,pad=720:1280:0:140:color=0x0b0b0b" X-v2.jpg`
- Generar: `python3 generar_wan.py X-v2.jpg "<prompt>" salida.mp4 5`
  - Prompt: manos con guantes de nitrilo negro, carne bien cocida marrón sin rosado, una sola burger.
- Armar reel: `./armar_reel.sh salida.mp4 reel.mp4 <inicio_musica> "linea 1" "linea 2" "<filtro de color>"`
  - Color para sacar el rosado: cheddar `huesaturation=hue=22:saturation=-0.35:intensity=-0.12:colors=r+m:strength=1.5`; Mexicana `huesaturation=hue=25:saturation=-0.45:intensity=-0.15:colors=r+m:strength=2`.
- Caption: incluir "🎬 Video hecho con IA a partir de foto real de nuestra burger."
