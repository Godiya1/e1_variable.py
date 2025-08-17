
# 1
list1 = [42, "hello", 3.14, True, None, [1, 2, 3], {"a": 1, "b": 2}]
print(list1[0:3])
print(list1[3:])
print(list1[:5])
print(list1[2:6])
print(list1[-3:])

# 2
list2 = ["apple", 10, False, [4, 5, 6], {"x": "y"}, 7.89, None]
print(list2[1:4])
print(list2[:2])
print(list2[3:])
print(list2[-4:-1])
print(list2[-2:])

# 3
list3 = [100, "banana", {"fruit": "mango"}, [9, 8, 7], True, 5.5, None, "end"]
print(list3[:4])
print(list3[4:])
print(list3[2:6])
print(list3[-5:])
print(list3[-7:-3])

# 4
list4 = [["nested", "list"], 25, None, {"key": "value"}, False, "string", 0.001]
print(list4[1:5])
print(list4[:3])
print(list4[3:])
print(list4[-4:])
print(list4[-6:-2])

# 5
list5 = [True, {"a": [1, 2]}, 50, "middle", 99.99, [10, 20, 30], None, "last"]
print(list5[:5])
print(list5[5:])
print(list5[2:7])
print(list5[-3:])
print(list5[-6:-1])


 # Given this list:
fruits = ["apple", "banana", "mango", "orange"]

#1. Add "grape" to the end of the list.
#2. Insert "cherry" at index 2.
#3. Remove "banana" from the list.
#4. Replace "orange" with "watermelon".
#5. Extend the list with ["pear", "kiwi"].
fruits.append("grape")
fruits.insert(2,"cherry")
fruits.remove("banana")
fruits[-2] = "watermelon"
lis = [["pear", "kiwi"]]
fruits = fruits + lis
print(fruits)

# Given this list:
data = [10, 20, 30, 40, 50]

#1. Append 60 to the list.
#2. Insert 15 at index 1.
#3. Remove the first element from the list.
#4. Change the value at index 3 to 45.
#5. Add [70, 80] as separate elements to the list.
data.append(60)
data.insert(1,15)
data.remove(10)
data[3] = 45
add = [[70,80]]
data = data + add
print(data)

# Given this tuple:
colors = ("red", "blue", "green", "yellow")

#1. Convert the tuple to a list.
#2. Add "purple" to the end.
#3. Replace "blue" with "black".
#4. Convert it back to a tuple. 
colors = list(colors)
colors.append("purple") 
colors[-4] = "black"
colors = tuple(colors)
print(colors)


# Given this tuple:
numbers = (1, 2, 3, 4, 5)

#1. Concatenate it with another tuple (6, 7, 8).
#2. Slice the first four elements from the new tuple.
#3. Convert the tuple to a list and remove the value 3.
#4. Convert it back to a tuple.
number1 = (1,2,3,4,5)
number2 = (6,7,8)
total_numbers = number1 + number2 
total_numbers[0:4]
my_list = list(total_numbers)
my_list.remove(3)
my_tuple = tuple(my_list)
print(my_tuple[0:4])
























