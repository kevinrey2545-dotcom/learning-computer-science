Add script to determine if a problem is difficult based on input
n = int(input())
matrix = []
for i in range(n):
  fila = list(map(int, input().split()))
  matrix.append(fila)
number = 0
lose = 0
for i in range(n):
  for j in range(3):
    if matrix[i][j] == 1:
      lose += 1
  if lose >= 2:
    number += 1
    lose = 0
  lose = 0
print(number)
