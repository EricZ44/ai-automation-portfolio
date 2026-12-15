# Belle Femme · Automatización comercial

[Inicio](../README.md) · [Pruebas del portfolio](../docs/informe-de-pruebas.md)

## Problema y objetivo

El trabajo comercial partió de una tienda, un catálogo y paneles con responsabilidades distintas. Una confirmación de prepedido tenía que preservar datos previos, dejar trazabilidad y respetar los permisos de Ventas y Administración. La lectura de datos externos debía mantener su procedencia y su alcance.

## Arquitectura y decisiones

```mermaid
flowchart LR
    C["Catálogo externo · lectura"] --> A["Adaptador y validación"]
    A --> P["Servicio de prepedidos"]
    V["Vendedor · asignación"] --> P
    O["Propietario · confirmación"] --> P
    P --> E["Estado e historial"]
```

El original combina JavaScript, Node.js, SQLite, paneles PWA y pruebas de navegador. Se documentaron integraciones con Google Sheets y Cloudflare D1. El proyecto distingue la cantidad declarada en origen, el saldo registrado y la disponibilidad para ventas. La validación acotada usó un entorno local y datos generados. La escritura sobre una fuente compartida y la confirmación que requiere esa fuente tienen validaciones y autorizaciones propias.

**Participación de Eric y agentes.** Eric especificó roles, flujos aprobados y permisos de lectura y escritura. También definió qué paneles debían conservarse y pidió verificar los recorridos en Opera GX. Los agentes asistieron con implementación, revisión de contratos y automatización de pruebas.

**Dificultades registradas.** Hubo diferencias entre fuentes, riesgos de contabilizar dos veces y una incidencia abierta en Miniflare. Se evaluó aislar las operaciones locales para probar el flujo y sus permisos, y conservar el contrato pendiente de integración con D1. Los resultados de una base local tienen ese alcance.

## Evidencia y estado

- **Proyecto original, histórico.** Hay pruebas unitarias y de navegador para contratos, roles y recorridos del panel. La integración de código E3.1C se registró con D1 operativa deshabilitada. El lector de Sheets tiene comprobaciones históricas independientes. Inventario consolidado, recepción y movimientos operativos completos siguen en validación.
- **Portfolio.** El adaptador acepta un catálogo JSON de prueba. Una confirmación autorizada cambia el estado una vez y deja una sola entrada de confirmación. El cálculo usa centavos enteros. Los roles son parámetros del modelo didáctico y el historial vive en memoria durante el proceso. Una aplicación desplegable requeriría sesión autenticada y persistencia transaccional.

## Ejecutar

```text
python -B 06-business-automation/prepedidos.py
python -B -m unittest discover -s 06-business-automation -v
```

La salida conserva el total ficticio de 300000 centavos, deniega la confirmación del vendedor y registra dos acciones de auditoría, creación y confirmación.
