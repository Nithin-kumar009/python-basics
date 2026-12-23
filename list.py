#create
l1=[]
l2=[10, 20, 30, 40]
eids=[101, 102, 103, 104, 105,"rg",True, None]
enames=['rahul', 'sonia', 'priyanka']
#read list elements using indexing
print(enames[0])
print(enames[1])
print(enames[-3])
#print(enames[8])
#update
enames.append("modi")
print(enames)
#delete
enames.remove("sonia")
print(enames)