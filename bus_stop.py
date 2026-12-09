# Enter your code here. Read input from STDIN. Print output to STDOUT
import math
n=int(input())
m=int(input())
arr=list(map(int,input().split()))
tot_mem=sum(arr)
print(math.ceil(tot_mem/m))
