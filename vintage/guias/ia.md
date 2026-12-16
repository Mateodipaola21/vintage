# Imágenes y video con IA

## Cuándo sí
- Poner la lámpara real en un ambiente que no tienen fotografiado.
- Darle movimiento a una foto: la cámara se acerca, cae la tarde, se mueve una cortina.
- Hacer un paso de un objeto a otro, o un ambiente que se arma solo.

## Cuándo no
- Para mostrar el taller, a los clientes o una instalación como si fueran reales.
- Para mostrar medidas, terminaciones o cuánto ilumina.
- Si una foto animada con `animar.py` alcanza: es gratis y no deforma nada.

## Con qué
Fijate qué herramientas hay conectadas en esta sesión (buscá "generate image" y "generate video") antes de proponer.
- **Hay una conectada:** pedí primero el costo, mostralo y esperá el sí.
- **No hay ninguna:** escribí el pedido listo para pegar en el servicio que ya usen, y decí qué foto subir, qué formato y qué duración elegir. Después traen el archivo y seguís vos.

No recomiendes pagar un servicio sin decir que precios, límites y permiso de uso comercial se revisan en su página: cambian seguido.

## El orden que evita gastar de más
1. **Foto buena del producto:** entera, nítida, sin texto encima. Mínimo 1000 px. Con una foto chica la IA inventa los detalles.
2. **Imagen fija en el ambiente.** Corregirla hasta que la lámpara sea idéntica. Cuesta mucho menos que un video.
3. **Aprobación** de esa imagen.
4. **Video de 4 a 6 segundos** con la imagen aprobada como primer cuadro. De a uno.
5. **Control** contra la foto original y montaje con `animar.py`.

## Cómo pedirlo
Los pedidos suelen salir mejor en inglés. Un solo movimiento por toma.

**Imagen en ambiente** (subir la foto del producto):
```
Use image 1 only as the exact product reference. Keep the lamp identical: same shape,
proportions, color, finish, cable and number of bulbs. Do not redesign it.
Place it [hanging 75 cm above a solid wood dining table] in [a warm Buenos Aires
apartment with plaster walls], at dusk, lamp turned on, warm 2700K light.
Realistic interior photography, 35mm lens, natural shadows. Vertical 9:16,
empty space at the [bottom] for text. No text, no logos, no people.
```

**Video desde la imagen aprobada** (como primer cuadro):
```
Slow, steady push-in toward the lamp. The lamp stays rigid and unchanged: same shape,
same cable, same number of bulbs. Only the light changes: [the bulb turns on after one
second and warms the room]. No camera shake, no new objects, no people, no text.
```

**Ambiente que se arma** (primer y último cuadro, si el servicio lo permite): primero la habitación vacía y al final la misma habitación terminada, con la cámara en el mismo lugar. Aclarar "locked camera".

## Errores ya conocidos
- Si la foto de referencia tiene un texto, la IA lo copia aunque le pidas que no. Recortalo antes.
- Una toma ya generada no sirve como "referencia de estilo": la toma como imagen a editar y devuelve lo mismo con algo pegado. El estilo se describe con palabras.
- Textos, logo y medidas no se le piden a la IA. Se agregan después con `animar.py`.
- Antes de generar, releé el pedido en la pantalla del servicio: un texto mal pegado también gasta créditos.
- Guardá cada resultado apenas sale, con un nombre claro, y verificá que sea el nuevo y no el anterior.
- Si falló dos veces igual, no insistas: cambiá la foto o simplificá la escena.

## Control de cada toma
Poné al lado la foto real y la generada, y compará:
- [ ] Silueta y proporciones
- [ ] Color y terminación
- [ ] Cable, cadena, florón y portalámpara
- [ ] Cantidad y tipo de lámparas
- [ ] Tamaño creíble frente a la mesa o la pared, según la ficha
- [ ] Nada se derrite, aparece ni desaparece: mirar principio, medio y final
- [ ] Vidrios con transparencia y reflejos lógicos

Si falla uno de los cuatro primeros, se descarta.

## Decirlo
Si el ambiente es generado, sugerí aclararlo en la publicación ("Ambiente ilustrativo") y usá la etiqueta de contenido con IA de la red cuando corresponda.
