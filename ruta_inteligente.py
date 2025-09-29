"""
ruta_inteligente.py
Sistema simple que, a partir de una base de conocimiento (hechos/reglas),
encuentra la mejor ruta entre dos paradas en un sistema de transporte masivo.

Uso:
    python ruta_inteligente.py origen destino

Ejemplo:
    python ruta_inteligente.py "Estacion A" "Estacion F"
"""

import sys
import heapq
from collections import defaultdict, namedtuple

# --- Definición de la base de conocimiento (hechos) ---
# Cada arista: (origen, destino, linea, tiempo_minutos)
# Nota: si el sistema es bidireccional, agregamos ambas direcciones.
HECHOS = [
    ("Estacion A", "Estacion B", "L1", 3),
    ("Estacion B", "Estacion C", "L1", 4),
    ("Estacion C", "Estacion D", "L1", 5),
    ("Estacion B", "Estacion E", "L2", 6),
    ("Estacion E", "Estacion F", "L2", 4),
    ("Estacion D", "Estacion F", "L3", 7),
    ("Estacion C", "Estacion F", "L4", 10),
    # transfer nodes: same estación, distinto línea, tiempo de transbordo en minutos
]

# Transbordos: (estacion, linea_from, linea_to, tiempo_transbordo_min)
TRANSBORDOS = [
    ("Estacion B", "L1", "L2", 2),
    ("Estacion C", "L1", "L4", 3),
    ("Estacion D", "L1", "L3", 2),
    # puede añadirse transbordo para la misma línea (tiempo 0)
]

# --- Construcción del grafo a partir de hechos ---
# Nodo en el grafo será (estacion, linea) para modelar transbordos como aristas con coste.
Node = namedtuple("Node", ["station", "line"])

def construir_grafo(hechos, transbordos):
    adj = defaultdict(list)  # {Node: [(Node, coste, acción), ...]}
    estaciones_por_linea = defaultdict(set)

    # Añadir trayectos (bidireccionales)
    for origen, destino, linea, tiempo in hechos:
        n1 = Node(origen, linea)
        n2 = Node(destino, linea)
        estaciones_por_linea[linea].add(origen)
        estaciones_por_linea[linea].add(destino)
        adj[n1].append((n2, tiempo, f"ir {origen} -> {destino} en {linea}"))
        adj[n2].append((n1, tiempo, f"ir {destino} -> {origen} en {linea}"))

    # Añadir transbordos (direccional si es necesario; asumimos bidireccional con mismo tiempo)
    for estacion, linea_from, linea_to, ttrans in transbordos:
        a = Node(estacion, linea_from)
        b = Node(estacion, linea_to)
        adj[a].append((b, ttrans, f"transbordo {linea_from} -> {linea_to} en {estacion}"))
        adj[b].append((a, ttrans, f"transbordo {linea_to} -> {linea_from} en {estacion}"))

    return adj

# --- Función para generar nodos iniciales (una estación puede pertenecer a varias líneas) ---
def nodos_iniciales(estacion, adj):
    # buscamos todos los nodos cuya station == estacion
    nodos = [n for n in adj if n.station == estacion]
    # Si no hay nodos (estación desconocida), devolvemos None
    return nodos

# --- Dijkstra que retorna la mejor ruta en tiempo (considerando nodos station+line) ---
def dijkstra(adj, origen_station, destino_station):
    start_nodes = nodos_iniciales(origen_station, adj)
    goal_nodes = set(nodos_iniciales(destino_station, adj))

    if not start_nodes:
        raise ValueError(f"Estación origen '{origen_station}' no encontrada en la base de conocimiento.")
    if not goal_nodes:
        raise ValueError(f"Estación destino '{destino_station}' no encontrada en la base de conocimiento.")

    # heap: (coste_acumulado, contador, nodo_actual, ruta_accion)
    heap = []
    contador = 0
    for s in start_nodes:
        heapq.heappush(heap, (0, contador, s, []))
        contador += 1

    visitados = {}  # nodo -> mejor coste encontrado

    while heap:
        coste, _, nodo, acciones = heapq.heappop(heap)
        if nodo in visitados and coste > visitados[nodo]:
            continue
        visitados[nodo] = coste

        if nodo in goal_nodes:
            # reconstruimos ruta en términos de estaciones y acciones 
            ruta = {
                "coste_minutos": coste,
                "final_node": nodo,
                "acciones": acciones
            }
            return ruta

        for vecino, peso, accion in adj.get(nodo, []):
            nuevo_coste = coste + peso
            if vecino not in visitados or nuevo_coste < visitados.get(vecino, float("inf")):
                heapq.heappush(heap, (nuevo_coste, contador, vecino, acciones + [(nodo, accion, vecino, peso)]))
                contador += 1

    return None  # no hay ruta

# --- Utilidad para imprimir una ruta legible ---
def formatear_ruta(ruta):
    if ruta is None:
        return "No se encontró ruta."
    lines = []
    total = ruta["coste_minutos"]
    actions = ruta["acciones"]
    if not actions:
        return f"Ya estás en la estación destino (0 min). Nodo final: {ruta['final_node']}"
    lines.append(f"Tiempo total estimado: {total} minutos")
    lines.append("Pasos:")
    for idx, (nodo_from, accion, nodo_to, peso) in enumerate(actions, start=1):
        lines.append(f"  {idx}. {accion} (duración {peso} min) -> llega a {nodo_to.station} [{nodo_to.line}]")
    return "\n".join(lines)

# --- Ejecución principal ---
def main(argv):
    if len(argv) != 3:
        print("Uso: python ruta_inteligente.py \"Estacion Origen\" \"Estacion Destino\"")
        return

    origen = argv[1]
    destino = argv[2]

    adj = construir_grafo(HECHOS, TRANSBORDOS)

    try:
        ruta = dijkstra(adj, origen, destino)
        salida = formatear_ruta(ruta)
        print(salida)
    except ValueError as e:
        print("Error:", e)

if __name__ == "__main__":
    main(sys.argv)
