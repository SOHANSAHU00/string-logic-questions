s='3a2b4c2d'
res=''
for ind in range(0,len(s)-1,2):
    res=res+int(s[ind])*s[ind+1]
print(res)
