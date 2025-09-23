def imprimir_matriz(matriz, nombre="Matriz"):
    """Función auxiliar para imprimir matrices de forma legible"""
    print(f"\n{nombre}:")
    for fila in matriz:
        print([round(x, 6) if isinstance(x, float) else x for x in fila])

def copiar_matriz(matriz):
    """Crea una copia profunda de la matriz"""
    return [[elemento for elemento in fila] for fila in matriz]

def multiplicar_matrices(A, x):
    """Multiplica matriz A por vector x"""
    resultado = []
    for i in range(len(A)):
        suma = 0
        for j in range(len(x)):
            suma += A[i][j] * x[j]
        resultado.append(suma)
    return resultado

def calcular_residuo(A, x, b):
    """Calcula el residuo r = Ax - b para verificar la solución"""
    Ax = multiplicar_matrices(A, x)
    residuo = []
    for i in range(len(b)):
        residuo.append(Ax[i] - b[i])
    return residuo

def norma_vector(vector):
    """Calcula la norma euclidiana de un vector"""
    suma = sum(x**2 for x in vector)
    return suma**0.5

# =============================================================================
# MÉTODOS DIRECTOS
# =============================================================================

def eliminacion_gauss(A, b):
    """
    Método de Eliminación de Gauss
    
    Resuelve el sistema Ax = b mediante eliminación gaussiana y sustitución
    hacia atrás.
    
    Args:
        A: Matriz de coeficientes (lista de listas)
        b: Vector de términos independientes (lista)
    
    Returns:
        Lista con la solución del sistema
    """
    print("=== MÉTODO DE ELIMINACIÓN DE GAUSS ===")
    
    n = len(A)
    # Crear matriz aumentada
    matriz_aumentada = []
    for i in range(n):
        fila = A[i][:] + [b[i]]  # Copiar fila y agregar término independiente
        matriz_aumentada.append(fila)
    
    imprimir_matriz(matriz_aumentada, "Matriz aumentada inicial")
    
    # Eliminación hacia adelante
    for k in range(n-1):
        print(f"\nPaso {k+1} de eliminación:")
        
        # Buscar el pivote (elemento diagonal)
        if abs(matriz_aumentada[k][k]) < 1e-10:
            print("Error: Pivote muy pequeño o cero")
            return None
        
        # Eliminar elementos debajo del pivote
        for i in range(k+1, n):
            factor = matriz_aumentada[i][k] / matriz_aumentada[k][k]
            print(f"  Factor m[{i}][{k}] = {factor:.6f}")
            
            for j in range(k, n+1):
                matriz_aumentada[i][j] -= factor * matriz_aumentada[k][j]
        
        imprimir_matriz(matriz_aumentada, f"Después del paso {k+1}")
    
    # Sustitución hacia atrás
    print("\nSustitución hacia atrás:")
    x = [0] * n
    
    for i in range(n-1, -1, -1):
        suma = matriz_aumentada[i][n]  # Término independiente
        
        for j in range(i+1, n):
            suma -= matriz_aumentada[i][j] * x[j]
        
        x[i] = suma / matriz_aumentada[i][i]
        print(f"x[{i}] = {x[i]:.6f}")
    
    return x

def gauss_jordan(A, b):
    """
    Método de Gauss-Jordan
    
    Resuelve el sistema Ax = b transformando la matriz en matriz identidad.
    
    Args:
        A: Matriz de coeficientes
        b: Vector de términos independientes
    
    Returns:
        Lista con la solución del sistema
    """
    print("\n=== MÉTODO DE GAUSS-JORDAN ===")
    
    n = len(A)
    # Crear matriz aumentada
    matriz_aumentada = []
    for i in range(n):
        fila = A[i][:] + [b[i]]
        matriz_aumentada.append(fila)
    
    imprimir_matriz(matriz_aumentada, "Matriz aumentada inicial")
    
    # Eliminación de Gauss-Jordan
    for k in range(n):
        print(f"\nPaso {k+1}:")
        
        # Verificar pivote
        if abs(matriz_aumentada[k][k]) < 1e-10:
            print("Error: Pivote muy pequeño o cero")
            return None
        
        # Normalizar la fila del pivote
        pivote = matriz_aumentada[k][k]
        print(f"  Normalizando fila {k} dividiendo por {pivote:.6f}")
        
        for j in range(n+1):
            matriz_aumentada[k][j] /= pivote
        
        # Eliminar elementos en toda la columna (arriba y abajo del pivote)
        for i in range(n):
            if i != k:
                factor = matriz_aumentada[i][k]
                if abs(factor) > 1e-10:
                    print(f"  Eliminando en fila {i}, factor = {factor:.6f}")
                    for j in range(n+1):
                        matriz_aumentada[i][j] -= factor * matriz_aumentada[k][j]
        
        imprimir_matriz(matriz_aumentada, f"Después del paso {k+1}")
    
    # Extraer solución (última columna)
    x = [matriz_aumentada[i][n] for i in range(n)]
    print(f"\nSolución: {[round(xi, 6) for xi in x]}")
    
    return x

