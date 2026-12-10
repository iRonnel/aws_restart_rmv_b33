#Exercise 1: Creating a mixed-type list
myMixedTypeList = [69, 19990807, 6.69, False, True, "Marcos at Duterte Magnanakaw!", "45"]
for item in myMixedTypeList:
    print("{} is of the data type {}".format(item,type(item)))