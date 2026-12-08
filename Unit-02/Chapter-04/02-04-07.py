L = int(input())
if L % 4 == 0 and L % 400 == 0:
        print('leap year')
elif L % 400 == 0 and L % 100 == 0:
    print('leap year')
elif L % 100 != 0:
    print('not a leap year')