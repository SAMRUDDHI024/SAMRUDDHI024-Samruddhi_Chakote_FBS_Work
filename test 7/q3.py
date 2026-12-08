# 3. Write a Python program that generates a list of odd numbers from 1
# to 50 using list comprehension and filters out the even numbers.



l = [i for i in range(1, 51)]
newlist = [var for var in l if var % 2 != 0]

print(newlist)