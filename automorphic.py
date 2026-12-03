# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
if n<=1 or n>9:
    print("Invalid Input")
else:
    sq=n*n
    if sq%10==n:
        print(f"The Number {n:.1f} is Automorphic Number")
    else:
        print(f"The Number {n:.1f} is Not Automorphic Number")
