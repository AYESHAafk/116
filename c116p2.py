def match(words):
    c=0
    lst=[]
    for word in words:
        if len(word)>1 and word[0]==word[-1]:
            c+=1
            lst.append(word)
    print("list of words with first and last character same", lst)
    return c
count=match(['abc','cfc','xyx','aba','121'])
print(count)


