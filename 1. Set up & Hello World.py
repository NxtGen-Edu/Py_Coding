# 1. Create a list
fruits = ["apple", "banana", "cherry"]

# 2. Modify an item (Lists are mutable)
fruits[1] = "blueberry" 

# 3. Add a new item to the end
fruits.append("orange")

# 4. Remove a specific item
fruits.remove("apple")
fruits.insert(5, "grape")  # Insert 'grape' at index 5


print("Final List:", fruits)
# Output: Final List: ['blueberry', 'cherry', 'orange']
print("Length of the list:", len(fruits))
print("Final list of items:", ", ".join(fruits))


######## 1. Print hello worldd"########
msg="Hello, World!"
print(msg)

########## Variables ##########
name = "Alice"   # String variable
age = 30         #interger variable
sme=["data","analytics","machine learning"] #list variable
print("my name is",name,"and i am",age,"years old", 
      "I have experience in", ", ".join(sme))

#tuples
coordinates = ("Selva", "Ram")  # Tuple variable
print("Coordinates:", coordinates)
print("coordinates are" ," - " .join(coordinates))