#write a programme to print alphabate from a string using ascii.
s='Absc123d@Hi'
res=' '
for ch in s:
    if 'a'<=ch<='z' or 'A'<=ch<='Z':
        res+=ch
print(res)
