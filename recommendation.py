import pandas as pd

from book_management import stock, genre_list


# Function to recommend books based on genre
def recommend_book(genre):

    if genre.title() in genre_list.values():

        genre_data = pd.DataFrame(stock)

        genre_data = genre_data.transpose()

        genre_data = genre_data.groupby('genre')

        recommended_books = genre_data.get_group(genre.title())

        print("\nBooks recommended for you:")

        print(recommended_books['name'])

    else:

        print(f"No book in the genre {genre.title()}")
