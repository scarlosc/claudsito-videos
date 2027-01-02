# Claudsito: guía de producción

Canal de humor familiar mexicano. Claudsito es un tamal con problemas muy humanos.
Personajes: Claudsito, la tía Concha (concha rosa con lentes), el tío (jarrito con bigote), el primo del refri.

## Direccion del dueño (26 de diciembre; manda sobre TODO lo demas, tambien sobre el Radar)

Pedido del 31 de diciembre (lo mas nuevo, manda si choca con lo de abajo):
- APROBADO (31 dic, noche): "justo asi quiero las animaciones". El estilo de episodios/prueba-3d-cafe es el estandar para los videos nuevos. En los largos: 3D al menos en el arranque y las escenas clave.
- Le gusto la animacion 3D tipo plastilina (31 dic): usarla en los largos. Ve en Memo el personaje o formato con mas potencial. Ejemplo de codigo: episodios/prueba-3d-cafe.
- Cada video atrapa desde el segundo 1 con movimiento y curiosidad (nunca miedo por el protagonista) y no deja de moverse hasta el final.
- Animacion dinamica, atrevida, divertida y amigable; para toda la familia. Datos veraces. La animacion y la voz son lo mas importante.
- Como referencia solo canales o videos con 1 millon de vistas o mas. Se toma la estructura, nunca se copia.
- Miniaturas de los largos: calidas, que parezcan hechas por una persona, con un "¿Que pasaria si...?" claro. Revisar tambien sus primeros segundos.
- Analizar metricas siempre: que falla, que funciona y que se deja.
- LA RETENCION ES LO PRIMERO (1 de enero de 2027, sus palabras: "lo primordial es tener la mejor retencion posible"). Antes de animar, cada guion pasa esta lista:
  1. Cortos: 20 segundos como meta, no mas de 25. Si una linea se puede quitar y se entiende igual, se quita.
  2. Cuadro 1 ya con el caos y con el titulo que dice la premisa.
  3. Algo nuevo que ver cada 1 a 2 segundos. Cero silencios, salvo uno a proposito justo antes del remate.
  4. Lo del final se ve desde el principio (la puerta, el objeto, el personaje) sin explicarlo.
  5. El ultimo segundo conecta con el primero, para que se repita.
  6. Largos: despues de prometer el problema, lo siguiente es accion. Nunca "primero, calma" ni pensar o recordar en voz alta: ahi se fue la gente en "Otra vez 1 de enero". La primera prueba de la premisa sale antes del minuto 1.
  Ejemplo: `episodios/qps-lo-perdido`.
Sus palabras: "Dale cierre a ambas y de mientras haremos datos curiosos con Claudsito con gancho y ocasionalmente una serie, para que no nos pase lo mismo" (tener muchas historias abiertas).
- **Formato base: DATOS CURIOSOS con Claudsito.** Por lo menos uno de los dos videos de cada dia. Ver su receta abajo.
- **El otro video del dia:** el final de serie que toque, un corto chistoso, una historia que termine en el mismo video, u otro dato curioso de tema y forma distintos.
- **Series, solo de vez en cuando.** Una abierta a la vez y maximo dos partes. No abrir ninguna nueva mientras siga abierta El toper o La silla seis. Un dilema A/B que deje la historia en suspenso cuenta como serie.
- **Que detenga el dedo (29 de diciembre, sus palabras: "tiene que ser algo que te atrape, que pare el scroll").** Descarto tres cortos (Doce fotos, ¿Rojo o verde?, Le toco a Bolillo) porque arrancaban tranquilos, con el personaje parado en la sala. El primer cuadro ya esta a la mitad del problema: algo absurdo, chistoso o de tamaño imposible, en primer plano y con movimiento. **Pero nunca tetrico:** ese mismo dia descarto "Te tragaron vivo" por eso. Nada de que se coman a Claudsito, visceras ni encierros; atrapar con risa o curiosidad, no con miedo. No usar la sala ni un personaje quieto como primera imagen.
- **Cortos y largos son dos cosas distintas (29 de diciembre, sus palabras: "los videos largos van a tratar de que pasaria si, los videos cortos van a tratar de datos curiosos").** Los cortos siguen con Claudsito y datos curiosos. Los largos son para YouTube, horizontales, de 8 minutos o mas, sin Claudsito, con miniatura que enganche. Ver "Largos" abajo.
- Esta seccion solo cambia si el dueño lo pide.

