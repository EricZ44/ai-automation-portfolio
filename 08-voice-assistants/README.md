# Asistentes de voz

[Inicio](../README.md) · [Evidencias por completar](../docs/evidencias-adicionales.md)

**Estado · prototipo experimental que no alcanzó el objetivo.** Eric buscó encadenar entrada de voz, transcripción, respuesta de un modelo de lenguaje y síntesis. Probó un enfoque local o híbrido y confirmó que el resultado no fue satisfactorio.

El relevamiento encontró dos pipelines con conversación, STT y TTS configurados. Whisper, Piper y Wyoming figuran como antecedentes de experimentación. La consulta no confirmó la disponibilidad actual de Whisper ni Piper, ni resultados reproducibles de un recorrido completo.

Eric identificó el objetivo y evaluó el resultado. La capacidad de cómputo es una hipótesis sin medición que la confirme. Antes de decidir entre un modelo ligero, procesamiento distribuido o ejecución híbrida, un ensayo con audio sintético podría medir latencia y recursos por etapa. Este caso se presenta como [aprendizaje de ingeniería](../docs/aprendizajes-de-ingenieria.md).
