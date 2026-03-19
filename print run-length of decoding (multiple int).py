s='3a12b2c3d'
res=''
digits=''
for ch in s:
    if '0'<=ch<='9':
        digits+=ch
    else:
        res=res+int(digits)*ch
        digits=''
print(res)
