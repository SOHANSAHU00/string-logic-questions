#write a programme to reverse a string.(using while loop)
s='hello'
res=' '
indx=-1
while indx>=(-len(s)):
    res+=s[indx]
    indx-=1
print(res)
