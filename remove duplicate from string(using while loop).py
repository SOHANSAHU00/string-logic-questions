#remove duplicate from a string(using while loop)
s='engineering'
res=' '
indx=0
while indx<len(s):
    if s[indx] not in res:
        res+=s[indx]
    indx+=1
print(res)
