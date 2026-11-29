
from book_management import add_book, view_stock
from issue_management import issue_book, return_book
from stock_analysis import graph_stock, alert_lib
from recommendations import recommend_book
from ai_story import brief_story


# Main function connecting all modules
def main():

    print("=" * 40)
    print("       WELCOME TO BOOKBUDDY")
    print("   Library Management System")
    print("=" * 40)

    x = True

    while x:

        print("\nEnter:")
        print("1) To add a book")
        print("2) To issue a book")
        print("3) To return a book")
        print("4) To view stock")
        print("5) To view stock by genre visually")
        print("6) To get stock finishing alerts")
        print("7) To recommend a book to a student")
        print("8) To get a brief about a book")
        print("9) To exit")

        user_choice = input("\nEnter your choice: ")

        if user_choice == '1':

            book_id = input("Enter the book ID: ")
            name = input("Enter the name of the book: ")
            genre = input("Enter the genre of the book: ")
            number_of_books = input("Enter the number of books: ")

            add_book(book_id, name, genre, number_of_books)

        elif user_choice == '2':

            book_name = input("Enter the name of the book: ")
            student_id = input("Enter the student ID: ")
            student_name = input("Enter the student name: ")

            issue_book(book_name, student_id, student_name)

        elif user_choice == '3':

            student_id = input("Enter the student ID: ")

            return_book(student_id)

        elif user_choice == '4':

            view_stock()

        elif user_choice == '5':

            graph_stock()

        elif user_choice == '6':

            alert_lib()

        elif user_choice == '7':

            genre = input("Enter the genre of the book: ")

            recommend_book(genre)

        elif user_choice == '8':

            book_name = input("Enter the name of the book: ")

            brief_story(book_name)

        elif user_choice == '9':

            x = False

            print("\nThank you for using BookBuddy!")

        else:

            print("Invalid Input. Please try again.")


# Calling the main function
if __name__ == "__main__":
    main()
