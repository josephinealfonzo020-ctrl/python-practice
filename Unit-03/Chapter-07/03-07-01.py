M = input()
K = int(input())

encrypted = ""

for char in M:
    if char == " ":
        encrypted += " "
    else:
        shifted_pos = (ord(char) - ord("A") + K) % 26
        encrypted += chr(shifted_pos + ord("A"))
print(encrypted)