# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
valid=False
arr=list(map(int,input().split()))
max_val=float('-INF')
for i in range(0,len(arr)):
    if len(str(arr[i]))==2 :
        valid=True
        max_val=max(arr[i],max_val)
if not valid:
    print("Roses are not Found")
else:
    
    print(f"The rose he chose from the box is {max_val}")
