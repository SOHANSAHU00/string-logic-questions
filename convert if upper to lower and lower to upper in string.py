#write a programme to convert lowercase to a string.(without using lower())
s='sOhAN@123saHu'
res=''
for ch in s:
    if 'a'<=ch<='z':
        res+=chr(ord(ch)-32)
    elif 'A'<=ch<='Z':
        res+=chr(ord(ch)+32)
    else:
        res+=ch
print(res)
