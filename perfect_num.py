# Enter your code here. Read input from STDIN. Print output to 
n=int(input())
per=0
if n<0:
    
    print("Invalid Input")
else:
    for i in range(1,n):
        if n%i==0:
            per+=i
            
    if per==n:
        print(f"The Number {n:.1f} is a Perfect Number.")
    else:
        print(f"The Number {n:.1f} is a Not Perfect Number.")
