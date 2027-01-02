blocks = int(input("Ingresa el número de bloques: "))

height = 0
layer = 1

while blocks >= layer:
    blocks = blocks - layer
    height = height + 1
    layer = layer + 1

print("La altura de la pirámide:", height)