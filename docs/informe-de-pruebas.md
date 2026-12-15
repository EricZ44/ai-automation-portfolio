# Informe de pruebas · Portfolio v1.0

[Inicio](../README.md) · [Reproducibilidad](reproducibilidad.md) · [Matriz de capacidades](matriz-de-capacidades.md)

## Entornos verificados

| Ejecución | Entorno | Resultado |
| --- | --- | --- |
| v1.0 final, ejecución local | Windows, Python 3.14.7, Pillow 12.1.1 y OpenSSL 4.1.0 como ejecutable para mTLS | 20 pruebas y cinco demos. Pillow instalado desde un wheel local en un entorno virtual limpio. |
| RC1, ejecución local histórica | Windows, Python 3.14, Pillow 12.1.1 y OpenSSL 4.1.0 como ejecutable para mTLS | 18 pruebas y cinco demos. |
| RC1, revisión independiente informada | Linux, Python 3.13.5, Pillow 12.3.0 y OpenSSL 3.5.5 | 18 pruebas y cinco demos. SHA‑256 y 33 archivos coincidentes, sin enlaces rotos ni bloqueantes de privacidad informados. |

La revisión independiente corresponde a RC1. Registra otro sistema y versiones de dependencias distintas de las usadas en la ejecución local.

## Suites de la versión final

| Suite | Resultado | Comprobación |
| --- | --- | --- |
| IA aplicada | 5 de 5 | Selección, respaldo por respuesta inválida o timeout, revisión humana al agotar intentos y validación estructurada |
| Cotex | 4 de 4 | Persistencia, orden, acuses separados, duplicados y rechazo de evento desconocido |
| Belle Femme | 5 de 5 | Roles, confirmación idempotente, respuesta de catálogo duplicada y cantidad inválida |
| WebP | 3 de 3 | Conversión, transparencia, orientación, preservación, metadatos EXIF y dimensiones |
| Infraestructura | 3 de 3 | Cinco resultados de conexión y autorización en loopback, eliminación ante fallo controlado y rechazo de un directorio temporal interno |
| **Total** | **20 de 20** | Cinco suites y cinco programas ejecutables |

## Reproducir las suites

```text
python -B -m unittest discover -s 01-applied-ai -v
python -B -m unittest discover -s 03-cotex-security -v
python -B -m unittest discover -s 06-business-automation -v
python -B -m unittest discover -s 07-data-processing -v
python -B -m unittest discover -s 05-secure-infrastructure -v
```

## Salidas observadas de las demostraciones

- **IA aplicada.** Una respuesta válida termina con un intento. Una respuesta con estructura inválida usa un respaldo y termina con dos. Los adaptadores simulan el proveedor y la decisión se limita al contrato de salida.
- **Cotex.** El pendiente sobrevivió a la reapertura. Un acuse dejó cero pendientes para el consumidor móvil y conservó uno para el reloj.
- **Belle Femme.** El vendedor recibió una denegación. La confirmación del propietario conservó el total sintético y dejó un solo registro de confirmación.
- **WebP.** Se generaron cuatro variantes a partir de dos originales intactos. La segunda pasada evitó las cuatro reescrituras. También se comprobó la opción de conservar la salida en un directorio nuevo.
- **Infraestructura.** La consulta autorizada pasó. Cuatro escenarios se rechazaron por autenticación ausente, nombre incorrecto, rol impropio u operación ajena al contrato. Las pruebas comprobaron la limpieza tras éxito y fallo, y que la generación se bloquea si el directorio temporal está dentro del portfolio.

## Alcance histórico

Las cifras originales se mantienen por separado. Cotex 0.5.3 registró 107 pruebas Python y 105 JVM. El WebP original registró 28 pruebas dirigidas. Belle Femme conserva pruebas históricas de panel y permisos. El relevamiento manual de Home Assistant aporta configuración, estados y trazas históricas. La verificación nueva se limita a las demos y sus resultados locales.
