def alphabeticalSentence(sentence):
    alphabeticalSentence = ''
    #extracting each word from the sentence 
    sentence = sentence.split(' ')
    alphabetical = []
    for word in sentence:
        alphabetical.append(word[0])
    #having the first letter of each word sorted alphabetically 
    alphabetical.sort()
    for letter in alphabetical:
        for word in sentence:
            #creating a new string with the order of words starting with the sorted letters
            if(word[0] == letter):
                alphabeticalSentence = alphabeticalSentence + word + ' '
    return alphabeticalSentence
#test
print(alphabeticalSentence('machine learning is fun'))