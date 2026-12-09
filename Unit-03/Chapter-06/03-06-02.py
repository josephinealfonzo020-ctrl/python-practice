J = int(input())

for i in range(1, J + 1):
  row = []
  for j in range(1, J + 1):
    row.append(str(i * j))
  print(" ".join(row))