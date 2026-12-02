a=int(input())
two_tho=a//2000
print(f"2000 Notes: {two_tho}")
five_hun=a-(a//2000*2000)
print(f"500 Notes: {five_hun//500}")
two_hun=five_hun-(five_hun//500*500)
print(f"200 Notes: {two_hun//200}")
hun=two_hun-(two_hun//200*200)
print(f"100 Notes: {hun//100}")
fifty=hun-(hun//100*100)
print(f"50 Notes: {fifty//50}")
ten=fifty-(fifty//50*50)
print(f"10 Notes: {ten//10}")

