
c_e,c_o=0,0
n=int(input())
for i in range(0,n):
    ans=int(input())
    if ans%2==0:
        c_e+=1
    else:
        c_o+=1
if c_e==n:
    print("Even")
elif c_o==n:
    print("Odd")
else:
    print("Mixed")
