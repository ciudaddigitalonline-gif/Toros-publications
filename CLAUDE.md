# Toro's Smash Burgers: instrucciones para Claude

## Herramienta de diseño
- **Usar siempre Canva** (conector de claude.ai) para armar posts, stories y Reels: plantillas, animaciones, texto animado y exportación en MP4/JPG.
- Si el conector de Canva no aparece en la sesión, avisarle al usuario que lo conecte en https://claude.ai/customize/connectors y abra una sesión nueva, en vez de armar las piezas por otro medio sin avisar.
- Trabajar sobre las fotos reales de las burgers. No usar comida generada con IA desde cero. Desde el 15/12/2026 el usuario pidió videos realistas con IA: se permiten solo animando una foto real de nuestra burger (image-to-video), con la línea "🎬 Video hecho con IA a partir de foto real de nuestra burger." en el caption (desde el 22/12 el publicador propio además activa la etiqueta "Información de IA" de Instagram con `is_ai_generated` en los reels que llevan esa línea o el campo `"ia": true`; en TikTok va `isAigc: true`).

## Publicación en Instagram
- Desde el 24/11/2026 Instagram se publica con **Buffer** (conector de claude.ai, plan gratis: máximo 10 publicaciones programadas en total). Org 6b052ea172614cc37034f55b, canal Instagram toros.smash 6b052f7e8541f09ecb854433. Metricool ya no publica Instagram (sin cupo); sus publicaciones de diciembre quedaron en borrador y sirven de fuente de contenido.
- Una tarea diaria (9:39, en la conversación que tiene los conectores) rellena la cola de Buffer: primero con `publicador/calendario.json` (tiene prioridad y reemplaza lo de Metricool en el mismo horario), después con lo de Metricool.
- Para programar algo nuevo: subir los archivos al repo por PR y agregar la entrada a `publicador/calendario.json` (`id`, `fecha` en hora de Bahía Blanca `AAAA-MM-DDTHH:MM`, `tipo` POST/REEL/STORY, `archivo`, `caption`; stories sin caption). En Buffer usar la URL raw de GitHub.
- Publicador propio por API (`publicador/publicar.py` + GitHub Actions cada 10 min, token `IG_TOKEN` de login de Facebook, cuenta @toros.smash id 17841408315307930 en el portfolio TYG LOGISTICA): publica solo las entradas con `"via": "publicador"`; la tarea diaria de Buffer debe saltearlas.
- Desde el 27/11/2026 hay 3 stories extra por día abierto (13:00, 18:00, 20:15) que salen por el publicador propio: lunes "Arrancá la semana", miércoles "Mitad de semana", viernes "Llegó el finde", sábado "Finde de juntadas", viernes y domingo "Combo para compartir"; el resto de los días rotan "¿Qué pedís esta noche?", "Hoy abrimos 20:00", "Pedila en combo" y "Sumale papas".
- Reels de prueba (Trial Reels): agregar `"prueba": true` a una entrada REEL con `"via": "publicador"`. Solo los ven no seguidores; si rinden, Instagram los pasa a los seguidores. Sirven para testear ganchos y sumar seguidores.
- Desde el 31/12/2026 TikTok @toros.smash.burgu se publica por **Buffer** (canal 6b35a7d4ff36e1dda24e99f9, misma org), porque Metricool dejó de publicar TikTok desde el 19/12 ("account limit"). En Buffer, TikTok va con `isAiGenerated: true` en las piezas con IA. Ojo con el cupo de 10 programadas de Buffer, compartido entre Instagram y TikTok.
- Pedido del usuario (31/12): los TikToks se **alternan entre Buffer y Metricool**, uno y uno en orden de fecha, para no llenar el cupo de ninguna de las dos y poder publicar más. Excepción: los del sáb 2/1 (13:00 y 19:00) ya quedaron los dos en Buffer y el de Metricool de las 19:00 en borrador. Desde el siguiente, alternar empezando por Metricool. En Metricool va `isAigc: true`, en Buffer `isAiGenerated: true`. Después de cada TikTok por Metricool, revisar que haya salido: si da ERROR de límite, pasarlo a borrador en Metricool (nunca borrar) y subirlo por Buffer si hay cupo.
- Reparto desde el 1/12/2026 (para no llegar al cupo de ninguna herramienta): **todas las stories** de Instagram salen por el publicador propio (`"via": "publicador"` en `calendario.json`); **Buffer solo reels y posts** de Instagram; **Metricool solo TikTok** (desde el 31/12 TikTok se alterna entre Buffer y Metricool, ver arriba). Rutinas que disparan el publicador: 13:02, 18:02, 19:33, 20:17, 20:33, 21:03 y 22:33. No cargar stories en Buffer.

