# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
arr=[]
even,odd=0,0
for i in range(n):
    arr.append(int(input()))
    if arr[i]%2==0:
        even+=1
    else:
        odd+=1
print(f"Odd: {odd}")
print(f"Even: {even}")

    
    
