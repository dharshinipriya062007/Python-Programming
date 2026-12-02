n=int(input())
if n<1 or n>100:
    print("Invalid Input")
elif n%2==0:
    print(f"The Given Number {n:03d} is Even.")
else:
    print(f"The Given Number {n:03d} is Odd.")
