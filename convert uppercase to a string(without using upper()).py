#write a programme to convert uppercase to a string.(without using upper())
s='sohan@123saHu'
res=''
for ch in s:
    if 'a'<=ch<='z':
        res+=chr(ord(ch)-32)
    else:
        res+=ch
print(res)
