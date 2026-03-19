#write a programme to print if the character is repeating more the one.
s='engineering'
res=''
for ch in s:
    if ch not in res:
        if s.count(ch)>1:
            print(ch)
        res+=ch
