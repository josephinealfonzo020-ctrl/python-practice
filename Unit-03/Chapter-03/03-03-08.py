m = int(input())

for i in range(1, m + 1):
    spaces = " " * (m - i)
    ones_and_zeros = "10" * (i - 1) + "1"
    print(spaces + ones_and_zeros)