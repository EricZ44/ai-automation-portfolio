# Cotex Seguridad

[Inicio](../README.md) · [Pruebas del portfolio](../docs/informe-de-pruebas.md)

## Problema y objetivo

Una aplicación móvil y un reloj necesitan retomar avisos después de una interrupción y registrar la interacción de cada destinatario. Cotex reúne clientes Android y Wear OS, un complemento de Home Assistant OS y un entorno de simulación para probar esos recorridos con eventos ficticios.

## Arquitectura y decisiones

```mermaid
flowchart LR
    HA["Home Assistant · eventos de laboratorio"] --> S["Servicio Python · estado y entregas"]
    S <--> D["SQLite · eventos y acuses"]
    S <--> A["Cliente Android"]
    S <--> W["Cliente Wear OS"]
```

El proyecto original usa Kotlin, Compose, Gradle, Python, SQLite y HAOS. El diseño distingue que un servicio acepte una entrega, que la app publique una notificación y que una persona confirme el aviso. Una confirmación explícita y persistente permite recuperar pendientes tras una interrupción. Se evaluó paginación por desplazamiento frente a un cursor estable para recuperar eventos mientras cambia el conjunto.

**Participación de Eric y agentes.** Eric definió los límites del laboratorio, el alcance de los clientes, las condiciones para una prueba física y la necesidad de conservar evidencias de cada intento. El desarrollo, la inspección de código, la preparación de pruebas y la documentación se realizaron con asistencia de agentes. Los resultados se atribuyen a los artefactos y a sus comprobaciones, sin asignar autoría manual por módulo.

**Dificultades registradas.** La revisión trató reintentos después de reinicios, confirmaciones tardías, eventos omitidos entre páginas y protección durante una recuperación. En un recorrido anterior, el emulador interrumpió la navegación. El registro conserva el primer intento y el resultado aprobado de la repetición.

## Evidencia y estado

- **Proyecto original, histórico.** El candidato 0.5.3 registró 107 pruebas Python, 105 JVM y compilaciones offline para teléfono y reloj. La matriz de correcciones enlaza hallazgos con pruebas. La aceptación física, la distribución y la instalación del candidato siguen pendientes.
- **Relevamiento manual posterior.** Se observó una integración Python de Cotex Alarmo y referencias a automatizaciones para Android Auto y notificaciones. Esta evidencia acredita presencia de configuración o código. La coordinación física, el recorrido con un vehículo y la operación de cada cliente conservan sus requisitos de validación.
- **Portfolio.** La demo recrea entrega, reconexión, confirmación e idempotencia con SQLite temporal. Cada consumidor tiene su propio acuse. La demo usa una cola pequeña sin paginación y prescinde de aplicaciones, notificaciones y control físico.

## Ejecutar

Desde la raíz, con Python disponible.

```text
python -B 03-cotex-security/eventos.py
python -B -m unittest discover -s 03-cotex-security -v
```

La salida muestra un evento pendiente antes y después de reabrir el estado. Confirmarlo limpia la cola de ese consumidor. Repetir la confirmación conserva un único acuse. El reloj de ejemplo mantiene su pendiente.
