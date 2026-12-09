
n=int(input())
arr=[]
for i in range(n):
    arr.append(int(input()))
first=float('-INF')
second=float('-INF')

for i in range(n):
    if first<arr[i] :
        second=first
        first=arr[i]
    elif second<arr[i] and first!=arr[i]:
        second=arr[i]
        
print(f"The Second Largest Number is {second}")
        
