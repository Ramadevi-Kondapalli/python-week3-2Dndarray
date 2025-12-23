import numpy as np
m=int(input("enter the row size:"))
n=int(input("enter the column size:"))
matrix=np.ndarray(shape=(m,n),dtype=int)
print("size:",matrix.size)
print("dimension:",matrix.ndim)
print("shape:",matrix.shape)
print("data type:",matrix.dtype)
print("enter %d elements:"%(m*n))
for i in range (m):
    for j in range(n):
        matrix[i][j]=input()
print("matrix is:",matrix)



