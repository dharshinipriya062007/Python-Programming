# Enter your code here. Read input from STDIN. Print output to STDOUT
import math
n=int(input())
arr=list(map(int,input().split()))
sum_v=sum(a for a in arr)
print(f"Mean:{(sum_v/n):.2f}")
