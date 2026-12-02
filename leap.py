n=int(input())
s=str(n)
if s[-1]=='0' and s[-2]=='0':
    if n%400==0:
        print(f"The Given Year {n} is a Leap Year.")
    else:
        print(f"The Given Year {n} is Not a Leap Year.")
elif n%4==0:
    print(f"The Given Year {n} is a Leap Year.")
else:
    print(f"The Given Year {n} is Not a Leap Year.")
    
    
