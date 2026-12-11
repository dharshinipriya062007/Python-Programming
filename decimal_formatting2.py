from decimal import Decimal,ROUND_DOWN,ROUND_HALF_UP
d=Decimal(input().strip())
print(d.quantize(Decimal("0.01"),rounding=ROUND_DOWN))
print(d.quantize(Decimal("0.01"),rounding=ROUND_HALF_UP))
