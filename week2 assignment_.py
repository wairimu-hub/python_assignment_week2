#create empty list
my_list  = []
#add elements to my_list
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)
#insert value 15 at second position
my_list.insert(1,15)
#extend list with  more elemments
my_list.extend([50,60,70])
#Remove lst element
my_list.pop()
#sorting list in ascending order
my_list.sort()
#finding the index of the value 30 in my_list
index_of_30 = my_list.index(30)
print("The index of 30 is:", index_of_30)