# =============================================================================
# FUNCIONES AUXILIARES PARA MÉTODOS ITERATIVOS
# =============================================================================

def es_diagonal_dominante(A):
    """
    Verifica si una matriz es diagonal dominante
    
    Una matriz es diagonal dominante si para cada fila i:
    |a_ii| > suma(|a_ij|) para j != i
    """
    n = len(A)
    
    for i in range(n):
        diagonal = abs(A[i][i])
        suma_otros = sum(abs(A[i][j]) for j in range(n) if j != i)
        
        if diagonal <= suma_otros:
            return False
    
    return True

def verificar_convergencia(A):
    """Verifica y muestra información sobre convergencia"""
    if es_diagonal_dominante(A):
        print("✓ La matriz ES diagonal dominante - Convergencia garantizada")
        return True
    else:
        print("✗ La matriz NO es diagonal dominante - Convergencia no garantizada")
        print("  Los métodos iterativos pueden no converger")
        return False

# =============================================================================
# MÉTODOS ITERATIVOS
# =============================================================================

def metodo_jacobi(A, b, x0=None, max_iter=100, tolerancia=1e-6):
    """
    Método de Jacobi
    
    Resuelve el sistema mediante iteraciones simultáneas:
    x_i^(k+1) = (b_i - suma(a_ij * x_j^(k))) / a_ii para j != i
    
    Args:
        A: Matriz de coeficientes
        b: Vector de términos independientes
        x0: Vector inicial (si es None, usa ceros)
        max_iter: Máximo número de iteraciones
        tolerancia: Criterio de convergencia
    
    Returns:
        Tupla (solución, número_iteraciones, convergió)
    """
    print("\n=== MÉTODO DE JACOBI ===")
    
    n = len(A)
    
    # Verificar condiciones de convergencia
    verificar_convergencia(A)
    
    # Vector inicial
    if x0 is None:
        x = [0.0] * n
    else:
        x = x0[:]
    
    print(f"Vector inicial: {[round(xi, 6) for xi in x]}")
    print(f"Tolerancia: {tolerancia}")
    print(f"Máximo de iteraciones: {max_iter}")
    
    # Verificar que no hay ceros en la diagonal
    for i in range(n):
        if abs(A[i][i]) < 1e-10:
            print("Error: Elemento cero en la diagonal")
            return None, 0, False
    
    print("\nIteraciones:")
    print("Iter\t" + "\t".join([f"x[{i}]" for i in range(n)]) + "\tError")
    print("-" * (10 + 15*n))
    
    for iteracion in range(max_iter):
        x_nuevo = [0.0] * n
        
        # Calcular nuevos valores simultáneamente
        for i in range(n):
            suma = 0
            for j in range(n):
                if i != j:
                    suma += A[i][j] * x[j]  # Usar valores de iteración anterior
            
            x_nuevo[i] = (b[i] - suma) / A[i][i]
        
        # Calcular error (norma de la diferencia)
        error = max(abs(x_nuevo[i] - x[i]) for i in range(n))
        
        # Mostrar progreso
        valores_str = "\t".join([f"{xi:.6f}" for xi in x_nuevo])
        print(f"{iteracion+1}\t{valores_str}\t{error:.2e}")
        
        # Verificar convergencia
        if error < tolerancia:
            print(f"\n✓ Convergencia alcanzada en {iteracion+1} iteraciones")
            return x_nuevo, iteracion+1, True
        
        x = x_nuevo[:]
    
    print(f"\n✗ No se alcanzó convergencia en {max_iter} iteraciones")
    return x, max_iter, False

