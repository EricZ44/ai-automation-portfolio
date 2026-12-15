# IoT e ingeniería inversa

[Inicio](../README.md) · [Evidencias por completar](../docs/evidencias-adicionales.md)

## Problema y enfoque

El trabajo explora cómo incorporar dispositivos comerciales a una automatización local, conservar información de estado y diagnosticar conectividad y recuperación. Eric investigó alternativas de firmware e integración, definió el banco de pruebas y realizó el relevamiento de configuraciones. Los agentes asistieron en la revisión y documentación. La atribución de modificaciones de componentes requiere comparar cada versión con su origen y licencia.

| Familia | Evidencia observada | Estado y límite |
| --- | --- | --- |
| Interruptores y dimmers Beken | Configuraciones de BK7231N y módulos relacionados con LibreTiny, UART, medición y MQTT. Hay binarios locales y un registro de compilación exitosa. | Adaptación y preparación de firmware en laboratorio. Eric informó antecedentes de migración OTA y diagnóstico Wi‑Fi. Quedan por correlacionar flasheo, versión y prueba funcional para cada equipo. |
| ESP32 y ESP8266 | Configuraciones de alimentador automático, cortina y pruebas de sensores. Un sensor de caudal conserva una configuración inicial. | Experimentación con motores y telemetría. El caudal y la operación física siguen sin prueba acreditada. |
| Infrarrojos | Configuración con receptor, transmisor, eventos de recepción y scripts. | Prototipo de integración. Método exacto de envío y reproducción de señales sin verificar. |
| LocalTuya y Alarmo | Modelo de coordinación Cotex, documentación de transiciones, tratamiento de estados ambiguos y componentes con referencias a pulsos. | Análisis de integración. La atribución de cambios físicos y la autoría o modificación de componentes de terceros requieren evidencia. |
| ICSee, SriHome y ONVIF | Implementaciones con referencias a DVRIP, ONVIF, coordinadores y un script de consulta. | Investigación e integración. Disponibilidad física y origen de cambios propios pendientes de corroboración. |

El relevamiento agrupó **19 configuraciones ESPHome**, **14** de la familia Beken BK72xx. Los mecanismos observados incluyen diagnóstico Wi‑Fi, recuperación declarada ante desconexión, persistencia y OTA. El inventario respalda configuración y diagnóstico. Para acreditar extracción o análisis de firmware propietario, haría falta evidencia específica.

Un ejemplo posterior puede usar una entidad de telemetría ficticia y una secuencia de desconexión y recuperación. Este caso se presenta con evidencia documental. [Aprendizajes](../docs/aprendizajes-de-ingenieria.md).
