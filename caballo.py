# Tamaño del tablero de ajedrez (8x8)
N = 8

# Movimientos posibles del caballo en ejes (X, Y)
MOVIMIENTOS_X = [2, 1, -1, -2, -2, -1, 1, 2]
MOVIMIENTOS_Y = [1, 2, 2, 1, -1, -2, -2, -1]

def es_valido(x, y, tablero):
    """Verifica si la casilla está dentro del tablero y no ha sido visitada."""
    return 0 <= x < N and 0 <= y < N and tablero[x][y] == -1

def contar_accesos(x, y, tablero):
    """Cuenta cuántos movimientos válidos se pueden hacer desde (x, y)."""
    count = 0
    for i in range(8):
        nx, ny = x + MOVIMIENTOS_X[i], y + MOVIMIENTOS_Y[i]
        if es_valido(nx, ny, tablero):
            count += 1
    return count

def obtener_movimientos_ordenados(x, y, tablero):
    """Devuelve los próximos movimientos ordenados por la regla de Warnsdorff (menor acceso primero)."""
    movimientos = []
    for i in range(8):
        nx, ny = x + MOVIMIENTOS_X[i], y + MOVIMIENTOS_Y[i]
        if es_valido(nx, ny, tablero):
            accesos = contar_accesos(nx, ny, tablero)
            movimientos.append((accesos, nx, ny))
    
    # Ordenar por el número de accesos (Heurística de Warnsdorff)
    movimientos.sort(key=lambda t: t[0])
    return movimientos

def resolver_recorrido_caballo():
    # Inicializar el tablero con -1 (no visitado)
    tablero = [[-1 for _ in range(N)] for _ in range(N)]
    
    # Posición inicial del caballo (puedes cambiarla, ej: 0, 0)
    x_inicio, y_inicio = 0, 0
    tablero[x_inicio][y_inicio] = 1 # Primer movimiento
    
    if backtracking_caballo(x_inicio, y_inicio, 2, tablero):
        imprimir_tablero(tablero)
    else:
        print("No se encontró una solución.")

def backtracking_caballo(x, y, contador_movimientos, tablero):
    """Función recursiva de búsqueda con vuelta atrás."""
    # Si ya visitamos las N*N casillas, terminamos
    if contador_movimientos > N * N:
        return True
    
    # Obtener movimientos optimizados por Warnsdorff
    proximos_movimientos = obtener_movimientos_ordenados(x, y, tablero)
    
    for _, nx, ny in proximos_movimientos:
        tablero[nx][ny] = contador_movimientos
        
        # Intentar resolver desde esta nueva posición
        if backtracking_caballo(nx, ny, contador_movimientos + 1, tablero):
            return True
        
        # Si no funcionó, hacemos Backtrack (deshacemos el movimiento)
        tablero[nx][ny] = -1
        
    return False

def imprimir_tablero(tablero):
    """Imprime el tablero de forma visualmente agradable."""
    for fila in tablero:
        print(" ".join(f"{celda:02d}" for celda in fila))

# Ejecutar el algoritmo
if __name__ == "__main__":
    print("Calculando el recorrido del caballo...")
    resolver_recorrido_caballo()
