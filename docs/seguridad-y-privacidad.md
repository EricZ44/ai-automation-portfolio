# Seguridad y privacidad · Portfolio v1.0

[Inicio](../README.md) · [Auditoría](informe-de-auditoria.md) · [Archivos candidatos](archivos-candidatos.md)

**Alcance.** Eric realizó el relevamiento SSH en Home Assistant. La incorporación al portfolio usó observaciones agregadas del informe privado. El informe original y el inventario anterior permanecen fuera del árbol de publicación. Las pruebas de las demos se ejecutaron con datos sintéticos y loopback para mTLS.

| Superficie | Tratamiento aplicado |
| --- | --- |
| Configuraciones y evidencia | Se describen capacidades, estados y límites. Se excluyen configuraciones reales, reglas de actuación, rutas de acceso, versiones del entorno privado e identificadores de instalación. |
| Material sensible | Se excluyen credenciales, autenticación almacenada, IP y MAC reales, dominios privados, coordenadas, imágenes originales, datos personales o comerciales, bases, trazas y logs originales. Las constancias académicas permanecen fuera del portfolio. |
| Política criptográfica | La exclusión cubre certificados y autoridades de cualquier origen y clase, claves públicas o privadas, solicitudes de firma, huellas de certificados, almacenes, tokens, bloques PEM y equivalentes. Se aplica al árbol, archivos ignorados, documentación, muestras, ZIP, índice e historial de Git. |
| Demostración mTLS | La generación se limita a un directorio temporal externo. La demo detiene la generación si el directorio temporal apunta al portfolio. El contexto de limpieza elimina los archivos al salir. Su alcance se comprobó ante éxito y fallos controlables. Las salidas muestran resultados de autenticación y autorización. |
| Repositorio y paquete | El ZIP se genera desde el manifiesto. Las únicas imágenes son dos muestras WebP sintéticas sin metadatos identificables. Git, material temporal, respaldos y archivos de dependencia quedan fuera. Se verificaron nombres relativos y contenido de cada entrada. |
| Derechos y licencias | Se preparó código de demo independiente y se verificó la licencia MIT-CMU del wheel de Pillow usado. Las herramientas y los recursos de los proyectos originales permanecen fuera de la distribución. El repositorio del portfolio carece de una licencia abierta aplicada automáticamente. La autorización de publicación queda a cargo del titular. |

Las exclusiones de `.gitignore` son preventivas. La verificación compara el manifiesto con el contenido, el índice, el primer commit y el ZIP. Cualquier cambio posterior exige revisar la nueva selección antes de publicar.
