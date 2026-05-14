# given a list of mark , use list comprehension to create a new list that contains only the marks that are above 75
l = [12,3,22,78,76,98,34,56,67]

newlist = [i for i in l if i > 75]
print(newlist)