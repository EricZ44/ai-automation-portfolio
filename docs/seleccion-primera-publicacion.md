# Selección para revisión y primera publicación

[Inicio](../README.md) · [Manifiesto v1.0](archivos-candidatos.md) · [Seguridad y privacidad](seguridad-y-privacidad.md)

La apertura recomendada presenta **IA aplicada, desarrollo asistido por agentes, IoT y automatización**, seguida por Cotex, infraestructura segura, Belle Femme y WebP. El contenido de meteorología y voz aparece con su estado documentado y aporta contexto al [caso de aprendizajes](aprendizajes-de-ingenieria.md).

El ZIP v1.0 contiene los archivos del manifiesto, las cinco demos y sus salidas sintéticas. La selección presenta estados de formación y niveles de evidencia explícitos.

## Pasos después de la autorización expresa

1. En GitHub, bajo la cuenta `EricZ44`, crear `ai-automation-portfolio` con visibilidad **Private**. Dejarlo vacío para conservar el primer commit local y los derechos del material.
2. Revisar el commit entregado con `git log -1 --format=oneline` y comparar `git ls-tree -r --name-only HEAD` con el [manifiesto](archivos-candidatos.md). Comprobar que el árbol de trabajo esté limpio y confirmar el destino privado.
3. Agregar el remoto y enviar exclusivamente el commit de la rama local a `main`.

```text
git remote add origin https://github.com/EricZ44/ai-automation-portfolio.git
git push -u origin HEAD:main
```

4. Confirmar que el repositorio figure como **Private**, que el primer commit coincida y que el README y las dos muestras se rendericen. Cualquier cambio posterior de visibilidad requiere otra autorización.
