# Enter your code here. Read input from STDIN. Print output to 
n=int(input())
fact=1
if n<0:
    print("Invalid Input")
else:
    

    for i in range(n,1,-1):
        fact*=i
    print(f"The Factorial of {n} is {fact}")
