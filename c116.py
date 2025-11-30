lis = [1,2,3,4,5]
lis.append(6)
print(lis)
lis.pop(2)
print(lis)
lis.remove(4)
print(lis)
lis.insert(1,30)
print(lis)
lis=lis[::-1]
print(lis)
print(lis[2:4])



l=[1,23,4,5,90,3,8,2,6]
count=0
for i in l:
    count+=i
avg=count/len(l)
print("average is",avg,"sum is",count)

l.sort()

print("smallest element", l[0])
print('largest element: ',l[-1])
