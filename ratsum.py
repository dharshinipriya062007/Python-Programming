# Enter your code here. Read input from STDIN. Print output to STDOU
rats=int(input())
unit=int(input())
n=int(input())
arr=list(map(int,input().split()))
ans=rats*unit
sum_val=0
i=0
while i<len(arr) and  sum_val<ans:
    sum_val+=arr[i]
    i+=1
    res=i
if sum_val>=ans:
    
    print(f"Amount of food in 1st {res} houses is sufficient for all the rats")
else:
    print("0")