## Metodo de variaciones (pedido del dueño, 31 de diciembre)
- De un reel de referencia tomo el metodo, no la historia: ver que ganchos ya jalaron, hacer muchas variaciones, tirar las flojas y quedarse con las buenas.
- Pasos: 1) mirar videos de 1 millon o mas y anotar solo la estructura; 2) escribir unos 12 arranques para el mismo video; 3) darles puntos de 0 a 2 en: pleito desde el cuadro 1, se entiende sin sonido, imagen absurda, deja una pregunta, sale Claudsito o un familiar; 4) animar los 2 o 3 mejores sobre un solo cuerpo; 5) el dueño elige.
- Se publica UNA version. A las 48 horas se ve cuantos se van antes de 3 segundos. Si se va mas gente que en los demas, se prueba otro arranque una semana despues; si jala, se hacen mas con esa forma. No publicar las tres seguidas: es el mismo video.
- Los puntos son criterio nuestro, no una prediccion de vistas.
- Ejemplo: `episodios/toalla-visitas` (`VAR=A|B|C` elige el arranque; `voz.py` transcribe cada linea y descarta tomas mal dichas). Piezas nuevas: fondo `bano`, `toalla`, `laser`, `altar`, `colgado`, `sirena`, `vel`.

## Formato base: DATOS CURIOSOS CON CLAUDSITO
- 15 a 35 segundos, estetica de `motor/cine.py`, voz `dilema`, un plano nuevo cada 1 a 2 segundos. Claudsito vive el dato: se mete en la cosa, le pasa a el o lo descubre por las malas. Nunca es un presentador que lee.
- Gancho en los primeros 2 segundos: imagen absurda mas una frase que contradiga lo que uno cree ("El chile no quema: le miente a tu lengua"). Debe ser verdad tal como se dice, sin exagerar.
- Orden: gancho, por que pasa en una o dos frases, un segundo dato todavia mas raro antes del segundo 15, remate chistoso y pregunta natural.
- Un solo tema por video. Datos de la vida diaria mexicana primero: cocina, casa, cuerpo, animales, fiestas.
- **Comprobar cada dato en dos fuentes serias** (universidad, museo, institucion, revista cientifica o prensa reconocida) y anotarlas en el guion.py del episodio. Si las fuentes no coinciden o el dato es leyenda, no se usa o se dice que es mito. Nada de consejos medicos ni retos peligrosos; si hay riesgo, el cuidado se dice en el video.
- Variar la forma: por dentro de la cosa, contrarreloj, juicio, mapa, "lo que nadie te dijo de...", mito contra realidad. No repetir la misma plantilla dos dias seguidos.

### Ideas de datos curiosos (comprobar antes de usar)
- El bolillo para el susto: ¿sirve o es mito? (con Bolillo muy ofendido)
- Por que la cebolla te hace llorar: Claudsito la corta y ella se defiende.
- Dentro de una palomita: la gota de agua que la hace explotar.
- Por que se te arrugan los dedos en el agua (no es que se remojen).
- Por que la menta se siente fria sin estarlo: otro mentiroso, primo del chile. (esperar unas dos semanas; comprobar)
- Por que tu voz grabada te suena horrible: Claudsito oye su propio audio en el chat familiar. (comprobar)
- Por que se infla la tortilla en el comal: Claudsito adentro, como en un globo.
- El olor a tierra mojada: tu nariz lo detecta en cantidades ridiculas.
- Bostezos que se contagian, hasta a los perros. (con Bolillo)
- Que tan viejo es el tamal: Claudsito busca a sus antepasados.
- Por que el recalentado sabe mejor al dia siguiente: el primo sigue en el refri y lo explica con la boca llena.
- Por que hay algo escondido en la rosca: de la haba al muñeco, con el tio tragandose la prueba. Solo historia de la costumbre, sin religion. (2 al 5 de enero)

