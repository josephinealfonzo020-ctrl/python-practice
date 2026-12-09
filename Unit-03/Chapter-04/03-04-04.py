s = input()

space = []

for i in range(len(s)):
    if s[i] == ' ':
        space.append(str(i))
        
if len(space) == 0:
    print("no spaces found")
else:
    print(",".join(space))