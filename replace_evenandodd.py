n=int(input())
arr=list(map(int,input().split()))
print("Before Replacement of value 0 and 1:"+" ".join(map(str,arr)))

for i in range(len(arr)):
    if arr[i]%2==0:
        arr[i]=0
    else:
        arr[i]=1
print("After Replacement of value 0 and 1:"+" ".join(map(str,arr)))
        
