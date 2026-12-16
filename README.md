# /vintage

Skill de Claude para hacer contenido de Vintage Lamps: videos de las lámparas, tomas con IA, ideas, calendario y textos.

Hay un video de muestra en [`ejemplo/ejemplo.mp4`](ejemplo/ejemplo.mp4), hecho con una sola imagen (un render 3D del farol CO 601).

## Instalar en Windows

1. En esta página, botón verde **Code → Download ZIP**.
2. Clic derecho sobre el ZIP → **Extraer todo**.
3. En la carpeta extraída, doble clic en **INSTALAR.bat**. Si Windows muestra un aviso azul, es porque el archivo no está firmado: **Más información → Ejecutar de todas formas**.
4. Cerrá Claude, abrilo de nuevo, entrá en **Code** y escribí `/vintage preparar`. Eso controla que esté todo y, si falta Python, te pide permiso para instalarlo.

**Para actualizar:** bajá el ZIP otra vez y repetí los pasos 2 y 3. Tus videos y lo que Claude aprendió no se tocan: están en la carpeta `vintage-contenido` de tu usuario.

## Usar

| Escribís | Pasa esto |
|---|---|
| `/vintage ideas` | Te propone piezas con los productos y fotos que ya hay |
| `/vintage video CO 601` | Baja la ficha y las fotos, propone las escenas y arma el video |
| `/vintage ia CO 601` | Prepara una toma con IA sin cambiarte la lámpara |
| `/vintage carrusel a qué altura colgar una lámpara` | Arma las placas y el texto |
| `/vintage corregir` | Aplica tus cambios y los recuerda para la próxima |

También podés hablarle normal: "haceme un reel del A 194 para la cocina".

## Qué necesita

- Claude para Windows con un plan que incluya **Code**.
- Internet para bajar fotos de la tienda.
- Los videos con fotos se arman en tu computadora, sin costo aparte. Los de IA usan el servicio que tengas, con sus créditos; Claude te dice el costo antes o te deja el pedido listo para pegar.

Nunca publica nada solo: te deja el archivo y el texto.

## Licencias

La tipografía Lexend se distribuye con la SIL Open Font License (`vintage/marca/OFL.txt`). El logo y los productos son de Vintage Lamps.
