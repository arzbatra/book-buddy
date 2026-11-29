import pandas as pd

# Dictionaries to store book information
book_info = {}
stock = {}
genre_list = {}


# Function to add a book to the library
def add_book(book_id, name, genre, number_of_books):

    if book_id in stock:
        print("Book already exists")

    else:
        stock[book_id] = {
            'name': name.title(),
            'genre': genre.title(),
            'stock': int(number_of_books)
        }

        book_info[book_id] = name.title()
        genre_list[name.title()] = genre.title()

        print(f"The book named {name.title()} is successfully added to the stock.")


# Function to view the library stock
def view_stock():

    stock_data = pd.DataFrame(stock)
    stock_data = stock_data.transpose()

    print(stock_data)

    ask_user = input(
        "Do you want to download the CSV file of the library stock? (Y/N): "
    )

    if ask_user.upper() == 'Y':

        stock_data.to_csv('stock.csv', index=True)
        print("The file is ready. You may download it.")

    elif ask_user.upper() == 'N':

        print("Okay. Not creating the CSV file.")

    else:
        print("Invalid Input.")
