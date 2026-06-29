superheroes = [
    "Iron Man",
    "Hulk",
    "Thor",
    "Capitan America",
    "Black Widow",
    "Spiderman",
    "Wolverine",
    "Storm",
    "Beast",
    "Cyclops",
    "Ant Man",
    "Wasp",
    "Hawkeye",
    "Falcon",
    "Scarlet Witch"
]

def buscar_personaje_recursivo(lista, nombre):
    if len(lista) == 0:
        return False
    if lista[0] == nombre:
        return True
    return buscar_personaje_recursivo(lista[1:], nombre)

def mostrar_lista_recursiva(lista):
    if len(lista) == 0:
        return
    print("- " + lista[0])
    mostrar_lista_recursiva(lista[1:])

print("====================================================")
print("                  EJERCICIO 1")
print("====================================================")

print("\n--- Listado de superhéroes (Mostrado de forma recursiva) ---")
mostrar_lista_recursiva(superheroes)

print("\n--- Búsqueda recursiva de 'Capitan America' ---")
buscado = "Capitan America"
encontrado = buscar_personaje_recursivo(superheroes, buscado)

if encontrado:
    print(f"Resultado: El personaje '{buscado}' SI está en la lista.")
else:
    print(f"Resultado: El personaje '{buscado}' NO está en la lista.")

print("\n====================================================\n")