## Largos: ¿QUE PASARIA SI...? (YouTube, 1920x1080, 8 minutos o mas)
- Motor `motor/largo.py` (personas, sala, cocina, cuarto, calle, noche, vacio, utileria). Ejemplo completo: `episodios/largo-otra-vez-enero` (guion con escaleta, `video.py`, `miniatura.py`). Aqui no sale el tamal ni su familia.
- Historia original en segunda persona ("tu"), una sola premisa imposible que cae en una vida normal: primero ventajas, luego la regla que cobra, luego algo que importa de verdad. Un giro cada 30 a 60 segundos y una pregunta abierta desde el primer minuto.
- Primer cuadro ya a la mitad del problema. Un plano nuevo cada 2 a 4 segundos. Nada tetrico.
- Los datos reales que aparezcan se comprueban en dos fuentes y se anotan en el guion.py. No copiar guiones de otros canales.
- Miniatura: una cara grande asustada y una sola idea que se entienda en chico, con cuatro palabras o menos.
- **La tarea diaria NO hace largos.** Se trabajan con el dueño.
- Dos completos de ejemplo: `episodios/largo-dormir-un-ano/video.py` (de ahi salen E, S, Y, nota, espejo, coche, multitud) y `episodios/largo-otra-vez-enero/completo.py`.
- Armar un largo tarda de 25 a 40 minutos: correrlo con nohup. Si se corta, `SIGUE=1 python3 .../video.py salida.mp4` aprovecha las escenas ya hechas (quedan como `_salida_N.mp4`). Cada salida usa sus propios archivos.
- GitHub no acepta mas de 100 MB: el archivo para publicar se recodifica a 1230 kbps en dos pasadas (unos 94 MB en 9 minutos).
- Letreros: que no se encimen con el subtitulo (y=985 en horizontal; deja libre de 930 a 1040).

## Formato de moda: EN ESTE PUEBLO TODOS... MENOS YO (visto el 29 de diciembre)
- Animacion con una regla absurda y alguien que no la cumple. En YouTube en español habia ese dia cortos de 1 a 4.7 millones, uno de ellos con un dia de publicado, y largos de 30 minutos ("Nadie puede bañarse, excepto yo") de 3.5 a 6.6 millones.
- Lo nuestro: Claudsito es el que no cumple, la regla sale de la casa mexicana (toper, tapa, chancla, tortillas) y hay un estribillo que se repite ("¿Y mi toper?"). El remate le da la vuelta y regresa al principio.
- No usar el "huss", ni Roblox, ni historias, voces o personajes de otros.
- Ejemplo: `episodios/en-este-pueblo-toper` (41 s; `tia` con seis colores, fondo `plaza`, `gallo`, `kar`). `motor/estira.py` alarga frases y hace cantar al gallo.
- Las modas se acaban rapido: hacer dos o tres en la semana, medir a las 48 horas y dejarlo si no jala.

## Formato nuevo en prueba: AYUDA A... (pedido del dueño, 29 de diciembre)
- Salio de un reel de referencia con mucha vista. Se usa la formula, nunca la historia, el personaje, el dibujo ni la voz de ese reel.
- Un pobre con nombre en una situacion que da pena ajena y se entiende en 3 segundos; numeros exactos; los likes le desbloquean cosas (metas alcanzables: 100, mil, 10 mil); si sigues la cuenta sales en la historia; el comentario con mas likes decide que pasa; fecha limite.
- Ritmo: un corte cada segundo y medio, colores de dia, `kar` (palabra por palabra) y voz `animado` mas `motor/viva.py` (agranda las subidas y bajadas). Ejemplo: `episodios/memo-chambelan` (33 s).
- Si se publica, HAY que cumplir la parte 2 con el comentario real. No inventar likes ni comentarios. En Facebook, texto propio sin pedir likes.
- Aprobado por el dueño el 29 dic: Memo sale el domingo 3 de enero a las 18:00 en las cuatro redes. **La parte 2 debe salir el domingo 10 de enero** (la fiesta es "en siete dias"), con el comentario real que tenga mas likes y los likes reales. La tarea diaria no la publica sin su visto bueno.

