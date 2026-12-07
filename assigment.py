#Topic :List


#Create a list of 5 random numbers and print the list.
Numbers=[5,2,4,6,9]
print(Numbers)

#Insert 3 new values to the list and print the updated list.
Numbers.extend([1,3,7])
print(Numbers)

#Try to use a for loop to print each element in the list.
for i in Numbers:
   print(i)

#Topic: Dictionary


#Create a dictionary with keys 'name', 'age', and 'address' and values 'John', 25, and
#'New York' respectively.
Details={'name':'John','age':25,'address':'New York'}
print(Details)

#Add a new key-value pair to the dictionary created in Question 1 with key 'phone' and
#value '1234567890'.
Details['phone']='1234567890'
print(Details)

#Topic: Set


#Create a set with values 1, 2, 3, 4, and 5.
Set={1,2,3,4,5}
print(Set)

#Add the value 6 to the set created
Set.add(6)
print(Set)

#Remove the value 3 from the set created
Set.remove(3)
print(Set)

#Topic:Tuple


#Create a tuple with values 1, 2, 3, and 4
t=(1,2,3,4,5)
print(t)

#Print the length of the tuple created
print(len(t))
