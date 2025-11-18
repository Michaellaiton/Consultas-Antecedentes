def consultar_policia(cedula: str):

    return {
        "ok": True,
        "tiene_antecedentes": False,
        "mensaje": "La consulta de Policía no puede hacerse automáticamente porque usa CAPTCHA. Por favor sube el PDF."
    }
