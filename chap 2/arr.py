#NumPy Array Indexing
#Access Array Elements
#Array indexing is the same as accessing an array element.
#You can access an array element by referring to its index number.
#The indexes in NumPy arrays start with 0, meaning that the first element
#has index 0,

#and the second has index 1 etc.

#Get the first element from the following array:
'''
import numpy as np
arr = np.array([1, 2, 3, 4])

print(arr)


#Get the second element from the following array.

import numpy as np

arr = np.array([1, 2, 3, 4])

print(arr[2])

#Get third and fourth elements from the following array and add them.

import numpy as np

arr = np.array([1, 2, 3, 4])

print(arr[2] +  arr[3])

#Access 2-D Arrays
#To access elements from 2-D arrays we can use comma separated integers representing
#the dimension and the index of the element.
#Access the 2nd element on 1st dim:



import numpy as np

arr = np.array([[1,2,3,4,5], [6,7,8,9,10]])
print(arr)
print('2nd element on 1st dim: ', arr[1,4])

#Access the 5th element on 2nd dim:
import numpy as np

arr = np.array([[1,2,3,4,5], [6,7,8,9,10],[6,7,7,87,10]])

print('3th element on 0nd dim: ', arr[2, 3])
'''
#Negative Indexing
#Use negative indexing to access an array from the end.

import numpy as np

arr = np.array([[1,2,3,4,5], [6,7,8,9,10],[1,2,3,4,5]])
print(arr)
print('Last element from 1nd dim: ', arr[1, -2])

