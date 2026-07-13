#1. Actualizar valores en diccionarios y listas
matriz = [[10, 15, 20], [3, 7, 14]]

cantantes = [
    {"nombre": "Ricky Martin", "pais": "Puerto Rico"},
    {"nombre": "Chayanne", "pais": "Puerto Rico"}
]

ciudades = {
    "México": ["Ciudad de México", "Guadalajara", "Cancún"],
    "Chile": ["Santiago", "Concepción", "Viña del Mar"]
}

coordenadas = [
    {"latitud": 8.2588997, "longitud": -84.9399704}
]

#Cambia el valor de 3 en matriz por 6. Una vez realizado el cambio tu matriz debería ser: [[10, 15, 20], [6, 7, 14]]
print(matriz)
matriz[1][0] = 6
print(matriz)

#Cambie el nombre del primer cantante de "Ricky Martin" a "Enrique Martin Morales"
print(cantantes)
cantantes[0]["nombre"] = "Enrique Martin Morales"
print(cantantes)

#En ciudades, cambia "Cancún" por "Monterrey"
print(ciudades)
ciudades["México"][2] = "Monterrey"
print(ciudades)

#En las coordenadas, cambia el valor de "latitud" por 9.9355431
print(coordenadas)
coordenadas[0]["latitud"] = 9.9355431
print(coordenadas)

#2. Iterar a través de una lista de diccionarios
#Imprime "nombre": "Ricky Martin", "pais": "Puerto Rico" (está bien si lo imprime en líneas separadas)
#BONUS: Que aparezcan en este formato:
cantantes = [
    {"nombre": "Ricky Martin", "pais": "Puerto Rico"},
    {"nombre": "Chayanne", "pais": "Puerto Rico"},
    {"nombre": "José José", "pais": "México"},
    {"nombre": "Juan Luis Guerra", "pais": "República Dominicana"}
]

def iterarDiccionario(cantantes):
    for cantante in cantantes:
        print(f"nombre - {cantante["nombre"]}, pais - {cantante["pais"]}")

iterarDiccionario(cantantes)

#.3 Obtener valores de una lista de diccionarios
#Crea la función iterarDiccionario2(llave, lista) que reciba una cadena con el nombre de una llave y una lista de diccionarios. La función debe imprimir el valor almacenado para esa clave de cada diccionario que se encuentra en la lista.
mugiwaras = [
    {"nombre": "Monkey D. Luffy", "cargo": "Capitán"},
    {"nombre": "Vinsmoke Sanji", "cargo": "Cocinero"},
    {"nombre": "Roronoa Zoro", "cargo": "Espadachin"},
    {"nombre": "Nami", "cargo": "Navegante"}
]


def iterarDiccionario2(nombre, mugiwaras):
    for mugiwara in mugiwaras:
        print(mugiwara[nombre])
    pass

iterarDiccionario2("nombre", mugiwaras)
iterarDiccionario2("cargo", mugiwaras)

#4. Iterar a través de un diccionario con valores de lista
#Crea una función imprimirInformacion(diccionario) que reciba un diccionario en donde los valores son listas. La función debe imprimir el nombre de cada clave junto con el tamaño de su lista y seguido de esto los valores de la lista para esa clave.
costa_rica = {
    "ciudades": ["San José", "Limón", "Cartago", "Puntarenas"],
    "comidas": ["gallo pinto", "casado", "tamales", "chifrijo", "olla de carne"]
}


def imprimirInformacion(diccionario):
    for i in diccionario:
        lista = diccionario[i]
        print(str(len(diccionario[i])) + " " +  i.upper())
        for j in lista:
            print(j)
    pass

imprimirInformacion(costa_rica)