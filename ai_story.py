import google.generativeai as genai


# Function to generate a brief story about a book
def brief_story(book_name):

    api_key = input("Enter your Gemini API Key: ")

    genai.configure(api_key=api_key)

    model = genai.GenerativeModel("gemini-2.5-flash")

    prompt = (
        f"Give a brief description of the book {book_name}. "
        "Make sure the response contains no more than 200 characters."
    )

    try:

        response = model.generate_content(prompt)

        print(f"\nBookBuddy: {response.text}")

    except Exception as e:

        print("Unable to generate the book summary.")
        print("Error:", e)
