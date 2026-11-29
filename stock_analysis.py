import pandas as pd
import matplotlib.pyplot as plt

from book_management import stock


# Function to generate graphs of stock grouped by genre
def graph_stock():

    if len(stock) == 0:
        print("No books available in the library.")
        return

    stock_data = pd.DataFrame(stock)
    stock_data = stock_data.transpose()

    genre_data = stock_data.groupby('genre')['stock'].sum()

    genre_data.plot(kind='bar', color='red')

    plt.title('Book Stock by Genre')
    plt.xlabel('Genre')
    plt.ylabel('Number of Books')

    plt.tight_layout()
    plt.show()


# Function to alert the librarian about low stock
def alert_lib():

    out_of_stock = []

    print("The books running out of stock:-")

    for book_id, book in stock.items():

        if book['stock'] <= 2:

            out_of_stock.append(book['name'])

            print(f"{book['name']} - Only {book['stock']} copies left")

    if len(out_of_stock) == 0:

        print("All books have sufficient stock.")

    return out_of_stock
