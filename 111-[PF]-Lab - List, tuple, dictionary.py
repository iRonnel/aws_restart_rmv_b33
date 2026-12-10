#Exercise 1: Introducing the list data type

#Defining a list
myFruitList = ["apple", "banana", "cherry"]
print(myFruitList)
print(type(myFruitList))

#Accessing a list by position
print(myFruitList[0])
print(myFruitList[1])
print(myFruitList[2])

#Changing the values in a list
myFruitList[2] = "mango"
print(myFruitList)

#Exercise 2: Introducing the tuple data type

#Defining a tuple
myFinalAnswerTuple = ("apple", "banana", "pineapple")
print(myFinalAnswerTuple)
print(type(myFinalAnswerTuple))

#Accessing a tuple by position
print(myFinalAnswerTuple[0])
print(myFinalAnswerTuple[1])
print(myFinalAnswerTuple[2])

#Exercise 3: Introducing the dictionary data type
myFavoriteFruitDictionary = {
    "Hershey" : "banana",
    "Uno" : "apple",
    "Dos" : "pineapple"
}
print(myFavoriteFruitDictionary)
print(type(myFavoriteFruitDictionary))

#Accessing a dictionary by name
print(myFavoriteFruitDictionary["Hershey"])
print(myFavoriteFruitDictionary["Uno"])
print(myFavoriteFruitDictionary["Dos"])