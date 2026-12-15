# Salidas de las cinco demostraciones

[Inicio](../README.md) · [Reproducibilidad](reproducibilidad.md) · [Informe de pruebas](informe-de-pruebas.md)

Las tablas muestran resultados observados con entradas sintéticas. Cada caso enlaza al programa y a sus pruebas.

## IA aplicada

| Entrada sintética | Intentos simulados | Resultado |
| --- | --- | --- |
| Respuesta principal válida | Aceptada | Validada en un intento |
| Respuesta principal fuera del contrato | Inválida → respaldo aceptado | Validada en dos intentos |

[Ejecutar la demo de IA aplicada](../01-applied-ai/README.md)

## Cotex Seguridad

| Comprobación | Resultado |
| --- | --- |
| Pendientes tras reabrir el estado | 1 |
| Pendientes del móvil después de confirmar | 0 |
| Pendientes del reloj ficticio | 1 |
| Acuse repetido | Conservó un único registro |

[Ejecutar la demo Cotex](../03-cotex-security/README.md)

## Automatización comercial

| Comprobación | Resultado |
| --- | --- |
| Confirmación por vendedor | Denegada |
| Confirmación por propietario | Aceptada |
| Total sintético | 300.000 centavos |
| Repetición de la confirmación | Sin cambio de estado |
| Entradas de historial | 2, creación y confirmación |

[Ejecutar la demo comercial](../06-business-automation/README.md)

## Procesamiento WebP

| Variante de figura · 160 × 80 | Variante transparente · 160 × 80 |
| --- | --- |
| ![Rectángulo azul sobre fondo claro, convertido a WebP](../07-data-processing/muestras/figura-160.webp) | ![Elipse naranja con fondo transparente, convertida a WebP](../07-data-processing/muestras/transparencia-160.webp) |

**Resultado.** Dos originales preservados, cuatro archivos WebP y cuatro salidas sin reescritura en la segunda ejecución. Las imágenes de esta página son dos variantes producidas por la demo.

[Ejecutar el conversor](../07-data-processing/README.md)

## Infraestructura segura

| Comprobación | Resultado |
| --- | --- |
| Consulta con identidad y permiso válidos | Aceptada |
| Cliente sin autenticación | Rechazado |
| Nombre del servidor incorrecto | Rechazado |
| Identidad con rol incorrecto | Rechazada |
| Operación fuera del contrato | Rechazada |

[Ejecutar la demo de infraestructura](../05-secure-infrastructure/README.md)
