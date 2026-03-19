s='a quick brown fox jumps over the lazy dog'
val=ord('a')
while val<=ord('z'):
    if chr(val) not in s:
        print('not panagram')
        break
    val+=1
else:
    print('panagram')
    
