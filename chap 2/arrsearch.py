'''
Searching
Arrays You
can search a array for a certain value, and return the indexes that get a match.

To search an array, use the where() method.
# Find the indexes where the value is 4:

import numpy as np

arr = np.array([1, 2, 3, 4, 5, 4, 4, 4])


x = np.where(arr == 4)

print(x)

'''
# Find the indexes where the values are even:

import numpy as np

arr = np.array([1, 2, 3, 4, 5, 6, 7, 8, 2, 6, 10])
#print(np.where(arr==1))
x = np.where(arr % 2 ==0)

print(arr[x])
'''
# Find the indexes where the values are odd:

import numpy as np

arr = np.array([1, 2, 3, 4, 5, 6, 7, 8])

x = np.where(arr % 2 == 1)

print(arr[x])

'''