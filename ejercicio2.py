from collections import deque
from super_heroes_data import superheroes

lista_heroes = [personaje.copy() for personaje in superheroes]

def mostrar_personaje(personaje):
    real = personaje['real_name'] if personaje['real_name'] is not None else "Desconocido"
    tipo = "Villano" if personaje['is_villain'] else "Héroe"
    print(f"Nombre: {personaje['name']:<20} | Alias: {personaje['alias']:<25} | Real: {real:<30} | Año: {personaje['first_appearance']} | Tipo: {tipo}")


def buscar_posicion(lista, nombre):
    for i in range(len(lista)):
        if lista[i]['name'] == nombre:
            return i
    return -1


def modificar_nombre_real(lista, nombre_personaje, nuevo_nombre_real):
    posicion = buscar_posicion(lista, nombre_personaje)
    if posicion != -1:
        lista[posicion]['real_name'] = nuevo_nombre_real
        return True
    return False


def eliminar_personaje(lista, nombre):
    posicion = buscar_posicion(lista, nombre)
    if posicion != -1:
        return lista.pop(posicion)
    return None


def obtener_nombre(personaje):
    return personaje['name']


def obtener_nombre_real(personaje):
    if personaje['real_name'] is None:
        return ""
    return personaje['real_name']


def obtener_anio(personaje):
    return personaje['first_appearance']


print("====================================================")
print("                  EJERCICIO 2")
print("====================================================")

print("\n--- PUNTO 1: Listado ordenado por nombre del personaje (Ascendente) ---")
lista_ordenada_nombre = sorted(lista_heroes, key=obtener_nombre)
for p in lista_ordenada_nombre:
    mostrar_personaje(p)

print("\n--- PUNTO 2: Posición de 'The Thing' y 'Rocket Raccoon' (Búsqueda Secuencial) ---")
pos_thing = buscar_posicion(lista_heroes, "The Thing")
pos_rocket = buscar_posicion(lista_heroes, "Rocket Raccoon")

if pos_thing != -1:
    print(f"The Thing se encuentra en el índice {pos_thing} (posición {pos_thing + 1} de la lista).")
else:
    print("The Thing no se encuentra en la lista.")

if pos_rocket != -1:
    print(f"Rocket Raccoon se encuentra en el índice {pos_rocket} (posición {pos_rocket + 1} de la lista).")
else:
    print("Rocket Raccoon no se encuentra en la lista.")

print("\n--- PUNTO 3: Listado de todos los villanos de la lista ---")
for p in lista_heroes:
    if p['is_villain']:
        mostrar_personaje(p)

print("\n--- PUNTO 4: Villanos que aparecieron antes de 1980 (Usando Cola/Deque) ---")
cola_villanos = deque()
for p in lista_heroes:
    if p['is_villain']:
        cola_villanos.append(p)

print("Villanos desencolados con aparición anterior a 1980:")
while len(cola_villanos) > 0:
    villano = cola_villanos.popleft()
    if villano['first_appearance'] < 1980:
        mostrar_personaje(villano)

print("\n--- PUNTO 5: Superhéroes (no villanos) que comienzan con Bl, G, My o W ---")
prefijos = ("Bl", "G", "My", "W")
for p in lista_heroes:
    if not p['is_villain']:
        nombre = p['name']
        empieza = False
        for pref in prefijos:
            if nombre.startswith(pref):
                empieza = True
                break
        if empieza:
            mostrar_personaje(p)

print("\n--- PUNTO 6: Listado de personajes ordenado por nombre real (Ascendente) ---")
lista_ordenada_real = sorted(lista_heroes, key=obtener_nombre_real)
for p in lista_ordenada_real:
    mostrar_personaje(p)

print("\n--- PUNTO 7: Listado de superhéroes (no villanos) ordenados por fecha de aparición (Ascendente) ---")
heroes_solo = []
for p in lista_heroes:
    if not p['is_villain']:
        heroes_solo.append(p)
heroes_ordenados_aparicion = sorted(heroes_solo, key=obtener_anio)
for p in heroes_ordenados_aparicion:
    mostrar_personaje(p)

print("\n--- PUNTO 8: Modificar nombre real de 'Ant Man' a 'Scott Lang' ---")
nombre_modificar = "Ant Man"
nuevo_real = "Scott Lang"
exito_modificacion = modificar_nombre_real(lista_heroes, nombre_modificar, nuevo_real)

if exito_modificacion:
    print(f"Modificación exitosa. Mostrando personaje modificado:")
    pos_mod = buscar_posicion(lista_heroes, nombre_modificar)
    mostrar_personaje(lista_heroes[pos_mod])
else:
    print(f"No se encontró a '{nombre_modificar}' para modificar.")

print("\n--- PUNTO 9: Personajes con 'time-traveling' o 'suit' en su biografía ---")
for p in lista_heroes:
    bio = p['short_bio'].lower()
    if "time-traveling" in bio or "suit" in bio:
        mostrar_personaje(p)

print("\n--- PUNTO 10: Eliminar a 'Electro' y 'Baron Zemo' de la lista ---")
eliminado_electro = eliminar_personaje(lista_heroes, "Electro")
eliminado_zemo = eliminar_personaje(lista_heroes, "Baron Zemo")

if eliminado_electro is not None:
    print("Se eliminó a Electro de la lista. Sus datos eran:")
    mostrar_personaje(eliminado_electro)
else:
    print("Electro no se encontraba en la lista.")

if eliminado_zemo is not None:
    print("Se eliminó a Baron Zemo de la lista. Sus datos eran:")
    mostrar_personaje(eliminado_zemo)
else:
    print("Baron Zemo no se encontraba en la lista.")

print("\n====================================================\n")
