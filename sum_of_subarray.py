n=int(input())
arr=list(map(int,input().split()))
k=int(input())
count=0
sum1=0
for i in range(0,len(arr)):
    sum1=0
    for j in range(i,len(arr)):
        sum1+=arr[j]
        if sum1==k:
            count+=1
print(f"The count of the subarray whereas equals to the target is : {count}")
