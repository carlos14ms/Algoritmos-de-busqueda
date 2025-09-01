def busqueda_binaria(lista,objetivo):
    izquierda = 0
    derecha = len(lista) - 1

    while izquierda <= derecha:
        medio = (izquierda + derecha) // 2
        if lista[medio] == objetivo:
            return medio
        elif lista[medio]<objetivo:
            izquierda =  medio + 1
        else:
            derecha = medio - 1
 
    return print("el elemento que buscas no esta en la lista")
ls = [5,4,4,3,4,1,2,1]
print(busqueda_binaria(ls,objetivo=1))