def metodo_gauss_seidel(A, b, x0=None, max_iter=100, tolerancia=1e-6):
    """
    Método de Gauss-Seidel
    
    Similar a Jacobi pero usa inmediatamente los valores calculados
    en la misma iteración.
    
    Args:
        A: Matriz de coeficientes
        b: Vector de términos independientes
        x0: Vector inicial
        max_iter: Máximo número de iteraciones
        tolerancia: Criterio de convergencia
    
    Returns:
        Tupla (solución, número_iteraciones, convergió)
    """
    print("\n=== MÉTODO DE GAUSS-SEIDEL ===")
    
    n = len(A)
    
    # Verificar condiciones de convergencia
    verificar_convergencia(A)
    
    # Vector inicial
    if x0 is None:
        x = [0.0] * n
    else:
        x = x0[:]
    
    print(f"Vector inicial: {[round(xi, 6) for xi in x]}")
    print(f"Tolerancia: {tolerancia}")
    
    # Verificar diagonal
    for i in range(n):
        if abs(A[i][i]) < 1e-10:
            print("Error: Elemento cero en la diagonal")
            return None, 0, False
    
    print("\nIteraciones:")
    print("Iter\t" + "\t".join([f"x[{i}]" for i in range(n)]) + "\tError")
    print("-" * (10 + 15*n))
    
    for iteracion in range(max_iter):
        x_anterior = x[:]
        
        # Calcular nuevos valores usando inmediatamente los valores actualizados
        for i in range(n):
            suma = 0
            
            # Usar valores ya actualizados en esta iteración
            for j in range(i):
                suma += A[i][j] * x[j]
            
            # Usar valores de iteración anterior
            for j in range(i+1, n):
                suma += A[i][j] * x[j]
            
            x[i] = (b[i] - suma) / A[i][i]
        
        # Calcular error
        error = max(abs(x[i] - x_anterior[i]) for i in range(n))
        
        # Mostrar progreso
        valores_str = "\t".join([f"{xi:.6f}" for xi in x])
        print(f"{iteracion+1}\t{valores_str}\t{error:.2e}")
        
        # Verificar convergencia
        if error < tolerancia:
            print(f"\n✓ Convergencia alcanzada en {iteracion+1} iteraciones")
            return x, iteracion+1, True
    
    print(f"\n✗ No se alcanzó convergencia en {max_iter} iteraciones")
    return x, max_iter, False

# =============================================================================
# FUNCIÓN PRINCIPAL PARA PRUEBAS
# =============================================================================

def resolver_sistema_completo(A, b, descripcion="Sistema"):
    """
    Resuelve un sistema con todos los métodos y compara resultados
    """
    print("=" * 80)
    print(f"RESOLVIENDO {descripcion.upper()}")
    print("=" * 80)
    
    print("Matriz A:")
    imprimir_matriz(A)
    print(f"Vector b: {b}")
    
    # Verificar si es diagonal dominante
    print(f"\nDiagonal dominante: {'Sí' if es_diagonal_dominante(A) else 'No'}")
    
    # Resolver con métodos directos
    print("\n" + "="*50)
    print("MÉTODOS DIRECTOS")
    print("="*50)
    
    sol_gauss = eliminacion_gauss(copiar_matriz(A), b[:])
    sol_jordan = gauss_jordan(copiar_matriz(A), b[:])
    
    # Resolver con métodos iterativos
    print("\n" + "="*50)
    print("MÉTODOS ITERATIVOS")
    print("="*50)
    
    sol_jacobi, iter_jacobi, conv_jacobi = metodo_jacobi(A, b)
    sol_gauss_seidel, iter_gs, conv_gs = metodo_gauss_seidel(A, b)
    
    # Verificar soluciones calculando residuos
    print("\n" + "="*50)
    print("VERIFICACIÓN DE SOLUCIONES (RESIDUOS)")
    print("="*50)
    
    soluciones = [
        ("Eliminación de Gauss", sol_gauss),
        ("Gauss-Jordan", sol_jordan),
        ("Jacobi", sol_jacobi if conv_jacobi else None),
        ("Gauss-Seidel", sol_gauss_seidel if conv_gs else None)
    ]
    
    for nombre, solucion in soluciones:
        if solucion:
            residuo = calcular_residuo(A, solucion, b)
            norma_residuo = norma_vector(residuo)
            print(f"{nombre}:")
            print(f"  Solución: {[round(x, 6) for x in solucion]}")
            print(f"  Residuo: {[round(r, 8) for r in residuo]}")
            print(f"  Norma del residuo: {norma_residuo:.2e}")
        else:
            print(f"{nombre}: No convergió")
        print()

# =============================================================================
# SISTEMAS DE PRUEBA
# =============================================================================

def main():
    """Función principal que ejecuta todas las pruebas"""
    
    print("MÉTODOS NUMÉRICOS PARA SISTEMAS DE ECUACIONES LINEALES")
    print("Implementación sin librerías externas")
    print("=" * 80)
    
    # Sistema 1: Matriz diagonal dominante
    print("\n\nSISTEMA 1: MATRIZ DIAGONAL DOMINANTE")
    A1 = [
        [10, -1, 2],
        [-1, 11, -1],
        [2, -1, 10]
    ]
    b1 = [6, 25, -11]
    
    resolver_sistema_completo(A1, b1, "Sistema 1 (Diagonal Dominante)")
    
    # Sistema 2: Matriz NO diagonal dominante
    print("\n\nSISTEMA 2: MATRIZ NO DIAGONAL DOMINANTE")
    A2 = [
        [1, 2, 3],
        [2, 1, 1],
        [3, 1, 1]
    ]
    b2 = [14, 8, 8]
    
    resolver_sistema_completo(A2, b2, "Sistema 2 (No Diagonal Dominante)")
    
    print("\nEjecución completa finalizada.")

if __name__ == "__main__":
    main()