## Radar: que hacemos ahora (lo actualiza cada mañana la tarea "Radar de canales"; manda sobre el resto de la guia, menos sobre "Direccion del dueño")
Actualizado: 2 de enero de 2027.

**Antes de escribir o programar.** Leer en el proyecto claude/como-publicamos.md (limites del programador), claude/marca-claudsito.md (historia cerrada, un familiar por video, nada de A/B) y claude/videos-largos.md. Lo programado se revisa en Metricool: el "Calendario de ideas" de abajo quedo viejo.

**Mezcla del dia.**
- Hoy salen "La pesa del primo" (12:00) y "Tu voz en los audios" (18:00). Ya estan programados: no moverlos ni repetirlos. Revisar que salgan en las cuatro redes: YouTube suele fallar por la tarde.
- "La toalla de las visitas" no entro a YouTube. La sube el dueño a mano: recordarselo, no reprogramarla ni gastar otro lugar del mes.
- Ocupado hasta el 7 de enero a las 12:00. Libres: 6 y 7, a las 18:00. Los lugares del mes son pocos: no llenarlos por llenar. Apartar uno para la parte 2 de Memo (10 de enero).
- El corto "¿Que pasaria si...?" de vida diaria ya esta hecho y espera al dueño. No producir otro hasta leer como le va.
- Un video = una sola publicacion con las cuatro redes. Estilo nuevo: 3D tipo plastilina, como episodios/prueba-3d-cafe.
- Prueba principal: un dato por personaje. Se compara a las 48 horas de cada uno. No declarar ganador antes del 8 de enero, a las 12:00.

**Hacer mas**
- Arranque como el de "Otra vez 1 de enero": personaje de cuerpo entero en pleno caos, cosas volando y tres imagenes distintas en los primeros 6 segundos. La premisa se entiende con la primera frase.
- Historia que se resuelve en el mismo video y termina con algo que uno quiera hacer o decirle a alguien.
- Regla sagrada de la casa, como en la toalla: un objeto que nadie puede tocar, alguien lo toca y la tia explota. La regla se dice en la primera frase; despues, puro pleito en dialogos cortos y un remate. De 14 a 20 segundos. Es una pista, no una regla: un objeto distinto por video y no mas de uno por semana hasta confirmarlo.

**Hacer menos**
- Temas de Año Nuevo: ya se acabaron. Contar o enseñar muchos objetos sin que nadie se pelee (47 topers). Datos sueltos de un objeto sin pleito ni culpable: el cuete fue el mas flojo.
- Cortos que se quedan a medias y mandan al video largo para saber el final. El corto se cierra; el largo se enlaza aparte.
- Dilemas A/B, arranques que resumen lo anterior, moralejas largas, marcas o personajes ajenos. Otro "En este pueblo" antes de leer el del 4 de enero. Mas rosca.

**Ya hechos, no repetir:** 12 uvas, deseos al pie de la letra, chile, cafe, tu voz en los audios, celular en arroz, sana sana, la pesa del primo, cara de culpa y llegada de Bolillo, rosca, cuete, 47 topers, el toper del pueblo, la toalla, dormir un año, otra vez 1 de enero.

**Textos por red**
- Un solo texto para las cuatro redes: sin "comenta", "vota", "comparte" ni "mandaselo a". Cerrar con una pregunta natural que señale a alguien. En YouTube, si la premisa es un "¿Que pasaria si...?", que el titulo empiece asi. Etiqueta de IA puesta en Instagram y TikTok.

**Ideas nuevas**
- HECHO, por aprobar (no repetir ni programar sin visto bueno): "Todo lo perdido vuelve hoy", `Todo_lo_perdido.mp4`. Trae al tio en 3D (`tio` en `episodios/qps-lo-perdido/escenas.py`), calcetines, control, tijeras, puerta y bolsa de hielo.
- La vajilla buena: lleva años guardada para una ocasion especial y Claudsito sirve ahi su cereal. Mismo molde que la toalla, otro objeto. (proximo por proponer; con visto bueno del dueño)
- La tanda de la tia Concha: a Claudsito le toco el ultimo numero y persigue a la tia por toda la casa. (enero)
- Dos de febrero: todos quieren tamales y Claudsito se disfraza de lo que sea. (28 de enero al 1 de febrero; sin religion ni rosca)

