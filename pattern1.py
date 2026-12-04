n=int(input())
s=""
print(" "*(n-1)+"1")
for i in range(2,n+1):
    k=65
    s=""
    for j in range(2*i-3):
        s+=chr(k)
        k+=1

    print(" "*(n-i)+"1"+s+"1")
        
