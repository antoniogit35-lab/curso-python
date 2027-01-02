hat_list = [1, 2, 3, 4, 5]

# Paso 1: reemplazar el número central.
hat_list[2] = int(input("Introduce un número entero: "))

# Paso 2: eliminar el último elemento.
del hat_list[-1]

# Paso 3: imprimir la longitud de la lista.
print(len(hat_list))

print(hat_list)