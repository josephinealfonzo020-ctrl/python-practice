list = []

for i in range(5):
    list_num = input()
    list.append(list_num)

index_start = int(input())
index_end = int(input())

print(list)
print(list[index_start:index_end])
