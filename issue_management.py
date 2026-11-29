from book_management import stock, book_info

# Dictionary to store issued book details
issued = {}


# Function to issue a book
def issue_book(book_name, student_id, student_name):

    if book_name.title() in book_info.values():

        book_id = next(
            k for k, v in book_info.items()
            if v.title() == book_name.title()
        )

        if stock[book_id]['stock'] > 0:

            if student_id not in issued:

                issued[student_id] = {
                    'name': student_name,
                    'book': book_name.title()
                }

                stock[book_id]['stock'] -= 1

                print(f"The book named {book_name} is issued to {student_name}")

            else:
                print(
                    f"You have already issued a book named "
                    f"{issued[student_id]['book']}."
                    "\nYou need to return the book to issue a new one."
                )

        else:
            print("Someone has already issued the book. Try after sometime.")

    else:
        print(f"No book named {book_name} in the stock.")


# Function to return a book
def return_book(student_id):

    if student_id not in issued:

        print(
            f"The student with ID {student_id} "
            "has not issued any book from this library."
        )

    else:

        book_name = issued[student_id]['book']

        book_id = next(
            k for k, v in book_info.items()
            if v.title() == book_name.title()
        )

        stock[book_id]['stock'] += 1

        print(f"The book named {book_name} is successfully returned.")

        del issued[student_id]
