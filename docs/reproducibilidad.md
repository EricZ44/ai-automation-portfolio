# Instalación y ejecución local

[Inicio](../README.md) · [Salidas](salidas-de-demostraciones.md) · [Pruebas](informe-de-pruebas.md)

Usar Python 3.13 o 3.14. WebP requiere Pillow con soporte WebP y la instalación de referencia usa la [versión fijada](../07-data-processing/requirements.txt). Infraestructura necesita OpenSSL en `PATH`, acceso a loopback y un directorio temporal externo al portfolio. Las otras tres demos usan la biblioteca estándar.

## Windows · PowerShell

```powershell
python -m venv .venv
$Python = ".\.venv\Scripts\python.exe"
& $Python -m pip install -r 07-data-processing/requirements.txt
& $Python -m pip check
Get-Command openssl
& $Python -B 01-applied-ai/flujo_demo.py
```

## Linux · terminal

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r 07-data-processing/requirements.txt
python -m pip check
command -v openssl
python -B 01-applied-ai/flujo_demo.py
```

## Demos y pruebas

Desde la raíz del portfolio, usar el Python del entorno virtual. En PowerShell, reemplazar `python` por `& $Python` en los ejemplos.

```text
python -B 01-applied-ai/flujo_demo.py
python -B 03-cotex-security/eventos.py
python -B 06-business-automation/prepedidos.py
python -B 07-data-processing/webp_demo.py
python -B 05-secure-infrastructure/tunel_demo.py
```

El [informe de pruebas](informe-de-pruebas.md) contiene los comandos de regresión. WebP permite conservar las salidas en un directorio nuevo con `--output .demo-output/webp`.

## Instalación y uso sin conexión

Con un wheel de Pillow compatible ya disponible, sustituir el paso de instalación por este comando y usar el Python del entorno virtual.

```text
python -m pip install --no-index --find-links RUTA_WHEELS -r 07-data-processing/requirements.txt
```

Una vez instaladas las dependencias, las demos se ejecutan sin Internet. La demo mTLS usa únicamente loopback y elimina el material generado al terminar. Si el directorio temporal del sistema está dentro del portfolio, la ejecución se detiene antes de generar material.
