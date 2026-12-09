M = input()
K1 = int(input())
K2 = int(input())
K3 = int(input())

keys = [K1, K2, K3]
key_index = 0
encrypted = ""

for char in M:
  if char.isupper():
    shift = keys[key_index % 3]
    shifted_pos = (ord(char) - ord("A") + shift) % 26
    encrypted += chr(shifted_pos + ord("A"))
    key_index += 1
  elif char.islower():
    shift = keys[key_index % 3]
    shifted_pos = (ord(char) - ord("a") + shift) % 26
    encrypted += chr(shifted_pos + ord("a"))
    key_index += 1
  else:
       encrypted += char

print(encrypted)