def reverse(string):
    newString = ''
    #adding the letters in an reversed order to a new string
    for letter in reversed(string):
        newString+=letter
    return newString
#test
print(reverse('hello'))
