#write a programme to print special character in string.(using ascii value)
s='sohanSahu@iuy$#'
res=' '
for ch in s:
    if not  ('a'<=ch<='z' or 'A'<=ch<='Z' or '0'<=ch<='9'):
        res+=ch
print(res)
