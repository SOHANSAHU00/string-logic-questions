#write a programme to print the digit from a string.(using ascii value)
s='abc12def00'
res=' '
for ch in s:
    if '0'<=ch<='9':
        res+=ch
print(res)
