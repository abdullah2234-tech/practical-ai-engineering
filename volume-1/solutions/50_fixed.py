s = "aaaa"
print(sum(s[i:i+2]=="aa" for i in range(len(s)-1)))
