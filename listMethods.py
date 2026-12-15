# fruits = ["Apple","Apple","Pomogranite","Guava","Banana","Pomogranite","Guava"]

# print(fruits)
# print(fruits[2])

# fruits.append("Grapes")           # To add one element at the end of the list
# fruits.append("Orange")
# print(fruits)

# print(len(fruits))          # It shows how many elements in a list

# print(fruits.count("Apple"))          # It gives count of a value

# print(fruits.count("Guava"))


# print(fruits)

# print(fruits.pop())    # It removes one element at the end of a list

# print(fruits)

  
# fruits.insert(2,"Watermelon")     # It inserts one element in the middle of a list using index postion


# fruits.remove("Pomogranite")       # It removes the first specified item (or) first selected item


# del fruits[2]           # It removes one element using index postion

# del fruits[3]


# fruits = ["Apple","Apple","Pomogranite","Guava","Banana","Pomogranite","Guava"]



# fruits[1] = "Jack Fruit"  

# fruits[4] = "Muscmelon"            # It can replace the elements using index position


# fruits.reverse()            # To revers the list 



# print(fruits)




# cities = ("Hyd","Vizag","Bng","Chennai")

# print(type(cities))

# print(cities)

# print(cities.append("markapur") )    # We cannot able to modify whenever we use tuple 
                              # It throws  error like NameError


# cities.remove("Chennai")         # We cannot able to modify whenever we use tuple 
                              # It throws  error like NameError


# We cannot able to modify directly into the tuple 


# if we want to add one item into the tuple

# cities = cities + ("Kashmir", )   # By using this we can able to add one item into the tuple
#                                 # whenever we write like this we need to use "," 
#                                 # If we didn't write this "," it throws error and 
#                                 # it will take only tuples not the string


# cities = cities + ("Kerala",) 

# print(cities)


# players = {
#     "Jersy No." : 18,
#     "name" : "Virat Kohli",
#     "age" : 37,
# }

# print(type(players))

# print(players.keys())     # It gives us keys only inside the dictionary
# print(players.values())   # It gives us values only inside the dictionary
# print(players.items())    # It gives us both keys and values inside the dictionary but not in dictionary format



# print(players["name"])     # It is going to print individual values by using keys


# print(players["age"])

# players["city"] = "Delhi"    # It is going to add one new element in the dictionary

# players["game"] = "Cricket"

# players["age"]  = 36      # It is going to replace the values using keys 

# players["name"] = "Venukumar"

# del players["name"]    # It is going to removes the selected item

# del players["age"]

# print(players.pop("age"))   

# print(players.pop("name"))      # It removes the selected item
 
# print(players)




# set  ------> It will gives us unique values 
# It removes duplicate values
# It allows duplicate values but whenever you print this set it will give only unique items

players = {"Virat","Rohith","Rohith","Rahul","Rahul","Hardik","Kishan","Kishan","Shreyas","Kishan"}

# print(type(players))

# players.add("Virat")
# players.add("Siraj")        # It is going to add one element into the set
 
# players.remove("Kishan")       # It is going to remove one element into the set
# players.remove("Shreyas")       # If the value is exist and it is going to remove the element
                                   # If the value is not exist and it will throw an error
# print(players.remove("vk"))

# print(players.discard("vk"))         # It is also going to removes the element into a set but if the values is exist
                              # If the value is exist and it is going to remove and value is not exist it wont throw error

# players.discard("Kishan")

# print(players)









