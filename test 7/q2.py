# 2. Write a Python program that takes a list of strings as input
# and returns a new list containing the uppercase versions of the strings
# using list comprehension.

l = []
n = int(input('enter the no of elements you want in the string : '))

for i in range(n):
    a = input('enter the string : ')
    l.append(a)

new =[]
for i in range(n):
    new.append(l[i].upper())

print(f'original list is {l}')
print(f'uppercase list is {new}')