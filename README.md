# Cooper

Cooper es el pulpo, la mascota de Quantic. Sale en publicaciones y animaciones, y también puede aparecer dentro de otros proyectos.

Este repositorio es la fuente única de Cooper: quién es, cómo se ve y los archivos del modelo 3D. Si un proyecto necesita a Cooper, lo saca de aquí.

## Estado

| Parte | Estado | Origen |
|---|---|---|
| Personalidad y características | Definidas el 2026-11-06 (`personaje/FICHA.md`) | Aspecto: Modelador 3D · Personalidad: Quantic |
| Modelo 3D | Entregado el 2026-11-19, versión v019 (v018 con todas las animaciones limpias con todas las expresiones: sin cruces de brazos, mangas, tentáculos ni accesorios en ningún fotograma, y la piel ya no asoma por las mangas); notas en `modelo/NOTAS.md` | Modelador 3D |

## Pendientes

Ninguno.

## Estructura

```
personaje/
  FICHA.md          Personalidad, rasgos físicos, colores, voz, qué hace y qué no
modelo/
  blend/            Archivo de trabajo de Blender (.blend) y build_v019.py, que lo reconstruye
    texturas/       Texturas y mapa UV horneado que lee build_v019.py (sin depender de ninguna carpeta externa)
  web/              Único .glb: web, tiempo real y animación (con esqueleto)
  animacion/        Versión FBX con esqueleto para animar
  renders/          Imágenes con fondo transparente: modos/, expresiones/ y comparacion/ (.png)
  NOTAS.md          Notas de la versión entregada (v019): nombres de accesorios y visibilidad por modo
videos/
  presentacion/     Vídeo de presentación para redes (voz de niño, Higgsfield): guion, voz, vídeo y scripts (GUION.md)
SOLICITUD-MODELADOR-3D.md   Pedido al Modelador 3D
```

## Reglas de uso

- Los archivos de `modelo/` se copian tal cual. Cooper no se redibuja ni se regenera con IA en cada proyecto: siempre se parte de este modelo.
- Si un proyecto necesita una pose, expresión o formato que no existe, se pide al Modelador 3D y se añade aquí como versión nueva.

## Archivos grandes (Git LFS)

Desde la v013, los `.glb`, `.fbx`, `.blend` y `.png` (y desde el vídeo de presentación, los `.mp4` y `.mp3`) se guardan con Git LFS (ver `.gitattributes`). El
repositorio solo guarda una referencia y el archivo real se descarga aparte. Así, cada versión nueva no
engorda el historial.

- Para clonar o actualizar el repositorio hace falta tener Git LFS instalado. Git para Windows ya lo trae.
  Si al abrir un `.glb` o un `.png` sale un archivo de texto pequeño en lugar del modelo o la imagen,
  ejecuta `git lfs install` y luego `git lfs pull`.
- Las versiones hasta la v012 siguen en el historial normal de Git.
