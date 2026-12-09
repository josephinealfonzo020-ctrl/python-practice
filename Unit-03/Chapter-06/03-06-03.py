P = int(input())

for start in range(P, 0, -1):
  row = []
  for num in range(start, 0, -1):
    row.append(str(num))
  print(" ".join(row))