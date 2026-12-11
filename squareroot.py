# Enter your code here. Read input from STDIN. Print output to STDOUTn=in
import math
n=list(map(int,input().split()))
for i in n:
    print(f"{math.sqrt(i):.2f}",end=' ')
 
