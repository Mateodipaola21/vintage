# Video

Dos caminos, que se pueden mezclar:
1. **Fotos o clips propios** con `animar.py`. Gratis, en la computadora, y la lámpara queda idéntica. Es el camino por defecto.
2. **Tomas con IA** (`ia.md`) para lo que no se puede fotografiar. Después se montan con `animar.py`.

## Qué funciona
- **Ritmo:** de 2,5 a 4 segundos por escena. Cada escena empieza con algo ya en movimiento.
- **Cámara:** suave y continua, sin quedarse quieta y sin barridos de costado. Acercar, alejar, subir o bajar.
- **Textos:** frases de 2 a 7 palabras, una idea por pantalla. Sin punto ni coma al final, con `¿` y `¡` de apertura y mayúscula inicial.
- **El texto no tapa la lámpara.** Mirá la foto y elegí `arriba` o `abajo`.
- **El texto entra cuando se dice**, si hay voz. Nunca después.
- **Nada decorativo porque sí:** ni íconos, ni destellos, ni marcos.
- **Cada escena, un recurso distinto:** general, detalle, medida.
- **Cierre** de 2 a 3 segundos con logo y web.
- **Final:** si hay voz, sin silencio al principio ni al final.

## El encendido
Elegí en la foto el punto donde está la lámpara de luz. Alrededor de un segundo de oscuridad alcanza para crear expectativa.
Es un efecto sobre la foto: muestra cómo se siente, **no cuánto ilumina**. No lo uses para comparar potencias ni tonos de luz.

## Zona que tapa Instagram (1080 × 1920)
Nada importante arriba de y 217, abajo de y 1545, ni a menos de 49 px de los costados. Abajo a la derecha (x mayor a 907, desde y 1168) van los botones. `animar.py` ubica los textos adentro; `revisar.py` la marca en rojo para controlar también la lámpara.

## Sonido
- Muchos lo miran sin sonido: tiene que entenderse igual.
- Música tranquila, de fondo y con licencia comercial. Para reels, también se puede elegir en Instagram al publicar; una cuenta de empresa tiene menos temas disponibles.
- El clic de la llave justo cuando se prende queda muy bien: se graba con el celular.

## Antes de mostrar
1. `python "${CLAUDE_SKILL_DIR}/herramientas/revisar.py" VIDEO` y **mirar la hoja**.
2. ¿La lámpara es la real? ¿Está entera cuando tiene que verse entera?
3. ¿Los textos se leen, no tapan nada y coinciden con la ficha?
4. ¿Se entiende sin sonido?
