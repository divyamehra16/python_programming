n=int(input("enter number of products: "))
d={}
for i in range(n):
    l1=input("enter product name & price(space separated): ").split()
    d[l1[0]]=float(l1[1])

cart=dict(sorted(d.items()))
print("Your Cart:",cart)

total=0
for i in cart:
    total+=cart[i]
print("Total Bill:",total)

key_l=[i for i in cart if cart[i]==max(d.values())]
print(f"Most expensive Product is '{key_l[0]} : {cart[key_l[0]]}'")
