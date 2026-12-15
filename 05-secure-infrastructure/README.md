# Infraestructura segura · TLS mutuo y canal saliente

[Inicio](../README.md) · [Pruebas del portfolio](../docs/informe-de-pruebas.md)

## Problema y objetivo

Permitir que un cliente autorizado consulte un servicio conservando una frontera explícita entre identidad, transporte y permiso de aplicación. Un conector inicia la conexión saliente. El servicio interno de la demostración funciona dentro de ese conector, sin recibir conexiones directas.

## Arquitectura y decisiones

```mermaid
flowchart LR
    U["Cliente de lectura"] -->|"mTLS · consulta permitida"| E["Intermediario"]
    C["Conector local"] -->|"mTLS · conexión iniciada por el conector"| E
    C --- S["Servicio ficticio · una operación"]
```

El proyecto original documenta Cloudflare Tunnel, certificados, límites entre borde y origen, acceso a HAOS y operación por SSH. Se evaluó otorgar permisos según la ruta declarada o exigir una identidad comprobada en el transporte. Los ensayos de laboratorio usaron certificados ficticios para verificar esa distinción. La conectividad TLS y el permiso para consultar se comprueban por separado.

**Participación de Eric y agentes.** Eric definió la separación entre inspección y cambios de infraestructura y delimitó los dispositivos, credenciales y entornos autorizados. Los agentes asistieron en el diseño, las pruebas y el diagnóstico de integración.

**Dificultades registradas.** La evidencia histórica de Windows permite separar que exista un certificado candidato de que el navegador complete el intercambio. Una posible inspección TLS se mantuvo como hipótesis. En el candidato de Cotex, la ruta real desde el conector hasta el origen requiere su propia validación.

## Evidencia y estado

- **Proyecto original, histórico.** Hay documentación y pruebas de transporte mTLS en loopback, y diagnóstico de certificados en Windows. DNS, enlace remoto real y ausencia de exposición directa en una instalación específica se acreditan con una revisión del entorno correspondiente.
- **Relevamiento manual.** Eric ejecutó consultas de solo lectura en HAOS y revisó el estado informado de servicios de acceso, automatización, MQTT, DNS y series temporales. Entre los componentes observados figuran Tailscale, Mosquitto, AdGuard, Node-RED, InfluxDB y Grafana. El estado informado acredita presencia y estado administrativo. Rendimiento, respuesta de cada servicio y almacenamiento NAS o Samba siguen sin verificación específica.
- **Portfolio.** Intermediario y conector se comunican en loopback. Los dos extremos verifican certificados y el cliente valida el nombre del intermediario. La demo comprueba un permiso de lectura y un contrato fijo de una operación. Genera el material solo en un directorio temporal externo al portfolio y lo elimina al salir de manera normal o por un fallo controlable. La salida muestra exclusivamente los resultados de validación. Es un modelo local de conexión saliente sin reenvío general de tráfico, proveedor externo, DNS real ni consola remota.

## Ejecutar

Requiere Python y OpenSSL en `PATH`. El programa elige un puerto temporal de loopback y comprueba consulta válida, cliente sin certificado, nombre incorrecto, identidad autenticada sin el rol requerido y operación fuera del contrato.

```text
python -B 05-secure-infrastructure/tunel_demo.py
python -B -m unittest discover -s 05-secure-infrastructure -v
```
