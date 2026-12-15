# Conversor WebP

[Inicio](../README.md) · [Proyecto meteorológico histórico](meteorologia.md) · [Pruebas del portfolio](../docs/informe-de-pruebas.md)

## Problema y objetivo

Preparar variantes de imágenes para web a partir de originales de distintos tamaños y formatos. El proceso debía preservar archivos, proporción y transparencia, y permitir repetir la conversión sin duplicar salidas.

## Arquitectura y decisiones

```mermaid
flowchart LR
    I["Imágenes sintéticas"] --> D["Decodificación y orientación"]
    D --> W["Variantes WebP · sin ampliación"]
    W --> C["Comparación de bytes y escritura"]
    I --> H["Comprobación SHA-256 de originales"]
```

El original utiliza Python, Pillow, soporte HEIF, interfaz Tkinter y paquetes con PyInstaller. Existe un adaptador OAuth para Drive. El alcance local evita depender de una cuenta para ejecutar el procesamiento. La demo aplica orientación EXIF y prepara sus propios archivos. Compara los bytes de las variantes para evitar reescrituras. En una segunda corrida vuelve a codificar en memoria para hacer esa comparación.

**Participación de Eric y agentes.** Eric aprobó ampliar la herramienta para procesar imágenes con nombres comunes y solicitó una aplicación autónoma en Windows. El trabajo asistido por agentes abarcó composición del flujo, empaquetado y verificación. El informe histórico conserva una comprobación manual del propietario.

**Dificultades registradas.** La validación original trató transparencias y archivos HEIF y corrigió avisos al cerrar la interfaz. También sustituyó una comprobación indirecta de la consola por una observación del ejecutable en uso.

## Evidencia y estado

- **Proyecto original, histórico.** El modo local quedó operativo. La revisión universal registró 28 de 28 pruebas dirigidas aprobadas. Nueve originales sintéticos produjeron 27 WebP y la repetición conservó las salidas y los originales.
- **Portfolio.** La demo genera JPEG y PNG sintéticos, produce cuatro WebP, verifica los originales y conserva las cuatro salidas en la segunda pasada. Incluye pruebas de orientación, eliminación de metadatos EXIF, transparencia y tamaños. La demo cubre el núcleo Python. HEIF, interfaz gráfica, EXE y Drive corresponden al proyecto original.

## Ejecutar

Se verificó con Python 3.14 y Pillow según [la versión fijada](requirements.txt). Usar un entorno que ya tenga la dependencia instalada para realizar la prueba sin red.

```text
python -B 07-data-processing/webp_demo.py
python -B -m unittest discover -s 07-data-processing -v
```

Por defecto los archivos se eliminan al terminar. Para inspeccionarlos visualmente, ejecutar la demo con un directorio nuevo.

```text
python -B 07-data-processing/webp_demo.py --output .demo-output/webp
```
