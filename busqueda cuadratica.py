import time
import matplotlib.pyplot as plt
import random

# Función de búsqueda lineal (verificar si hay un par duplicado en la lista)
def busqueda_lineal(amigos):
    for i in range(len(amigos)):
        for j in range(i + 1, len(amigos)):
            if amigos[i] == amigos[j]:
                return True
    return False

# Función de búsqueda cuadrática (comparación de todos los pares posibles)
def busqueda_cuadratica(amigos):
    for i in range(len(amigos)):
        for j in range(len(amigos)):
            if i != j and amigos[i] == amigos[j]:
                return True
    return False

# Configuración de la gráfica en tiempo real
plt.ion()  
fig, ax = plt.subplots()
ax.set_title("Comparación de Búsqueda Lineal vs Cuadrática")
ax.set_xlabel("Cantidad de Amigos")
ax.set_ylabel("Tiempo de Ejecución (segundos)")

x_vals = []
lineal_vals = []
cuadratica_vals = []

lineal_plot, = ax.plot([], [], label="Búsqueda Lineal (O(n²))", marker="o")
cuadratica_plot, = ax.plot([], [], label="Búsqueda Cuadrática (O(n² redundante))", marker="s")

ax.legend()

# Simulación para distintos tamaños de listas de amigos
for n in range(100, 1001, 100):  
    amigos = [random.randint(1, 10000) for _ in range(n)]

    # Tiempo búsqueda lineal
    inicio = time.time()
    busqueda_lineal(amigos)
    fin = time.time()
    tiempo_lineal = fin - inicio

    # Tiempo búsqueda cuadrática
    inicio = time.time()
    busqueda_cuadratica(amigos)
    fin = time.time()
    tiempo_cuadratica = fin - inicio

    # Guardar valores
    x_vals.append(n)
    lineal_vals.append(tiempo_lineal)
    cuadratica_vals.append(tiempo_cuadratica)

    # Actualizar gráfica
    lineal_plot.set_xdata(x_vals)
    lineal_plot.set_ydata(lineal_vals)

    cuadratica_plot.set_xdata(x_vals)
    cuadratica_plot.set_ydata(cuadratica_vals)

    ax.relim()
    ax.autoscale_view()

    plt.draw()
    plt.pause(0.5)

plt.ioff()
plt.show()