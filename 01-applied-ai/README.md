# IA aplicada · Análisis de imágenes con Home Assistant

[Inicio](../README.md) · [Evidencias por completar](../docs/evidencias-adicionales.md)

## Problema y alcance

El flujo Seguridad IA v8 explora el análisis de imágenes en Home Assistant. El objetivo es elegir un proveedor, adjuntar una imagen autorizada y conservar una respuesta que pueda validarse. La configuración de laboratorio contiene variables, condiciones, imagen adjunta, una llamada a `ai_task.generate_data` y una ruta asociada a Gemini. El relevamiento manual posterior de Eric corroboró configuración con AI Task y variables de respuesta.

```mermaid
flowchart LR
    I["Imagen autorizada"] --> S["Selección de proveedor"]
    S --> T["Home Assistant · AI Task"]
    T --> R["Resultado para revisión"]
```

## Evidencia histórica y estado

| Hallazgo | Qué acredita |
| --- | --- |
| Cinco entidades AI Task habilitadas en el registro, dos de OpenAI, dos de Gemini y una de Claude | Presencia de los tres proveedores en el registro consultado. Disponibilidad actual, modelo preciso y facturación quedan sin verificar. |
| Cuatro referencias a llamadas AI Task asociadas a OpenAI en trazas conservadas | Se registraron llamadas. Su resultado permanece indeterminado. |
| Configuración de análisis de imagen y referencias a Gemini y Claude | Hay configuración y antecedentes de experimentación. Faltan trazas comparables con resultados confirmados. |

**Estado.** Candidato en validación. Todavía faltan ejecuciones comparables con una entrada sintética y resultados verificables por proveedor. Las instrucciones reales, imágenes y configuraciones de actuación quedan en su entorno de origen.

**Decisiones y contribución.** Eric definió qué flujos investigar y los límites de privacidad, gasto y acceso para el relevamiento. La atribución detallada del flujo original queda pendiente de su revisión. Se usaron agentes para inspeccionar estructuras YAML y construir las pruebas de la demo. El flujo usa un resultado estructurado, permite un solo intento de respaldo y deja la decisión en revisión humana si las dos respuestas fallan. Ese límite hace visible el presupuesto de intentos y evita aceptar una salida inválida.

## Demostración

La demo usa una imagen de dos píxeles generada en memoria y dos adaptadores simulados. Acepta únicamente una decisión prevista y un resumen breve. Rechaza campos extra, valores inválidos y respuestas incompletas. Comprueba selección normal, respaldo por error de formato o timeout y revisión humana cuando se agotan los dos intentos. La prueba acredita el contrato y el control de flujo, con inferencia de proveedores reales pendiente de evidencia.

```text
python -B 01-applied-ai/flujo_demo.py
python -B -m unittest discover -s 01-applied-ai -v
```
