# Enter your code here. Read input from STDIN. Print output to 
from math import isqrt
n=int(input())

s=[]
arr=list(map(int,input().split()))
for i in range(n):
    if isqrt(arr[i])**2==arr[i]:
        s.append(arr[i])
sum_sq=sum(int(a) for a in s)

print("The Perfect Square Values are",*s)
print(f"The Number of Perfect Squares are {len(s)}")
print(f"The Sum of Perfect Square is {sum_sq}")
