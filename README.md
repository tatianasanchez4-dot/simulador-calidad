# Simulador de Gestión de la Calidad

Herramienta educativa para simular procesos de gestión de calidad basados en normas ISO (9001, 14001, 45001).

## Características

- Evaluación de conformidad por cláusula ISO
- Cálculo del índice de madurez del sistema de gestión
- Reporte de no conformidades y oportunidades de mejora
- Soporte para ISO 9001:2015, ISO 14001:2015 e ISO 45001:2018

## Instalación

```bash
pip install -r requirements.txt
```

## Uso

```bash
python main.py
```

## Estructura del proyecto

```
simulador-calidad/
├── main.py           # Punto de entrada
├── simulador.py      # Lógica principal del simulador
├── normas.py         # Definición de cláusulas ISO
├── reporte.py        # Generación de reportes
├── tests/
│   └── test_simulador.py
└── README.md
```

## Licencia

MIT
