#write a programme to reverse a string. positive index.(using while loop)
s='hello'
res=' '
indx=len(s)-1
while indx>-1:
    res+=s[indx]
    indx-=1
print(res)
