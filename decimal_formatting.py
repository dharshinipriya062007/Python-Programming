from decimal import Decimal,ROUND_HALF_UP
s=input().strip()
d=Decimal(s)
for p in range(5,0,-1):
    print(d.quantize(Decimal(10)**-p,rounding=ROUND_HALF_UP))
print(int(d))
 
