from functools import reduce
l1=[12,33,54,21,10]
max=reduce(lambda x,y: x if x>y else y, l1)
min=reduce(lambda x,y: x if x<y else y, l1)
print("Minimum:",min)
print("Maximum:",max)

l=["rajeev","raj","suresh","dilip","fazal","divya","naina","mansi"]
l1=[i[2] for i in l if len(i)==5]
print(l1)

l2=list(map( lambda x:x[2],list(filter(lambda x: len(x)==5,l))))
print(l2)


numbers=list(range(10,500))
armstrong=[]