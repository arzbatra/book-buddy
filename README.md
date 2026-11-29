BookBuddy – Library Management System
BookBuddy is a menu-driven, terminal-based library management system written in Python. It helps a librarian manage books, track issued books, view stock, identify low-stock titles, recommend books by genre, and generate short AI-assisted book descriptions.
Features
1. Add books – Add a book using its ID, title, genre, and number of available copies.
2. Issue books – Issue an available book to a student using the student's ID and name.
   - A student can have only one book issued at a time.
   - The available stock is reduced when a book is issued.
3. Return books – Return a book using the student's ID. The available stock is increased.
4. View library stock – Display the books currently recorded in the library.
   - Optionally export the stock information to stock.csv.
5. Visualise stock by genre – Display a bar chart showing the total stock for each genre.
6. Low-stock alerts – List books with two or fewer copies remaining.
7. Book recommendations – Display books belonging to a genre entered by the user.
8. AI book description – Use Google's Gemini model to generate a short description (up to 200 characters) of a book.
Project Structure
BookBuddy/
├── main.py                 # Main menu and program entry point
├── book_management.py      # Add books and view/export stock
├── issue_management.py     # Issue and return books
├── stock_analysis.py       # Stock chart and low-stock alerts
├── recommendations.py      # Genre-based book recommendations
└── ai_story.py             # Gemini-powered book descriptions
Requirements
- Python 3.10 or later
- pandas
- matplotlib
- google-generativeai
Installation
1. Download or clone this project and open a terminal in the BookBuddy folder.
2. (Recommended) Create and activate a virtual environment:
   macOS / Linux
   python3 -m venv .venv
   source .venv/bin/activate
   Windows
   python -m venv .venv
   .venv\Scripts\activate
3. Install the required libraries:
   pip install pandas matplotlib google-generativeai
Run the Project
From the BookBuddy folder, run:
python main.py
The terminal displays a menu. Enter the number corresponding to the operation you want to perform and follow the prompts. Choose 9 to exit.
Using the AI Book Description Feature
Choose option 8 from the main menu. Enter the book title and then provide your Google Gemini API key when prompted. The application uses the gemini-2.5-flash model to request a brief description.

Keep your API key private. Do not publish it in the source code or commit it to a public repository.
Data and Important Notes
- Book stock and issued-book records are stored in Python dictionaries while the program is running.
- The current version does not use a database or automatically save the library records between program runs. The stock can be exported manually to stock.csv using option 4.
- The CSV export contains the stock information; it does not save the issued-book records.
- The AI description feature requires a working internet connection and a valid Gemini API key.
- The chart feature opens a Matplotlib graph window.
Technologies Used
- Python – Application logic and menu-driven interface
- Pandas – Tabular display, grouping, and CSV export
- Matplotlib – Stock visualisation
- Google Gemini API (google-generativeai) – AI-generated brief book descriptions
Future Improvements
Possible future enhancements include persistent database storage, input validation, multiple-book issue tracking, and secure API-key configuration.
BookBuddy is a beginner-friendly Python project demonstrating functions, modules, dictionaries, conditional statements, loops, data handling, visualisation, and API integration.
