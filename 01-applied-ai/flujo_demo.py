"""Prueba local de selección, validación y respaldo para una tarea de imagen."""

import json


SYNTHETIC_IMAGE = b"P6\n2 1\n255\n\xff\xaa\x00\x0a\x52\x96"
ALLOWED_DECISIONS = {"review", "no_action"}


def valid_response(response):
    if not isinstance(response, dict) or set(response) != {"decision", "summary"}:
        return False
    decision = response["decision"]
    summary = response["summary"]
    return (
        isinstance(decision, str)
        and decision in ALLOWED_DECISIONS
        and isinstance(summary, str)
        and 1 <= len(summary.strip()) <= 160
        and summary.isprintable()
    )


def analyze(image, primary, fallback):
    """Recibe dos adaptadores en memoria y permite un único intento por cada uno."""
    attempts = []
    for name, provider in (primary, fallback):
        try:
            response = provider(image)
        except TimeoutError:
            attempts.append({"provider": name, "result": "timeout"})
            continue
        if valid_response(response):
            attempts.append({"provider": name, "result": "accepted"})
            return {"status": "validated", "response": response, "attempts": attempts}
        attempts.append({"provider": name, "result": "invalid_response"})
    return {"status": "manual_review", "response": None, "attempts": attempts}


def demo():
    def accepted(image):
        if image != SYNTHETIC_IMAGE:
            raise ValueError("La demostración utiliza únicamente la imagen sintética incluida")
        return {"decision": "review", "summary": "Escena de dos píxeles para revisión humana"}

    def unexpected_schema(_image):
        return {"description": "Respuesta simulada sin el contrato esperado"}

    reader = ("lector-simulado", accepted)
    invalid = ("principal-simulado", unexpected_schema)
    return {
        "principal_valido": analyze(SYNTHETIC_IMAGE, reader, invalid),
        "respaldo_tras_respuesta_invalida": analyze(SYNTHETIC_IMAGE, invalid, reader),
    }


if __name__ == "__main__":
    print(json.dumps(demo(), ensure_ascii=True, indent=2))
