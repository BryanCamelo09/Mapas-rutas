import heapq

# ==============================
# 1. BASE DE CONOCIMIENTO
# ==============================

# Grafo del sistema de transporte (nodos = estaciones)
grafo = {
    "A": [("B", 5), ("C", 10)],
    "B": [("A", 5), ("D", 3), ("E", 7)],
    "C": [("A", 10), ("F", 2)],
    "D": [("B", 3), ("G", 4)],
    "E": [("B", 7), ("G", 1)],
    "F": [("C", 2), ("G", 6)],
    "G": [("D", 4), ("E", 1), ("F", 6)]
}

# Reglas del sistema experto
reglas = {
    "minimizar_tiempo": True,
    "evitar_transbordos": False,
    "penalizacion_transbordo": 2,
    "evitar_estaciones": [],  # Ej: ["C"]
    "horario_pico": False
}


# ==============================
# 2. MOTOR DE INFERENCIA
# ==============================

def aplicar_reglas(costo, transbordos, nodo_actual, vecino, reglas):
    """
    Ajusta el costo según las reglas del sistema experto.
    """

    costo_modificado = costo

    # Penalizar transbordos
    if reglas.get("evitar_transbordos", False):
        costo_modificado += transbordos * reglas.get("penalizacion_transbordo", 0)

    # Evitar estaciones específicas
    if vecino in reglas.get("evitar_estaciones", []):
        return float("inf")

    # Simular tráfico en hora pico
    if reglas.get("horario_pico", False):
        costo_modificado *= 1.3  # aumenta el costo un 30%

    return costo_modificado


# ==============================
# 3. ALGORITMO DE BÚSQUEDA
# ==============================

def mejor_ruta(grafo, inicio, destino, reglas):
    """
    Implementación de Dijkstra con reglas inteligentes.
    """

    cola_prioridad = []
    heapq.heappush(cola_prioridad, (0, inicio, [inicio], 0))

    visitados = set()

    while cola_prioridad:
        costo_actual, nodo_actual, camino, transbordos = heapq.heappop(cola_prioridad)

        if nodo_actual in visitados:
            continue

        visitados.add(nodo_actual)

        # Si llegamos al destino
        if nodo_actual == destino:
            return camino, costo_actual

        # Explorar vecinos
        for vecino, peso in grafo.get(nodo_actual, []):
            if vecino in visitados:
                continue

            nuevo_costo = costo_actual + peso
            nuevos_transbordos = transbordos + 1

            # Aplicar reglas
            costo_final = aplicar_reglas(
                nuevo_costo,
                nuevos_transbordos,
                nodo_actual,
                vecino,
                reglas
            )

            heapq.heappush(
                cola_prioridad,
                (costo_final, vecino, camino + [vecino], nuevos_transbordos)
            )

    return None, float("inf")


# ==============================
# 4. INTERFAZ DE USUARIO SIMPLE
# ==============================

def ejecutar_sistema():
    print("=== SISTEMA INTELIGENTE DE RUTAS ===")

    inicio = input("Ingrese estación de inicio: ").strip().upper()
    destino = input("Ingrese estación de destino: ").strip().upper()

    if inicio not in grafo or destino not in grafo:
        print("❌ Estaciones no válidas")
        return

    ruta, costo = mejor_ruta(grafo, inicio, destino, reglas)

    if ruta:
        print("\n✅ Mejor ruta encontrada:")
        print(" -> ".join(ruta))
        print(f"⏱️ Costo total: {round(costo, 2)}")
    else:
        print("❌ No se encontró ruta")


# ==============================
# 5. EJECUCIÓN
# ==============================

if __name__ == "__main__":
    ejecutar_sistema()