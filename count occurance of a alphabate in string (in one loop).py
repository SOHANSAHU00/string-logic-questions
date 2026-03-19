#write a programme to print occurance of alphbte in a string(using count())-in one loop
s='engineering'
res=''
for ch in s:
    if ch not in res:
        print(f'{ch}-{s.count(ch)}')
        res+=ch
