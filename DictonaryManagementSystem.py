# DICTONARY MANAGEMENT SYSTEM
dictonary={}

while True:
    print("\n__________DICTONARY MANAGEMENT SYSTEM___________")
    print("1.add word:")
    print("2.search word:")
    print("3.update word:")
    print("4.delete word:")
    print("5.display all words")
    print("6.exit:")

    choice=int(input("enter your choice:"))

    if choice==1:
        word=input("enter word:").lower()
        meaning=input("enter meaning:")

        dictonary[word]=meaning

        print("word added successfully:")

    elif choice==2:
        word=input("enter word to search:").lower()

        if word in dictonary:
            print("meaning:",dictonary[word])
        else:
            print("word not found:")

    elif choice==3:
        word=input("enter word to update:").lower()
        
        if word in dictonary:
            meaning=input("enter meaning to update:")
            dictonary[word]=meaning
            print("updated successfully:")
        else:
            print("word not found:")

    elif choice==4:
        word=input("enter word to delete:").lower()
                
        if word in dictonary:
            del dictonary[word]
            print("word deleted successfully:")
        else:
            print("word not found:")
    elif choice==5:
        if dictonary:
            for word,meaning in dictonary.items():

                print(word ,":", meaning)
        else:
            print("dictonary is empty:")

    elif choice==6:
        print("dictonary project done !")
        break
    else:
        print("invalid choice:")
