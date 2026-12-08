B = int(input())
if B <= 10:
    print("critical")
elif 10 < B < 30:
    print("low")
elif B >= 30:
    print("good")