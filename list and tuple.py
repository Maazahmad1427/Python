#list
marks=[28,66.8, 66, 99,12]
print(marks)
print(type(marks))
print(marks[1])
marks.append(22)
print(marks)
marks.remove(66)
print(marks)





#tuple
print("fruits:")
fruits = ["apple", "grapes", "banana", "watermelon", "pear"]
print(fruits)
fruits.insert(2, "papaya")
print(fruits)
print(type(fruits))
fruits[4]="carrot"
print(fruits)






#list slicing
marks=[28,66.8, 66, 99,66,78,64,12]
print(marks[0:3])  #here the list is sliced into two
print(marks[4:8])



#list method sorting reverce etc
marks=[28,66.8, 66, 99,66,78,64,12]
marks.sort()
print(marks)
marks.reverse()
print(marks)
marks.append(11)
print(marks)
marks.insert(1,16)
print(marks)
marks.remove(66.8)
print(marks)





#input games and save in list
games = []
game1 = input("Enter first game: ")
game2 = input("Enter second game: ")
game3 = input("Enter third game: ")
games.append(game1)
games.append(game2)
games.append(game3)
print(games)