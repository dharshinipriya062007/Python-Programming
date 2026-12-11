s = input()
n = int(s.split(":")[-1])
if n < 1 or n > 12:
    print("Invalid month")
elif n == 12 or n <= 2:
    print("Season:Winter")
elif 3 <= n <= 5:
    print("Season:Spring")
elif 6 <= n <= 8:
    print("Season:Summer")
else:
    print("Season:Autumn")
