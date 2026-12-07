print("=========Library book availabillity checker==========")
print("")

#Part 1 : Create book and copy lists 
 
book_list = ["oliver twist","Train to pakistan","Malgudi Days","Discovery of India"]
book_count = [0,4,2,10]
print("")

#Part 2 : Build the Library Dictionary 

library = {library_book:count for library_book,count in zip(book_list,book_count)} 
print("")

#Part 3 : Find Available books 

books_in_stock = [books for books in book_list if library [books] > 0 ]
print(f"Books in stock are {books_in_stock}")
print("")

#Part 4 : Ask for the reader choice 

books_the_reader_wants = (input("Which book you want?"))
print("")

#Part 5 :  Use exit()

if books_in_stock not in book_list :
    print("Out of stock")
    exit()
    
#Part 6 : Use map()

late_fees = [5,7,6,8]
extra_fee = int(input("Enter the extra library fee:"))

updated_fees = list(map(lambda fee: fee + extra_fee,late_fees))
print(f"updated fees {updated_fees}")

#Part 7 : Borrow the book

book_index  = book_list.index(books_the_reader_wants)
chosen_fees = updated_fees[book_index]

print(f"Fees {chosen_fees}")
print(f"update{book_index}")

library[books_the_reader_wants] = library[books_the_reader_wants] - 1 

#Part 8 : Print the final summary card

print(" ====================THE FINAL SUMMARY CARD====================")
print(f"book reader wanted : {books_the_reader_wants}")
print(f"uptaded fees : {updated_fees}")
print(f"uptaded libary stock {library}")
print("")

#Part 9 : Run and explore
#The End