## Reglas
- Vertical 1080x1920, 30 fps. Gancho en los primeros 2 segundos. Final con pregunta o gag que invite a repetir.
- Capítulos de serie: 61 a 75 s (TikTok pide más de un minuto para pagar). Gags sueltos: 25 a 40 s.
- Todo original: sin música, personajes, marcas ni guiones de terceros.
- Sin personas reales, política, religión, enfermedades como gancho, ni chistes crueles.
- Nunca decir que ganó una opción sin votos reales en `series.json`.

## Taller
- Primera imagen con texto de curiosidad y remate con culpable al final: ejemplo `episodios/topers-sin-tapa` (piezas `topo`, `tapa`, `pila`, `alacena`).
- `motor/familia.py`: el primo fuerte (`primazo`), muñeco, rosca, cuchillo, coladera, `portada()` (portada con rayos y titulo) y `voces_en()` (cada linea entra en su segundo). Ejemplos de corto casi sin palabras: `episodios/rosca-bomba` y `episodios/rosca-bolillo`.
- Renderizar un video a la vez: dos al mismo tiempo se pisan los archivos temporales.
- `motor/claudsito.py`: personajes, globos, textos, barra, `hoja()` (cuadros de revisión) y `video()` (render).
- `motor/sonido.py`: instrumentos y mezcla. `motor/voces.py`: narrador y personajes (Supertonic 3; instrucciones de descarga adentro).
- Ejemplos: `episodios/2026-12-25` (gag) y `episodios/toper-01` (serie con narrador y voto A/B).
- Preparación: `pip install --break-system-packages cairocffi sherpa-onnx opencv-python-headless scipy`; copiar `motor/fuentes/*.ttf` a `~/.fonts` y correr `fc-cache -f`; descargar el modelo de voz como dice `motor/voces.py`.
- Siempre: hoja de cuadros, revisarla, corregir textos encimados y luego un solo render.
- Los videos van en la raíz del repo; enlace: `https://raw.githubusercontent.com/scarlosc/claudsito-videos/main/ARCHIVO.mp4`

## Formato DILEMA A/B (elegido por el dueño el 24 de diciembre)
Ejemplo a seguir: `episodios/dilema-jarron` con `motor/cine.py`.
- Desde el 26 de diciembre ya no es el formato base: ahora lo son los datos curiosos. Los dilemas entran de vez en cuando.
- TODOS los videos nuevos usan esta estética, incluidos gags y capítulos de serie.
- Claudsito es siempre el protagonista: el "tú" de la historia es él y sale en la mayoría de los planos. Los demás personajes giran a su alrededor.
- 25 a 35 segundos. El narrador le habla al espectador de tú ("Rompiste el jarrón de tu abuela").
- El problema se ve en el primer segundo. Un plano nuevo cada 1 a 2 segundos: 15 a 20 planos.
- Estructura: metida de pata, por qué importa, un inocente paga, qué pierdes si hablas, qué pasa si callas, "¿qué haces?", A, B y cierre con una pregunta natural.
- Las dos opciones deben costar algo. Si una es obvia, cambiar el guion.
- Primeros planos con cejas y ojos exagerados, fondos con textura (`fondo`), luz y viñeta, cámara en movimiento (`cam`), barridos entre planos (`barrido`).
- Subtítulos de 1 a 3 palabras en y=1430. Nunca tapar caras: revisar la hoja de cuadros.
- A naranja, B turquesa, pantalla dividida al final.
- Fondos nuevos cuando la historia lo pida (escuela, tienda, camión, cocina): agregarlos a FONDOS. No repetir siempre la sala.
- Historias propias. No copiar guiones, personajes, dibujos ni la voz de otras cuentas.
- Cada dilema se entiende solo; no depende de votos anteriores. Un capítulo 2 solo si el dueño dice qué opción ganó.
- Voz: `dilema` en `motor/voces.py` (la 2: grave, cercana y con entonación). El dueño pidió que suene lo menos robótica posible: `guion_voz` graba 8 tomas por línea y elige la más viva; en la mezcla usar siempre `m.habla` (voz seca, sin eco), nunca `m.e` para voces. Si el dueño manda una grabación suya o de un servicio de voz, esa tiene prioridad.
- Voz del canal: el dueño quiere narrar a Claudsito con SU PROPIA VOZ (26 de diciembre). Mientras no mande grabaciones se usa la voz 2. Cuando mande una, tiene prioridad: se limpia, se corta por líneas y la animación se ajusta a ella. Nunca subir sus grabaciones a este repositorio, que es público. Plan B: Isaac, de ElevenLabs (`SJwqr0n8lWUMmoDZMkDN`), solo si el dueño contrata un plan con licencia comercial. Los personajes conservan sus voces.
- Personajes: además de los de siempre, Bolillo (perro-pan), la abuela molcajete y el abuelo tejolote (sombrero y bigote).
- Cuando hay ganadora real, la parte 2 abre con "Ganó la A/B" en grande, resume el problema en una frase y trae un giro nuevo. Ejemplo: `episodios/dilema-jarron-2`. En la historia del jarrón, el original de la boda lo rompió la abuela hace 20 años y el abuelo no sabe.

