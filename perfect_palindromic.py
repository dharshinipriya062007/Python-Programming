import math
n=int(input())

i=math.isqrt(n)
while True:
    per=i*i
    i+=1
    if per>n:
        s=str(per)
        if str(per)==s[::-1]:
            print(per)
            break
