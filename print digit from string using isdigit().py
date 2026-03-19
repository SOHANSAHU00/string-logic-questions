#write a programme to print the digit from a string.
s='12abc00deF'
res=' '
for ch in s:
    if ch.isdigit() :
        res+=ch
print(res)
        