- Más ejemplos con esta estética: `episodios/recalentado-1b` y `episodios/toper-01b`. Para episodios nuevos usar `guion_voz`, `montar` y `correr` de `motor/cine.py`.
- Fondos listos: sala, patio, puerta, boda, ficha, cocina, comedor, refri_in, tienda, calle, entrada. Utilería lista: refri, toper, toper_tia, bote, romeritos, telefono, chancla, reloj, jarron, mesa, insignia. Remates listos: duda, opcion, remate.
- Ejemplos de FINAL de serie: `episodios/dilema-jarron-3` y `episodios/recalentado-final` (los dos siguen la A, que gano de verdad); piezas compartidas en `motor/finales.py`. En el del jarron hay utileria nueva: lupa, lampara de interrogatorio, taza de peltre, ropero, jarron pegado y Bolillo dormido adentro.
- Ejemplo de DATO CURIOSO: `episodios/dato-chile` (21 s, forma "los dos mentirosos", con el tio de culpable y cierre que enlaza con el inicio). Utileria nueva: fuego, chile, pajaro, lengua, salsa, termometro, casco de bombero, espuma. En `FR` se anclan los subtitulos a las pausas reales de la voz.
- Ejemplo de CORTO DE ALBUM: `episodios/doce-fotos` (24 s; doce fotos de 1.1 s al ritmo de una cumbia, y en todas sale el primo). Utileria nueva: torta, cartera con polilla, ventilador, tina, paraguas, hamaca, sabana de fantasma, cobija del tigre, album con circulos. No repetir la forma de album en unas semanas.
- `episodios/dato-tragado`: DESCARTADO por tetrico, no publicar ni imitar el tema; solo sirven su ritmo y sus piezas (19 s; se lo tragan vivo, cuenta regresiva de 6 segundos y final que regresa al inicio). Piezas nuevas: `boca`, `diente`, `tunel`, `tubo`, `estomago`, `acido`, `conteo`, `baba`.
- Ejemplo de DATO CURIOSO CHISTOSO (idea del dueño: el cafe): `episodios/dato-cafe` (22 s, juego de las sillas dentro de la cabeza, remate con la tia Concha a las 3 de la mañana). Piezas nuevas: `ojon` (ojos enormes), `taza`, `silla`, `sue` (sueñito), `grano`, `cerebro`.
- No reutilizar los mismos chistes; sí se pueden reutilizar fondos y utilería.

