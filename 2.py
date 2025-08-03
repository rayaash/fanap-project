def mostRepeatedNum(numList):
    numDic = {}
    for num1 in numList:
        #count keeps the number of times a number is repeated in the array
        count = 0
        for num2 in numList:
            if num1 == num2:
                count+=1
        numDic[num1] = count
    #by calling the max function on the dictionary values and matching it with the key, the most repated number is found
    target_num = max(numDic.values())
    for key,value in numDic.items():
        if value == target_num:
            return key
#test
print(mostRepeatedNum([1,2,2,3,3,3,4]))