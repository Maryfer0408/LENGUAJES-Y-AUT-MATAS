def pertenece_a_lenguaje_l(cadena):
    """
    Verifica si una cadena pertenece al lenguaje L.
    L = {cadenas que inician con 'a' y terminan con 'x'}
    
    Args:
        cadena (str): La cadena a verificar
    
    Returns:
        bool: True si pertenece al lenguaje L, False en caso contrario
    """
    # Verificar que la cadena no esté vacía
    if len(cadena) == 0:
        return False
    
    # Verificar que inicie con 'a' y termine con 'x'
    return cadena[0] == 'a' and cadena[-1] == 'x'

def mostrar_analisis(cadena, resultado):
    """
    Muestra el análisis detallado de una cadena
    """
    if len(cadena) == 0:
        print(f"Cadena vacía -> NO pertenece al lenguaje L")
        return
    
    primer_simbolo = cadena[0]
    ultimo_simbolo = cadena[-1]
    
    print(f"Cadena: '{cadena}'")
    print(f"  - Primer símbolo: '{primer_simbolo}'")
    print(f"  - Último símbolo: '{ultimo_simbolo}'")
    print(f"  - Inicia con 'a': {'Sí' if primer_simbolo == 'a' else 'No'}")
    print(f"  - Termina con 'x': {'Sí' if ultimo_simbolo == 'x' else 'No'}")
    print(f"  - Resultado: {'SÍ pertenece al lenguaje L' if resultado else 'NO pertenece al lenguaje L'}")

def main():
    """
    Programa principal interactivo
    """
    print("=== VERIFICADOR DEL LENGUAJE L ===")
    print("L = {cadenas que inician con 'a' y terminan con 'x'}")
    print("=" * 50)
    
    # Lista para almacenar resultados
    resultados = []
    
    # Solicitar 4 cadenas al usuario
    for i in range(1, 5):
        cadena = input(f"Ingrese la cadena {i}: ")
        resultado = pertenece_a_lenguaje_l(cadena)
        resultados.append((cadena, resultado))
        print()
        mostrar_analisis(cadena, resultado)
        print("-" * 40)
    
    # Resumen de resultados
    print("\n=== RESUMEN DE RESULTADOS ===")
    print(f"{'No.':<3} {'Cadena':<15} {'Primer':<8} {'Último':<8} {'Pertenece a L':<15}")
    print("-" * 55)
    
    for i, (cadena, resultado) in enumerate(resultados, 1):
        if len(cadena) == 0:
            primer = "N/A"
            ultimo = "N/A"
        else:
            primer = f"'{cadena[0]}'"
            ultimo = f"'{cadena[-1]}'"
        
        pertenece = "SÍ" if resultado else "NO"
        print(f"{i:<3} {cadena:<15} {primer:<8} {ultimo:<8} {pertenece:<15}")

# Ejecutar el programa
if __name__ == "__main__":
    main()