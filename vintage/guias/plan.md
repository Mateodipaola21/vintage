# El plan de un video

`animar.py` lee un `plan.json`. Las rutas son relativas a la carpeta del plan.

```json
{
  "salida": "farol-co601.mp4",
  "formato": "9:16",
  "escenas": [
    {
      "foto": "fotos/01.jpg",
      "segundos": 4,
      "ajuste": "entero",
      "movimiento": "acercar",
      "encender": {"punto": [0.5, 0.6], "radio": 0.45, "en": 0.8},
      "textos": [{"texto": "Así cambia un ambiente", "lugar": "abajo", "en": 1.2}]
    },
    {
      "video": "clips/taller.mp4",
      "desde": 2.5,
      "segundos": 3,
      "textos": [{"texto": "Hecho en nuestra fábrica", "tipo": "dato"}]
    }
  ],
  "musica": "musica.mp3",
  "cierre": {"texto": "vintagelamps.com.ar", "segundos": 2.5, "fondo": "blanco"}
}
```

| Campo | Valores |
|---|---|
| `formato` | `9:16` reel o historia, `4:5` publicación, `1:1`, `16:9` |
| `ajuste` | `llenar` (ocupa todo, recorta) o `entero` (producto sobre fondo liso, no recorta). Por defecto `llenar` |
| `foco` | Con `llenar`: qué punto de la foto queda en el centro, `[0.5, 0.5]` |
| `movimiento` | `acercar`, `alejar`, `subir`, `bajar`. Solo para fotos |
| `encender.punto` | Dónde está la luz en la foto original: 0 es izquierda o arriba, 1 es derecha o abajo |
| `encender.radio` | Hasta dónde llega la luz, de 0.3 a 0.6 |
| `encender.en` | Segundo en que se prende. `-1` es ya prendida: usalo en las escenas siguientes para que la luz no cambie de golpe |
| `textos.tipo` | `titulo` o `dato` (más chico) |
| `textos.lugar` | `arriba` o `abajo` |
| `textos.en`, `hasta` | Segundos dentro de la escena |
| `voz`, `musica` | Archivos de audio. Con voz, la música baja sola. El sonido propio de los clips no se usa |
| `cierre` | `false` para no ponerlo; `fondo` `blanco` o `negro` |

```
python "${CLAUDE_SKILL_DIR}/herramientas/animar.py" plan.json --controlar
python "${CLAUDE_SKILL_DIR}/herramientas/animar.py" plan.json --prueba
python "${CLAUDE_SKILL_DIR}/herramientas/animar.py" plan.json
```

Si da `ERROR`, no arma el video: corregí el plan. Los `AVISO` se miran y se deciden. El video final tarda más que la prueba: corrélo en segundo plano.
