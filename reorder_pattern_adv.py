# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
arr=list(map(int,input().split()))
res=[]
for i in range(0,len(arr)//2):
    res.append(arr[i])
    res.append(arr[n-i-1])
if n%2==1:
    res.append(arr[n//2])
print("Reorder List is:")
print(res)