## Cierre 21 al 27/12/2026
- El local cierra del lunes 21 al domingo 27/12 y vuelve el lunes 28 a las 20:00. Esos días solo salen los reels de prueba "reel-prueba-vuelta-*" (21:00) y "reel-prueba-ia-*" (13:00), por el publicador, más su versión en TikTok, para sumar seguidores: dicen "volvemos el 28 con promos exclusivas para seguidores" sin detalles (la promo y cómo se comunica la maneja el usuario). Nada más en ninguna herramienta (tampoco desde los borradores de Metricool). Lo que estaba quedó en `publicador/pausado-21-27-dic.json`, en borradores de Buffer y en borradores de TikTok en Metricool. El sorteo pasó al 28/12 (cierra el domingo 3/1 a las 23:59).
- Lanzamiento "Una cosa de locos" (pedido del usuario 21/12): en la semana cerrada, variando días y horarios, stories y reels de prueba dicen "A la vuelta se viene UNA COSA DE LOCOS · Esperá la sorpresa del lanzamiento". Hay una story por día del 22 al 27 (`story-cosa-de-locos-*`, por el publicador), la frase va en el caption de todos los reels de prueba del 22 al 27 (también en su versión TikTok) y en pantalla solo como placa final misterio de 2,6 s al terminar el reel (la story del día con zoom lento, como en ia-22): nunca escrita sobre una burger que se vea. Imágenes del lanzamiento: siempre la burger en sombra, tipo misterio (`publicador/video-ia/misterio/silueta.jpg`). No publicar ni escribir en el repo qué lleva el producto antes del 28. No dar detalles de qué es: la sorpresa la maneja el usuario. "Una cosa de locos" es un producto nuevo que NO lleva guacamole: no poner la frase junto a la Mexicana ni a otra burger que se pueda confundir con el lanzamiento (aclarado por el usuario 22/12).

## Cierre 30/12/2026 al 1/1/2027
- Pedido del usuario (29/12): el local cierra miércoles 30, jueves 31 y viernes 1/1 y reabre el sábado 2/1. Esos días no se publica nada en ninguna herramienta (publicador, Buffer ni Metricool/TikTok).
- Lo que estaba programado para el 30/12 quedó en `publicador/pausado-30-dic-1-ene.json` y el TikTok del 30/12 en borrador de Metricool. Reprogramar solo con OK del usuario (el reel de la presentadora dice "hoy 30% OFF").
- Reprogramados con OK del usuario (30/12) para el sáb 2/1: `reel-prueba-no-para-cualquiera-30-dic` 13:00 y `reel-persona-ia-30-dic` 19:00 (caption "Arrancamos el 2027…", promo 30% OFF + papas sigue el sábado; TikTok en Metricool a las 19:00).
- Única excepción aprobada: la story `story-volvemos-sabado-2` (regreso postergado al sábado 2 + feliz año nuevo), mié 30 13:00 y jue 31 20:00 por el publicador.

## Decisiones del 23/12/2026 (chat de estrategia)
Mandan sobre lo anterior si algo choca.
- Canal siempre **faceless o con personas creadas por IA** (pedido del usuario). Nunca pedirle que salga a cámara ni que narre, ni mostrar empleados. Reemplaza el "sin avatares" de `brand-profile.md`.
- La comida sigue saliendo solo de fotos reales nuestras. La persona de IA presenta: no se hace pasar por clienta ni da reseñas. Esas piezas llevan la etiqueta de IA.
- Instagram @toros.smash quedó vinculada a la página de Facebook "Toro's Smash Burgers".
- Competidores cargados en Metricool (fijos en el plan gratis): @salvaje.burger, @rustico_bb, @cdhbahiablanca, @happen_burgerjoint y @madd.burgers. Están en la marca 9138484; el conector de Metricool sigue en la 7373783 (solo TikTok), así que esos datos se miran en la web.
- Falta ampliar los permisos del token `IG_TOKEN` (`pages_show_list`, `pages_read_engagement`, `business_management`) para que ande "Medir referentes". Lo hace el usuario.
- Propuesta para la vuelta, cada pieza **pendiente de aprobación del usuario**: dom 27/12 19:00 reel normal de misterio (`reel-manana-cosa-de-locos-27-dic.mp4`), lun 28/12 19:00 reel del lanzamiento, mié 30/12 19:00 reel con persona de IA. No programarlas ni armar otras para esos horarios sin su OK.

