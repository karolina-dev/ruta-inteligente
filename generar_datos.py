import pandas as pd

# Datos simulados de trayectos en el sistema de transporte
data = {
    "origen": ["A", "A", "B", "C", "C", "D", "E"],
    "destino": ["B", "C", "C", "E", "D", "F", "F"],
    "linea": ["L1", "L1", "L2", "L1", "L4", "L3", "L2"],
    "tiempo_min": [3, 7, 4, 6, 5, 10, 7],
    "transbordos": [0, 1, 0, 1, 0, 0, 0],
    "congestion": ["baja", "media", "media", "alta", "alta", "baja", "media"]
}

df = pd.DataFrame(data)
df.to_csv("data/rutas_transporte.csv", index=False)
print(" Archivo 'data/rutas_transporte.csv' generado con éxito.")
