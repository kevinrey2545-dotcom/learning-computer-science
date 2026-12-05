add an x-pattern square matrix generation

n = int(input("n?"))
def matriz_x(n):
  matriz = []
  fila = []
  for i in range(n):
    for j in range(n):
      if i == j or i + j == n - 1:
        fila.append(1)
      else:
        fila.append(0)
    matriz.append(fila)
    fila = []
  return matriz
matrix = matriz_x(n)
for i in range(n):
  print(*matrix[i], sep=" ")
