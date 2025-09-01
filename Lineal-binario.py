def busqueda_lineal(lista,objetivo):
    for i, elem in enumerate(lista):
        if elem == objetivo:
            return i
    
    return -1 #retornaria -1 dado el caso si el elemento que se pretente buscar no se encuentra en la lista

ls = [5,4,4,3,4,1,2,1]
print(busqueda_lineal(ls,objetivo=1))