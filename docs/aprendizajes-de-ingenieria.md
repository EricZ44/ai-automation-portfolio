# Aprendizajes de ingeniería

[Inicio](../README.md) · [Desarrollo asistido por agentes](../02-ai-assisted-development/README.md)

Eric identificó problemas, definió los límites y eligió qué comprobaciones podían sostener una decisión. Los agentes asistieron con implementación, diagnóstico y documentación. El resultado de cada caso indica hasta dónde llegó esa validación.

| Caso y resultado | Decisión o aprendizaje |
| --- | --- |
| **WebP · operativo en modo local** | Preservar los originales y comparar resultados antes de reescribir hizo repetible el proceso. El diagnóstico de consola del empaquetado pasó de un indicador indirecto a una comprobación en la ejecución observada. |
| **Cotex · candidato en validación** | Distinguir aceptación de un servicio, notificación y confirmación humana cambió el contrato de recuperación. Las auditorías asociaron hallazgos con pruebas y conservaron intentos interrumpidos. La aceptación física del candidato continúa pendiente. |
| **Firmware y Wi‑Fi · laboratorio** | Un build aprobado, un arranque con la versión prevista y una prueba de estabilidad constituyen evidencias distintas. Separarlas permite investigar una desconexión sin atribuirla al firmware por anticipado. El antecedente Wi‑Fi de Eric requiere registros correlacionados para identificar una causa. |
| **Miniflare · diagnóstico parcial** | La prueba local registró un caso aprobado y uno fallido. El fallo quedó preservado y la validación de los paneles avanzó en un entorno aislado. La incidencia de integración de D1 conserva su alcance y su criterio de aceptación. |
| **Asistente de voz · prototipo sin resultado satisfactorio** | Configurar transcripción, modelo y síntesis permitió explorar el flujo. El objetivo no se alcanzó. Medir cada etapa permitiría evaluar la hipótesis de recursos y elegir qué simplificar antes de retomar el trabajo. |

En un candidato, la aceptación se apoya en el resultado que exige su alcance. Las pruebas sintéticas respaldan decisiones sobre lógica y regresión. La operación real, el hardware y los servicios externos requieren evidencias propias.
