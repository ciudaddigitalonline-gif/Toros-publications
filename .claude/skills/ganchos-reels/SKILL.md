---
name: ganchos-reels
description: Escribir ganchos y guiones de Reels/TikToks cortos para Toro's Smash Burgers y testearlos con Reels de prueba (Trial Reels) para sumar seguidores nuevos. Usar al armar cualquier Reel nuevo, al planear reels de prueba o al analizar por qué un reel no rindió.
---

# Ganchos y Reels de prueba: Toro's Smash Burgers

Objetivo: sumar seguidores **sin publicidad**. Lo que hasta ahora sumó fue pago; lo orgánico está en ~60–100 de alcance por día y los reels de prueba hechos solo con fotos llegaron a 2–3 personas. El gancho y el primer segundo son lo que hay que mejorar.

Nuestra smash es **jugosa y grande**: nunca usar ganchos que hablen de medallón finito o que desprecien las hamburguesas grandes o gruesas.

Leer también `brand-profile.md` (raíz del repo). Mientras no se confirme si se puede nombrar la ciudad en pantalla, los ganchos de tipo "Local / Bahía" van en el caption, no en la imagen.

Respetar siempre CLAUDE.md: fotos reales, nada de comida con IA, días de la semana sí pero nunca una burger atada a un día, crédito de la música en el caption, La Alemana solo por PedidosYa sin descuento.

## 1. Reglas del primer segundo
- **Frame 1 = la toma más apetitosa**: primer plano, queso chorreando, corte al medio, plancha humeando. Nunca logo, nunca placa con texto sola, nunca fade desde negro.
- **Movimiento desde el frame 0**: zoom rápido (no lento), corte o paneo. Si es foto, zoom de 1.0 a 1.15 en el primer segundo, no en 3.
- **Texto del gancho ≤ 7 palabras**, grande, arriba del centro (zona segura: entre 250 y 1350 px de alto en 1080×1920). Visible desde el frame 0, no aparece animado tarde.
- **Duración total 6–9 s**. Que el final empalme con el inicio (loop) para sumar repeticiones.
- **Hablarle a quien no nos conoce**: el gancho no puede necesitar saber qué es Toro's.

## 2. Tipos de gancho (con ejemplos para Toro's)
Usar uno por reel. Variar el tipo entre pruebas, no solo las palabras.

| Tipo | Ejemplos |
|---|---|
| Local / Bahía | "La smash más pedida de Bahía" · "Si sos de Bahía y no la probaste…" · "Bahía Blanca, esto es para vos" |
| Curiosidad | "Por qué la aplastamos contra la plancha" · "El secreto está en los primeros 30 segundos" · "Esto no lo hace cualquier hamburguesería" |
| Promesa visual | "Mirá lo jugosa que es esta smash" · "Así se ve una smash de verdad" · "Contá las capas de cheddar" |
| Proceso / ASMR | "Escuchá esto 🔊" · "Mirá cómo se forma la costra" · "De bolita de carne a esto" |
| Pregunta directa | "¿Doble o triple?" · "¿Cheddar o bacon? Elegí una" · "¿Con quién la compartís?" |
| POV / situación | "POV: es viernes y ya pediste" · "Cuando tu amigo dice 'pedimos algo?'" · "Lunes, arrancá la semana con esto" |
| Número / lista | "3 cosas que hacen una smash de verdad" · "1 burger, 2 medallones, 0 culpa" |
| Desafío | "No la mires si tenés hambre" · "Aguantá sin pedir una 😏" · "Te reto a comerla sin manchar" |
| Prueba social | "La que más se repite en los pedidos" · "La que nos piden todos los findes" |

Evitar: "¡Hola!", "Nuevo en Toro's", nombre de la marca al principio, ganchos que solo entiende un seguidor, clickbait que el video no cumple.

## 3. Estructura del Reel (6–9 s)
1. **0–1 s**: gancho visual + texto (sección 1).
2. **1–5 s**: la promesa cumplida: 2–4 tomas cortas (≤1,2 s cada una) que muestren lo que dijo el gancho.
3. **5–8 s**: remate con la burger completa + CTA corto en pantalla: "Seguinos para más 🍔" o "Pedila hoy · 19:30" (no los dos).
4. Último frame parecido al primero para el loop.

Video real de cocina rinde mucho más que fotomontaje. Si hay clips nuevos del equipo (Drive), priorizarlos siempre.

## 4. Caption
- Primera línea = segundo gancho (no repetir el texto de pantalla).
- Incluir palabras que se buscan: "hamburguesas Bahía Blanca", "smash burger", "delivery Bahía".
- Cerrar con una pregunta que invite a comentar.
- Crédito de la música (ver `musica/CREDITOS.md`).
- 3–5 hashtags máximo y locales: #bahiablanca #smashburger #hamburguesas.

## 5. Protocolo de prueba A/B con Trial Reels
1. Elegir **un cuerpo de video** (mismas tomas, misma música, mismo tramo) y **3 ganchos de tipos distintos** (sección 2).
2. Armar 3 versiones que solo cambien el frame/texto del primer segundo y la primera línea del caption.
3. Cargarlas en `publicador/calendario.json` como REEL con `"via": "publicador"` y `"prueba": true`, a la misma hora (13:00) en 3 días seguidos.
4. Medir a las 72 h de cada una (Metricool, campos IGRE): alcance, reproducciones, tiempo medio de visualización, retención, compartidos, y seguidores ganados ese día.
5. **Ganador** = mayor alcance con retención ≥ 60 %. Si ninguno pasa de 50 de alcance, el problema es el cuerpo del video (fotos), no el gancho: pedir video real antes de seguir probando ganchos.
6. Al ganador: repetirlo con otra burger y otro tramo de música, y publicarlo también en TikTok (versión 1.2x).
7. Anotar cada prueba en `publicador/pruebas-ganchos.md`: fecha, id, tipo de gancho, texto, métricas, veredicto. Leer ese archivo antes de proponer ganchos nuevos para no repetir lo que ya perdió.

## 6. Checklist antes de programar
- [ ] Frame 1 es primer plano con movimiento, sin logo.
- [ ] Texto del gancho ≤ 7 palabras, legible desde el frame 0, en zona segura.
- [ ] Duración 6–9 s y loop.
- [ ] Ninguna burger atada a un día.
- [ ] Crédito de música en el caption y tramo anotado en `musica/CREDITOS.md`.
- [ ] Prueba registrada en `publicador/pruebas-ganchos.md`.