## Formato en prueba: PENSAMIENTOS DE TAMAL (historias que hacen pensar)
Muestras: `episodios/filosofia-olla` (guardada, sin publicar) y `episodios/filosofia-navidad` (aprobada por el dueño y publicada el 24 de diciembre; usarla como referencia de tono y ritmo). Aún no entra en la tarea diaria: falta que el dueño diga cada cuánto.
- 55 a 65 segundos, voz `filosofo`, música suave, planos de 2 a 4 segundos con silencios.
- Receta: un objeto cotidiano mexicano, dos o tres chistes, una idea filosófica real contada en una frase, el giro hacia la vida del que mira, una imagen que emocione y una pregunta A/B sin respuesta correcta.
- Una sola idea por video. Nada de frases motivacionales ni citas dudosas. Los datos históricos se verifican.
- Rótulo de la serie al inicio y al final.

## Estilo 3D de suspenso: LA SILLA SEIS (parte 1 aprobada)
El dueño mandó una referencia el 24 de diciembre y pidió videos así. Muestra: `episodios/misterio-rosca`. El dueño aprobó la parte 1 el 25 de diciembre (sale el 27, 18:00). La parte 2 espera la opción ganadora real; falta que diga cada cuánto quiere este estilo.
- Receta: cuento original en segunda persona, con gancho visual en el primer segundo, una pista nueva cada 2 a 4 segundos, un respiro de humor, un secreto familiar de fondo, A/B sin respuesta obvia y corte en el peor momento. Nunca copiar la historia, los personajes ni la voz de la referencia.
- Dura 65 a 80 segundos, voz `filosofo`, latidos, reloj y silencios antes de cada revelación.
- Taller: `motor3d/base3d.py` (Blender por código), `personajes3d.py` (Claudsito, abuela, abuelo, Conchita, Bolillo; `yeso=True` da el muñeco), `casa3d.py` (comedor, puerta, rosca), `montaje3d.py` (cámara, gestos y textos). Blender se instala con `python3 -m venv /opt/b3d && /opt/b3d/bin/pip install bpy==5.3.1 numpy`.
- Pasos: 1) guion y voces; 2) `planos3d.py chico` y revisar todos los planos en una hoja; 3) `planos3d.py final` en segundo plano (unos 90 segundos por plano, más los parches de ojos y boca); 4) `episodio.py hoja` y corregir; 5) `episodio.py SALIDA.mp4`.
- Los subtítulos tapan de y=1385 a y=1475: subir la imagen con `y` en `saca()` para que no cubran bocas.
- Bastan 24 a 28 planos por video. Reusar personajes y casa; lo nuevo son poses, luces y uno o dos objetos.

## Para crecer
- Cada historia debe dar ganas de mandársela a alguien concreto (el primo, la tía, el que nunca regresa los tópers). Si no se te ocurre a quién se la mandarías, cambia la idea.
- El texto de la publicación cierra con el voto A/B y, cuando quede natural, con una invitación a mandarlo a esa persona. Una sola invitación, sin rogar.
- El conflicto se entiende sin sonido en los primeros 2 segundos.
- Medir sobre todo: tiempo promedio de reproducción, compartidos por alcance y seguidores ganados por video. Repetir el tema y el gancho de los mejores, no el chiste.

