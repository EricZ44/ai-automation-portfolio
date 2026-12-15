# Desarrollo asistido por agentes

[Inicio](../README.md) · [Caso Cotex](../03-cotex-security/README.md) · [Caso Belle Femme](../06-business-automation/README.md)

## Problema y objetivo

Una entrega iterativa requiere mantener el alcance aprobado, revisar el trabajo generado y poder comprobar que una corrección preserva comportamientos anteriores. El objetivo es que cada decisión importante tenga un criterio de aceptación y una prueba que otra persona pueda revisar.

## Flujo de trabajo

```mermaid
flowchart LR
    R["Eric define el objetivo y los límites"] --> A["El agente releva y plantea el cambio"]
    A --> H["Eric revisa alcance y decisiones"]
    H --> V["Regresión y revisión técnica"]
    V --> E["Resultado, evidencias y pendientes"]
    V -->|"Fallo documentado"| A
```

Se usaron instrucciones de proyecto, Git, matrices de hallazgo y pruebas de Python, Kotlin y navegador. Se priorizaron correcciones dirigidas y se evaluó la necesidad de reconstruir componentes antes de modificar paneles o contratos existentes. Cuando un entorno de prueba falló, se conservó el resultado parcial y se repitió la comprobación de forma acotada.

**Participación y atribución.** Eric tomó decisiones de requisitos, límites de acceso, preservación de funcionalidades y aceptación del alcance. Los agentes contribuyeron con investigación, código, diagnóstico, pruebas y documentación. La revisión humana se atribuye únicamente donde hay registro de una decisión o comprobación del propietario.

## Evidencia y verificación

- **Histórica.** Cotex conserva una matriz hallazgo–cambio–prueba y ensayos exitosos e interrumpidos. Belle Femme conserva guías de cambios acotados, criterios de regresión y pruebas separadas de Google Sheets, D1 y los paneles locales. Los originales conservan sus registros privados.
- **Portfolio.** El ejemplo reproducible toma un requisito de continuidad de eventos. Después de reabrir la base, una alerta pendiente debe seguir visible. Repetir un acuse debe producir una sola confirmación para ese destinatario. Un acuse del móvil debe preservar la alerta del reloj hasta que su propio consumidor confirme.

```text
python -B -m unittest discover -s 03-cotex-security -v
```

**Estado y límite.** Método aplicado en proyectos locales. La prueba del portfolio ilustra la trazabilidad con un ejemplo nuevo. Una revisión independiente de cada candidato tiene su propio alcance.
