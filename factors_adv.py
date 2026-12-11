n=int(input())
if n==0:
    print("No Factors")
else:
    
    for i in range(1,abs(n)+1):
        if n%i==0:
            print(i,end=" ")
