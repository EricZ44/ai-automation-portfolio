# AgroMeteo · Inventario histórico

[Procesamiento de datos](README.md) · [Evidencias por completar](../docs/evidencias-adicionales.md)

La línea meteorológica conecta la formación agronómica de Eric con la adquisición y transformación de datos ambientales. Los repositorios históricos AgroMeteo conservan documentación inicial y una interfaz HTML/CSS. Ambos incluyen GPL versión 3. Las bibliotecas de referencia de estaciones ESP8266 tienen procedencia distinta. El caso documenta esas referencias y conserva el código y los recursos en los repositorios originales.

## Configuración observada

El relevamiento manual encontró 12 paquetes meteorológicos, con estructuras reutilizadas entre estaciones, referencias a Open-Meteo, históricos y pronósticos. Aparecen variables de viento, precipitación, humedad y presión. También se observaron plantillas de disponibilidad, conversiones y variables derivadas como punto de rocío, VPD y Delta T. Weather Underground figura como integración Python. La consulta textual de los paquetes dejó sin establecer la relación efectiva entre esa integración y los datos utilizados.

**Estado.** Interfaz histórica de prototipo e integración meteorológica con evidencia de configuración. Quedan por verificar fuentes activas, fórmulas, calidad de la serie, dashboards y alertas. Eric dirigió el relevamiento y la identificación de variables. La revisión asistida no establece autoría exclusiva sobre el procesamiento existente.

**Siguiente comprobación.** Una serie sintética con faltantes y unidades explícitas permitiría reproducir la transformación y contrastar una variable derivada. La evidencia de esta versión describe el caso con observaciones agregadas.
