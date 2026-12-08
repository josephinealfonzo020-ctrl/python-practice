m = int(input())

for i in range(m):
    spaces = " " * i
    ones_and_zeros = "10" * (m - i - 1) + "1"
    print(spaces + ones_and_zeros)