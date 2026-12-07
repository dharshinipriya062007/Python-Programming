s=input()
c_hash=0
c_star=0
for i in range(0,len(s)):
    if s[i]=="#":
        c_hash+=1
    else:
        c_star+=1
if c_hash==c_star:
    print("0")
elif c_star>c_hash:
    if (c_star-c_hash)%2==0:
        print(f"The Difference of the character in the given string: {c_star-c_hash:02d}")
    else:
        print(f"The Difference of the character in the given string: {c_star-c_hash:03d}")
else:
    if abs(c_star-c_hash)%2==0:
        print(f"The Difference of the character in the given string: {abs(c_star-c_hash):02d}")
    else:
        print(f"The Difference of the character in the given string: {abs(c_star-c_hash):03d}")

        
