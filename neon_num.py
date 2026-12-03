n=int(input())
if n>9 or n<1:
    print("Invalid Input")
else:
    s=0
    sq=n*n
    while sq>0:
        digit=sq%10
        sq=sq//10
        s+=digit
    if s==n:
        print(f"{n:03d} is a Neon Number.")
    else:
        print(f"{n:04d} is not a Neon Number.")
    
