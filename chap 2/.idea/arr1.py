import numpy as np

arr = np.array([1, 2, 3, 4])

print(arr[0])





import numpy as np

arr = np.array([1, 2, 3, 4])

print(arr[1])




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

print('2nd element on 1st dim: ', arr[1, 3])




#Access the 5th element on 2nd dim:
import numpy as np

arr = np.array([[1,2,3,4,5], [6,7,8,9,10]])

print('5th element on 2nd dim: ', arr[0, 2])






#Negative Indexing
#Use negative indexing to access an array from the end.
import numpy as np

arr = np.array([[1,2,3,4,5], [6,7,8,9,10],[1,2,3,4,5]])
print(arr)
print('Last element from 2nd dim: ', arr[1, -3])