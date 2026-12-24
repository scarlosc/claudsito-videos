# Claudsito: guía de producción

Canal de humor familiar mexicano. Claudsito es un tamal con problemas muy humanos.
Personajes: Claudsito, la tía Concha (concha rosa con lentes), el tío (jarrito con bigote), el primo del refri.

## Reglas
- Vertical 1080x1920, 30 fps. Gancho en los primeros 2 segundos. Final con pregunta o gag que invite a repetir.
- Capítulos de serie: 61 a 75 s (TikTok pide más de un minuto para pagar). Gags sueltos: 25 a 40 s.
- Todo original: sin música, personajes, marcas ni guiones de terceros.
- Sin personas reales, política, religión, enfermedades como gancho, ni chistes crueles.
- Nunca decir que ganó una opción sin votos reales en `series.json`.

## Taller
- `motor/claudsito.py`: personajes, globos, textos, barra, `hoja()` (cuadros de revisión) y `video()` (render).
- `motor/sonido.py`: instrumentos y mezcla. `motor/voces.py`: narrador y personajes (Kokoro; instrucciones de descarga adentro).
- Ejemplos: `episodios/2026-12-25` (gag) y `episodios/toper-01` (serie con narrador y voto A/B).
- Preparación: `pip install --break-system-packages cairocffi kokoro-onnx soundfile opencv-python-headless scipy`; copiar `motor/fuentes/*.ttf` a `~/.fonts` y correr `fc-cache -f`; variable `KOKORO` = carpeta del modelo.
- Siempre: hoja de cuadros, revisarla, corregir textos encimados y luego un solo render.
- Los videos van en la raíz del repo; enlace: `https://raw.githubusercontent.com/scarlosc/claudsito-videos/main/ARCHIVO.mp4`

## Calendario de ideas
- 26 dic: El recalentado, día 2 (la comida ya habla)
- 27 dic: El tóper perdido, cap. 2 (según votos)
- 28 dic: Día de los Inocentes: el tío jura que ya arregló la luz
- 29 dic: Propósitos de año nuevo contra la realidad
- 30 dic: El tóper perdido, cap. 3
- 31 dic: Las 12 uvas, versión caos
- Después: alternar serie A/B y gags; repetir lo que mejor retenga según métricas.
