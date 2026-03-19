#write a programme to print occurance of alphbte in a string(using count())
s='engineering'
res=''
for ch in s:
    if ch not in res:
        res+=ch
for ch in res:
    print(f'{ch}-{s.count(ch)}')
    
