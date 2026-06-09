# normas.py - Cláusulas de normas ISO soportadas

CLAUSULAS_ISO_9001 = {
    "4": "Contexto de la organización",
    "5": "Liderazgo",
    "6": "Planificación",
    "7": "Apoyo",
    "8": "Operación",
    "9": "Evaluación del desempeño",
    "10": "Mejora",
}

CLAUSULAS_ISO_14001 = {
    "4": "Contexto de la organización",
    "5": "Liderazgo",
    "6": "Planificación",
    "7": "Apoyo",
    "8": "Operación",
    "9": "Evaluación del desempeño",
    "10": "Mejora",
}

CLAUSULAS_ISO_45001 = {
    "4": "Contexto de la organización",
    "5": "Liderazgo y participación de los trabajadores",
    "6": "Planificación",
    "7": "Apoyo",
    "8": "Operación",
    "9": "Evaluación del desempeño",
    "10": "Mejora",
}

NORMAS_DISPONIBLES = {
    "ISO 9001:2015": CLAUSULAS_ISO_9001,
    "ISO 14001:2015": CLAUSULAS_ISO_14001,
    "ISO 45001:2018": CLAUSULAS_ISO_45001,
}

NIVELES_MADUREZ = {
    0: "Inexistente",
    1: "Inicial",
    2: "Repetible",
    3: "Definido",
    4: "Gestionado",
    5: "Optimizado",
}