## Cuando algo no sale
- Buscar siempre primero una opción gratuita (pedido del usuario, 15/12/2026). Ejemplo: video con IA desde Hugging Face (espacio Wan 2.2, token gratis ya guardado en el entorno) en vez de APIs pagas.
- Antes de decir que algo no se puede, buscar y probar otras vías: otra herramienta o conector, otra forma de armarlo, otra fuente, o pedir un dato puntual. Ejemplo: el plugin Social Media Skills no se podía instalar desde la app y se instaló copiando sus skills al proyecto.
- Solo si todas fallan, decirlo explicando qué se probó y qué falta.
- Esto no incluye esquivar bloqueos de permisos o de seguridad: esos se le avisan al usuario para que decida.

## Contenido
- Horario de apertura: **20:00** (desde el 19/12/2026, antes 19:30). Usarlo en captions, CTAs y piezas nuevas. No anunciar el cambio como novedad: solo poner el horario correcto.
- Días de la semana y burgers (aclarado por el usuario 15/12/2026): lo único que no va es que parezca que un día tiene una burger asignada, como un menú fijo semanal. Motivo: si ese día no hay stock queda mal, o parece que es la única para pedir.
  - No va: "Miércoles de Alemana", "Viernes de cheddar", "Los jueves, Gourmet", ni una grilla donde cada día de la semana sale siempre la misma burger.
  - Sí va (el día marca el momento y la burger es una sugerencia): "Mitad de semana, puro cheddar 🧀 Elegí la tuya", "Jueves de antojo 🔥 ¿Ya probaste la Gourmet?", "Sábado de juntadas: ¿sumás la Alemana al combo?", "Llegó el finde: más queso, más bacon". Cualquier día se puede mostrar una, varias o todas.
  - No ser más estricto que esto: no frenar piezas ni sacar nombres de burgers solo porque aparecen junto a un día.
- Nuestra smash es jugosa y grande: no decir que es finita ni comparar contra hamburguesas gruesas o grandes (nada de "la gruesa está sobrevalorada").
- Se pide solo por PedidosYa: no nombrar Rappi ni Uber Eats en ninguna pieza ni caption (desde 13/12/2026; reemplaza lo que diga la skill toros-instagram-contenido).
- Se puede nombrar Bahía o Bahía Blanca en la imagen o el video (confirmado 13/12/2026); esto reemplaza la regla vieja de la skill toros-instagram-contenido que decía no nombrar la ciudad en las piezas.
- Usar siempre el día o el momento de la semana como gancho: arranque de semana, mitad de semana, fin de semana, día de juntada; y los combos: combo para compartir, combo con descuento.

## Música de los Reels
- Desde la semana del 14/12/2026 usar `musica/funky-chunk.mp3` ("Funky Chunk", Kevin MacLeod, CC BY 4.0) con su crédito en el caption.
- `musica/happy-bee-surf.mp3` sigue aprobado para los tramos que le quedan libres.
- Para los próximos Reels (lo nuevo que se arme desde ahora) usar `musica/acid-jazz-restaurant.mp3` ("Acid Jazz Restaurant", Alex Morgan, Free Music Archive, CC BY 4.0), elegida por el usuario, alternando con los otros temas para que no suene siempre igual. Lo ya programado no se cambia.
- Ver `musica/CREDITOS.md` para la licencia, el crédito exacto de cada tema y los tramos ya usados; no repetir inicios dentro de un mismo tema.

## Skills de Social Media Skills
- Las 106 skills del paquete Social Media Skills (MIT, social-media-skills/skills) están en `.claude/skills/`. Usarlas como guía de estrategia y escritura.
- Donde digan que se publica con WoopSocial, publicar según el reparto de este archivo (publicador propio, Buffer, Metricool).
- Las skills de generación con IA (nano-banana, flux, veo-3, kling, runway, luma, heygen, synthesia, ai-video, ai-image-editing, etc.) no se usan para mostrar comida: siempre fotos y videos reales.
- La ficha de marca está en `brand-profile.md` (raíz del repo): las skills la leen antes de escribir.
- Antes de un gancho o reel nuevo, leer también `.claude/skills/ganchos-reels/SKILL.md` (reglas propias de Toro's).

## Sorteos
- El ganador lo gestiona el equipo por WhatsApp: no recordarlo ni anunciarlo.
