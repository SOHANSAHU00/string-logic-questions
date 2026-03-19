#write a programme to convert lowercase to a string.(without using lower())
s='SOHAN@123saHu'
res=''
for ch in s:
    if 'A'<=ch<='Z':
        res+=chr(ord(ch)+32)
    else:
        res+=ch
print(res)