## Ideas de cortos (12 a 20 s)
- En mi vaporera, todos tienen relleno. Menos yo. (guion listo, espera la voz del dueño)
- En mi casa, todos contestan el telefono fijo. Menos yo, que se que es la tia Concha.
- En mi familia, todos bailan. Menos yo, que cuido las chamarras.
- En esta mesa, todos ya acabaron. Menos yo, y mi abuela viene con mas.
- En la rosca, todos parten sin miedo. Menos yo, que ya vi asomarse al muñeco. (del 2 al 5 de enero)
- Mi lista de propositos: dia 1, enmarcada; dia 2, ya es servilleta. (31 dic o 1 ene)
- La alacena de noche: Claudsito baja por una galleta a oscuras y ahi ya estan todos, cada quien haciendose el dormido. (enero)
- El grupo familiar a las 6 de la mañana: la tia Concha manda "buenos dias" y toda la casa vibra. (enero)
- El arbolito de Navidad que sigue puesto en febrero, y el tio jura que "ya mero lo quita". (desde el 7 de enero)
- La respuesta automatica del tio: "Estoy fuera del comedor por recalentado. Regreso en febrero", y cada quien que le habla recibe el mismo letrero. (1 ene, 18:00)
- Lo que entendio Bolillo: arriba lo que le dicen ("¡bajate del sillon!"), abajo lo que el entendio ("me acaban de nombrar rey del sillon"). Sin voz de Bolillo, puro texto corto. (desde el 10 de enero, por su limite semanal)
- La bolsa de las bolsas: Claudsito jala una y salen todas, en avalancha. La tia Concha las cuenta y sabe cual falta. (enero)
- La lata de galletas que trae hilos: Claudsito ya esta adentro, enredado, y la abuela jura que nunca hubo galletas. (enero)
- En este pueblo nadie le quita el plastico al control remoto... menos yo. (solo si la moda sigue viva)
- La cobija de tigre: noche de frio, toda la familia la jala, cada quien jura que le toca la orilla, y amanece Bolillo con ella completa. (enero)
- La cuesta de enero es de verdad: Claudsito la sube empujando el carrito del mandado, y pesa porque el primo viene sentado adentro. (enero)
- El cargador que nadie agarro: todos juran que ellos no, y el cable lleva hasta el tio, que trae tres. (enero)

## Ideas de temas nuevos (30 dic en adelante)
- El cajon donde todas las casas guardan cables: Claudsito entra por uno y encuentra una civilizacion.
- El primer dia del año a las 7 de la mañana: la calle es solo de los perros y de Claudsito.

## Ideas de dilemas
- Encuentras 500 pesos en el suéter que te prestó tu primo, y él los anda buscando
- Tu mejor amigo te pregunta si su canción está buena, y mañana la canta frente a todos
- El tío te vende una serie de luces que tú sabes que truena
- La tía Concha manda al chat familiar una foto tuya horrible, y todos te piden otra
- Te dan cambio de más en la tiendita de la señora que siempre te fía

## Cierres de series (pedido del dueño, 26 de diciembre)
Hay que cerrar lo abierto y pasar a temas nuevos. Regla: ninguna historia pasa de dos partes; se repiten los personajes, no el problema.
- Cada final dura 30 a 40 s. Si `series.json` tiene ganadora real, abre con "Gano la A/B" y sigue esa opcion. Si no la tiene, enseña que pasaba con A y con B, termina con un solo desenlace y no dice que gano ninguna.
- Los finales estan en el documento privado claude/plan-series.md del proyecto. Si no lo puedes leer, preguntale al dueño antes de escribirlos.
- Orden: El jarron (28 dic, 12:00; HECHO: Dilema_el_jarron_final_A.mp4), El recalentado (29 dic, 12:00; HECHO: El_recalentado_final.mp4), El toper (30 dic, 12:00; guion y animacion ya escritos en `episodios/toper-final`, falta revisar la hoja y renderizar; enseña A y B, y si el dueño reporta ganadora se adapta), La silla seis (5 ene, 18:00). El otro horario de cada dia es para un corto o un tema nuevo.
- La familia de Claudsito crece despues del 6 de enero. No presentar personajes nuevos de la familia antes, ni sin que el dueño apruebe nombres y diseño.
- El personaje fragil (Bolillo) despierta ganas de defenderlo: maximo dos videos por semana, siempre termina a salvo, sin maltrato.

## Calendario de ideas
- 26 dic: completo (12:00 El toper perdido, cap. 1; 18:00 El boton de Nochebuena)
- 27 dic: completo (12:00 Las 12 uvas; 18:00 La silla seis, parte 1)
- 28 dic: 12:00 final de El jarron (hecho); 18:00 ocupado (Dentro de un cuete)
- 29 dic: 12:00 final de El recalentado (hecho); 18:00 dato curioso del chile (hecho)
- 30 dic: 12:00 final de El toper; 18:00 dato curioso
- 31 dic: 12:00 dato curioso de fin de año; 18:00 corto de propositos contra la realidad
- 1 al 4 ene: un dato curioso al dia y un corto o historia que termine en el mismo video
- 5 ene: 18:00 final de La silla seis
- Despues: datos curiosos como base y, de vez en cuando, una serie nueva con la familia.
