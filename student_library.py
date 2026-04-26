books =[]

try:
    with open("books.txt", "r") as f:
         for line in f:
              name,author,qty = line.strip().split(",")
              books.append([name, author, int(qty)])
except FileNotFoundError:
    pass

def save_books():
    with open ("books.txt", "w") as f:
        for book in books:
            f.write(f"{book[0]}, {book[1]}, {book[2]}\n")
while True:
    print("\n--- Library Menu ---")
    print("1.Add Books")
    print("2.View Books")
    print("3.Issue Book")
    print("4.Return Book")
    print("5.Delete Book")
    print("6.Exit")

    choice = input("enter your choice: ")

    if choice == "1":
        name = input("enter book name: ")
        author = input("enter author name: ")
        qty = int(input("enter quantity: "))

        books.append([name,author,qty])

        with open("books.txt", "a") as f:
             f.write(f"{name}, {author}, {qty}\n")     
        print("Book added successfully")

    elif choice == "2":
        if len(books) == 0:
            print("no books available")
        else:
            print("\n--- book list ---")
            for book in books:
                print("Name:", book[0], "| author:", book[1], "| quantity:", book[2])
        

    elif choice == "3":
        book_name = input("enter book name to issue: ")

        found = False

        for book in books:
            if book_name.lower() in book[0].lower():
                if book [2] > 0:
                    book[2] -= 1
                    print("book issued successfully")
                else:
                    print("book out of stock")
                found = True
                break
            
        if not found:
          print("book not found")
    

    elif choice == "4":
        book_name = input("enter book name to return: ").strip().lower()

        found = False

        for book in books:
            if book[0].strip().lower() == book_name:
                book[2] += 1
                print("book returned successfully")

                found = True
                break
        if not found:
            print("book not found")

    elif choice == "5":
        book_name = input("enter book name to delete: ").strip().lower()

        found = False

        for book in books:
            if book[0].strip().lower() == book_name:
                books.remove(book)
                print("book deleted successfully")
                save_books()
                found = True
                break
        if not found:
            print("book not found")
    
        

    elif choice == "6":
        print("Existing...")
        break
    else:
        print("Invalid choice")
