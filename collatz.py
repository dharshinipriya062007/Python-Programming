
n=int(input("Enter a number\n"))
print(n)
count=0
res=[]
while n!=1:
    if n%2==0:
        n=n//2
        res.append(n)
        count+=1
    else:
        n=(3*n+1)
        res.append(n)
        count+=1
for i in res:
    print(i)

print(f"count:{count}")
    
