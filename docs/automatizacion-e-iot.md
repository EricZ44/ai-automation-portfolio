# Automatización en Home Assistant

[Inicio](../README.md) · [IA aplicada](../01-applied-ai/README.md) · [IoT](../04-iot-reverse-engineering/README.md)

Los casos de automatización se presentan por el problema que resuelven y por el nivel de evidencia disponible. Un archivo configurado documenta intención y lógica. Un resultado de ejecución permite comprobar la transición, el tiempo y el efecto autorizado.

| Caso | Diseño o evidencia disponible | Qué demuestra |
| --- | --- | --- |
| Análisis de imágenes | Configuración de AI Task con entrada de imagen y selección en laboratorio. [Ejemplo local](../01-applied-ai/README.md). | Orquestación y validación de respuesta. La ejecución por proveedor tiene su propia evidencia. |
| Estados y recuperación de eventos | Documentación Cotex y simulación local de eventos e idempotencia. [Caso Cotex](../03-cotex-security/README.md). | Orden de entrega, reintento, separación por consumidor y recuperación de una tarea. |
| Dispositivos y ESPHome | Evidencia local de compilación, modelo Alarmo–Tuya y código de consulta ONVIF en revisión privada. [Caso IoT](../04-iot-reverse-engineering/README.md). | Integración de hardware y determinación de qué información puede atribuirse al dispositivo. |
| Automatización de impresión 3D | Configuraciones con referencias a OctoPrint, Spoolman y operaciones REST. | Integración de procesos de taller. Recorridos completos y permisos pendientes de comprobación. |
| Notificaciones, paneles y automatización visual | Configuraciones y referencias a interfaces, intercomunicación y Android Auto. Node-RED figuró iniciado en la consulta administrativa. | Diseño e integración de eventos. Flujos activos, temporización efectiva e interacción requieren pruebas por separado. |
| Procesamiento ambiental | Paquetes con plantillas, transformaciones y pronósticos. [Caso meteorológico](../07-data-processing/meteorologia.md). | Diseño de normalización, variables derivadas y disponibilidad. Alertas y precisión siguen en validación. |
| Operaciones y mantenimiento | Guías HAOS/SSH, ensayos de restauración aislada en Belle Femme LAB y documentación de infraestructura. | Planificación de cambios, comprobación de integridad y preparación de recuperación. |

Eric delimitó qué entornos se podían consultar, qué acciones estaban permitidas y qué evidencia tenía que acompañar una decisión. Los agentes contribuyeron con relevamiento de contratos, simulaciones, pruebas y documentación. Las demos se centran en la lógica con datos ficticios.
