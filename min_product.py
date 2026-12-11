# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
arr1=list(map(int,input().split()))
arr2=list(map(int,input().split()))
arr1=sorted(arr1)
sum1=0
arr2=sorted(arr2,reverse=True)
for i in range(0,len(arr1)):
    sum1+=arr1[i]*arr2[i]
print(sum1)
