from collections import deque

from list import List
from super_heroes_data import superheroes


class Personaje:
    def __init__(self, name, alias, real_name, bio, first_appearance, is_villain):
        self.name = name
        self.alias = alias
        self.real_name = real_name
        self.bio = bio
        self.first_appearance = first_appearance
        self.is_villain = is_villain

    def __str__(self):
        tipo = "Villano" if self.is_villain else "Heroe"
        return f"{self.name} | Alias: {self.alias} | Real: {self.real_name} | Año: {self.first_appearance} | Tipo: {tipo}"


def by_name(personaje):
    return personaje.name


def by_real_name(personaje):
    return personaje.real_name or ""


def by_first_appearance(personaje):
    return personaje.first_appearance


def separador(titulo):
    print()
    print("=" * 70)
    print(titulo)
    print("=" * 70)


lista = List()

lista.add_criterion("name", by_name)
lista.add_criterion("real_name", by_real_name)
lista.add_criterion("first_appearance", by_first_appearance)

for hero in superheroes:
    personaje = Personaje(
        hero["name"],
        hero["alias"],
        hero["real_name"],
        hero["short_bio"],
        hero["first_appearance"],
        hero["is_villain"]
    )
    lista.append(personaje)


separador("Cantidad total de personajes")
print(lista.size())


separador("1) Listado ordenado ascendente por nombre")
lista.sort_by_criterion("name")
lista.show()


separador("2) Posicion de The Thing y Rocket Raccoon")
pos_thing = lista.search("The Thing", "name")
pos_rocket = lista.search("Rocket Raccoon", "name")

print("The Thing esta en la posicion:", pos_thing)
print("Rocket Raccoon esta en la posicion:", pos_rocket)


separador("3) Listado de villanos")
villanos = List()

for personaje in lista:
    if personaje.is_villain:
        villanos.append(personaje)

villanos.show()
print("Total de villanos:", villanos.size())


separador("4) Villanos en cola que aparecieron antes de 1980")
cola_villanos = deque()

for villano in villanos:
    cola_villanos.append(villano)

while len(cola_villanos) > 0:
    villano = cola_villanos.popleft()

    if villano.first_appearance < 1980:
        print(villano)


separador("5) Superheroes que comienzan con Bl, G, My y W")

for personaje in lista:
    if not personaje.is_villain and personaje.name.startswith(("Bl", "G", "My", "W")):
        print(personaje)


separador("6) Listado ordenado por nombre real")
lista.sort_by_criterion("real_name")
lista.show()


separador("7) Superheroes ordenados por fecha de aparicion")
heroes = List()
heroes.add_criterion("first_appearance", by_first_appearance)

for personaje in lista:
    if not personaje.is_villain:
        heroes.append(personaje)

heroes.sort_by_criterion("first_appearance")
heroes.show()


separador("8) Modificar nombre real de Ant Man a Scott Lang")
pos_ant_man = lista.search("Ant Man", "name")

if pos_ant_man is not None:
    print("Antes:", lista[pos_ant_man])
    lista[pos_ant_man].real_name = "Scott Lang"
    print("Despues:", lista[pos_ant_man])
else:
    print("No se encontro Ant Man")


separador("9) Personajes con time-traveling o suit en la biografia")
lista.filter_contain_on_bio(["time-traveling", "suit"])


separador("10) Eliminar a Electro y Baron Zemo")
for nombre in ["Electro", "Baron Zemo"]:
    eliminado = lista.delete_value(nombre, "name")

    if eliminado is not None:
        print("Se elimino:")
        print(eliminado)
    else:
        print(nombre, "no estaba en la lista")

print()
print("Cantidad final de personajes:", lista.size())