#write a programme to reverse a string.(using loop)
s='hello'
res=' '
for indx in range(-1,-len(s)-1,-1):
    res=res+s[indx]
print(res)
