# Vídeo de presentación de Cooper

Vídeo vertical (1080 × 1920, 26 s) para redes sociales en el que Cooper se presenta: quién es, a quién
pertenece y para qué existe. Hecho el 2026-12-15 con Higgsfield. **Archivo final: `cooper_presentacion.mp4`.**

En Miro está en la Zona 9 · Cooper del tablero «Quantic Desarrollo»
(https://miro.com/app/board/uXjVGvwBkuA=/?moveToWidget=3458764693529497946), junto con la ficha, los
modos, las expresiones y los archivos de Cooper.

## Guion (voz de niño)

> ¡Hola, hola! Soy Cooper, el pulpo de Quantic. Sí, tengo ocho tentáculos... ¡y los uso todos!
> Soy la mascota del equipo y me vas a ver mucho por nuestras redes sociales.
> Traigo ideas nuevas, te ayudo con la tecnología y celebro cada avance contigo.
> En Quantic transformamos negocios con tecnología... ¡y yo vengo a contártelo de la forma más divertida!
> ¡Síguenos y nos vemos pronto!

Sigue la ficha (`personaje/FICHA.md`): tutea, habla en primera persona como parte del equipo, con humor
sin burla y sin emojis. La ficha decía «voz: sin voz definida»; esta es la primera voz que se le pone.

## Cómo se hizo

| Paso | Herramienta | Archivo |
|---|---|---|
| 1. Fotograma base: render oficial `modelo/renders/modos/cooper_sin_accesorios_frente.png` sobre fondo azul marino con brillo violeta Quantic (`#8070E7`) y el logo oficial arriba | `componer_fotograma.py` (Pillow) | `cooper_keyframe_9x16.png` |
| 2. Voz: Higgsfield Seed Audio 1.0, sin voz predefinida, pidiendo en el texto «voz de un niño de 8 años, alegre» (23,5 s, tono medio ≈ 350 Hz; la transcripción coincide palabra por palabra con el guion) | Higgsfield `seed_audio` | `cooper_presentacion_voz.mp3` |
| 3. Vídeo con labios sincronizados a partir del fotograma y la voz | Higgsfield Intone, 480p, 9:16 | `cooper_presentacion_intone_original.mp4` |
| 4. Seguimiento de las dos puntas blancas de los cordones de la sudadera en cada fotograma (625 de 625) | `seguir_cordones.py` (OpenCV) | `cordones.json` |
| 5. Montaje final a 1080 × 1920: logo oficial en el pecho siguiendo los cordones, logo Quantic arriba y subtítulos | `montar_video.py` (OpenCV, Pillow, ffmpeg) | `cooper_presentacion.mp4` |

Coste en Higgsfield: 3,3 créditos la voz y 78 el vídeo. Los scripts se ejecutan desde esta carpeta.

## Lo que cambió Intone respecto al modelo oficial

El vídeo lo generó la IA de Higgsfield a partir del render oficial, y no respetó todo el modelo:

- **Logo del pecho:** Intone lo borró. Se repuso en el montaje con el logo oficial
  (`personaje/marca/quantic-logo-blanco.png`) pegado entre los cordones, siguiéndolos fotograma a fotograma.
  Es un logo plano: no se deforma con los pliegues de la sudadera.
- **Encuadre:** hizo un plano medio en lugar del cuerpo entero, con un corte a un plano más cerrado en el
  segundo 12,4. Se ven los ojos, las gafas, la sudadera y las ventosas, pero no los ocho tentáculos enteros.
- **Boca:** es una boca de dibujo genérica, no la boca negra con lengua rosa del modelo.
- **Sudadera:** sale negra, no el azul marino `#0E1424`.
- **Resolución:** Intone generó a 480p (1080p costaba 416 créditos y había 103). El montaje lo escala a
  1080 × 1920, así que se ve algo blando en pantallas grandes.

El README dice que Cooper no se regenera con IA. Si este vídeo va a ser una pieza fija de la marca, la
versión fiel es animar el clip `Saludo` / `Idle` del `.glb` y ponerle encima esta misma voz.
