def diagonalSum(arr):
    sum = 0
    for arr1 in arr:
        for index in range(len(arr1)):
            #finding the center of every array in the 2nd dimension(equivalent to the numbers on the diagonal of the matrix)
            if index == (len(arr1)-1) / 2:
                sum+=arr1[index]
    return sum
#test 
print(diagonalSum([[1,2,3],[4,5,6],[7,8,9]]))