
####################### NumPy #######################
########## Import ########
import numpy as np

########## 1 Dimensional Array ########
dimensionalList1 = ["Bashaar", "Ammar", "Ali", 10, 15, 20]
dimensionalArray1 = np.array(dimensionalList1)
print(dimensionalArray1)

### Checking the type of the array
print(type(dimensionalArray1))

### Assigning a type to the array
dimensionalArray1 = np.array(dimensionalList1, dtype=str)



########## 2 Dimensional Array ########
dimensionalList2 = [["Bashaar", "Ammar", "Ali"], [10, 15, 20]]
dimensionalArray2 = np.array(dimensionalList2)
print(dimensionalArray2)

### Aranging the array
dimensionalArray2 = np.arange(0, 12) # It will create an array with values from 0 to 11
print(dimensionalArray2)
# It will create an array with values from 0 to 10 and will skip every second value
dimensionalArray2 = np.arange(0, 12, 2)
print(dimensionalArray2)

dimensionalArray2 = np.arange(0, 12).reshape(3, 4)  # Reshaping the array to 3 rows and 4 columns
print(dimensionalArray2)

dimensionalArray2 = np.ones((3, 4))  # Creating an array of ones with shape 3x4
print(dimensionalArray2)

### Finding the shape of the array
print(dimensionalArray2.shape)  # Output: (3, 4)

### Finding the size of the array
print(dimensionalArray2.size)  # Output: 12 (3 rows * 4 columns)

## Finding the Dimension of the array
print(dimensionalArray2.ndim)  # Output: 2 (2-dimensional array)

### Finding the data type of the array
print(dimensionalArray2.dtype)  # Output: float64 (default data type for ones

### Finding the minimum value in the array
print(dimensionalArray2.min())  # Output: 1.0 (minimum value in the array)

### Finding the maximum value in the array
print(dimensionalArray2.max())  # Output: 1.0 (maximum value in the array)

### Finding the sum of all elements in the array
print(dimensionalArray2.sum())  # Output: 12.0 (sum of all elements in the array)

### Finding the mean of all elements in the array
print(dimensionalArray2.mean())  # Output: 1.0 (mean of all elements in the array)

### Finding the item size of the array
print(dimensionalArray2.itemsize)  # Output: 8 (size of each element in bytes)


### Indexing and Slicing the array
print(dimensionalArray2[0, 0])  # Output: 1.0
print(dimensionalArray2[1: ,0])  # It will print the first column of the array
print(dimensionalArray2[:, 1:3])  # It will print the second and third columns of the array
print(dimensionalArray2[1, 1:3])  # It will print the second and third elements of the second row