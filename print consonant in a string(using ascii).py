#write a programme to print ascii value from a string.(using ascii value)
s='engineEring'
vow='aeiouAEIOU'
res=' '
for ch in s:
    if 'a'<=ch<='z'or 'A'<=ch<='Z':
        if ch not in vow:
            res+=ch
print(res)

#or we can write in one if also
# if ('a'<=ch<='z'or 'A'<=ch<='Z') and ch not in 'aeiouAEIOU'
