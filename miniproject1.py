dictionary = {}

while True:
    print("\n--- DICTIONARY MENU ---")
    print("1. Add a word")
    print("2. Search for meaning")
    print("3. Display all words")
    print("4. Update meaning")
    print("5. Delete word")
    print("6. Exit")

    choice = int(input("Enter choice (1-6): "))

    if choice == 1:
        word = input("Enter word: ").lower()
        meaning = input("Enter meaning: ")
        dictionary[word] = meaning
        print("Word added successfully!")

    elif choice == 2:
        word = input("Enter search word: ").lower()

        if word in dictionary:
            print("Meaning:", dictionary[word])
        else:
            print("Word doesn't exist in dictionary.")

    elif choice == 3:
        if dictionary:
            print("\nDictionary Contents:")
            for word, meaning in dictionary.items():
                print(f"{word} : {meaning}")
        else:
            print("Dictionary is empty.")

    elif choice == 4:
        word = input("Enter word to update: ").lower()

        if word in dictionary:
            meaning = input("Enter new meaning: ")
            dictionary[word] = meaning
            print("Meaning updated successfully!")
        else:
            print("Word not found.")

    elif choice == 5:
        word = input("Enter word to delete: ").lower()

        if word in dictionary:
            dictionary.pop(word)
            print("Word deleted successfully!")
        else:
            print("Word not found.")

    elif choice == 6:
        print("Program exited.")
        break

    else:
        print("Enter a valid choice between 1 and 6.")