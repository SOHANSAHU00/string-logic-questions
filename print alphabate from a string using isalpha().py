#write a programme to print alphabate from a string using isalpha().
s='Absc@123hdf'
res=' '
for ch in s:
    if ch.isalpha():
        res+=ch
print(res)
