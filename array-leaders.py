# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
res=[]
count=0
arr=list(map(int,input().split()))
for i in range(0,len(arr)):
    count=0
    for j in range(i+1,len(arr)):
        if arr[i]>arr[j]:
            count+=1
            if count==len(arr)-i-1:
                res.append(arr[i])
res.append(arr[-1])
res.reverse()

print("The Best Leaders are",*res)
