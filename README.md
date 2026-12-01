# 📚 BookBuddy – Library Management System

A Python-based, menu-driven **Library Management System** designed to simplify everyday library operations. BookBuddy allows librarians to manage books, track issued copies, monitor inventory, explore genre-based recommendations, and generate AI-powered book descriptions.

---

## ✨ Key Features

| Feature | Description |
|---|---|
| 📖 **Add Books** | Add new books using their ID, title, genre, and available copies. |
| 📤 **Issue Books** | Issue books to students using their unique student ID and name. |
| 📥 **Return Books** | Process book returns and automatically update available stock. |
| 📊 **View Library Stock** | Display all recorded books and optionally export inventory to `stock.csv`. |
| 📈 **Stock Visualisation** | Generate genre-wise stock charts using Matplotlib. |
| ⚠️ **Low-Stock Alerts** | Identify books with two or fewer available copies. |
| 🎯 **Book Recommendations** | Recommend books based on the genre selected by the user. |
| 🤖 **AI Book Descriptions** | Generate short, AI-assisted book descriptions using Google's Gemini API. |

### Additional Rules
- Each student can have only **one book issued at a time**.
- Available stock automatically decreases when a book is issued.
- Available stock increases when a book is returned.
- AI-generated descriptions are limited to **200 characters**.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| **Python 3.10+** | Core programming language and application logic |
| **Pandas** | Data handling, tabular display, and CSV export |
| **Matplotlib** | Library stock visualisation |
| **Google Gemini API** | AI-powered book descriptions |

---

## 📁 Project Structure

```text
BookBuddy/
│
├── main.py                 # Main menu and program entry point
├── book_management.py      # Add books and view/export stock
├── issue_management.py     # Issue and return books
├── stock_analysis.py       # Stock charts and low-stock alerts
├── recommendations.py      # Genre-based recommendations
└── ai_story.py             # Gemini-powered book descriptions
```

---

## ⚙️ Installation & Setup

### 1. Clone or Download the Repository

Open your terminal and navigate to the project directory.

```bash
cd BookBuddy
```

### 2. Create a Virtual Environment (Recommended)

**macOS / Linux**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

**Windows**
```bash
python -m venv .venv
.venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install pandas matplotlib google-generativeai
```

### 4. Run the Application

```bash
python main.py
```

---

## 🚀 How to Use BookBuddy

Once the application starts, a menu will appear in your terminal.

Select the desired operation by entering its corresponding menu number and follow the instructions displayed.

**Select option 9 to exit the application.**

### 🤖 AI Book Description Setup

BookBuddy integrates Google's Gemini AI to generate concise descriptions of books.

1. Select **Option 8** from the main menu.
2. Enter the title of the book.
3. Provide your Google Gemini API key when prompted.
4. The application sends a request to the `gemini-2.5-flash` model.
5. Receive an AI-generated book description of up to 200 characters.

> **Security Note:** Keep your API key private. Never hardcode it into your source files or upload it to a public GitHub repository.

---

## 📦 Data Management

BookBuddy currently uses Python dictionaries to maintain library records during program execution.

| Data | Storage Method |
|---|---|
| Book details | Python dictionaries |
| Available book stock | Python dictionaries |
| Issued-book records | Python dictionaries |
| Exported inventory | `stock.csv` |

**Important Notes:**
- Library records are stored temporarily in memory.
- Data is not automatically preserved after the application closes.
- Users can manually export library stock to `stock.csv`.
- The CSV file contains inventory information only; issued-book records are not included.
- The AI description feature requires an active internet connection and a valid Gemini API key.
- The stock visualisation feature opens a Matplotlib graph window.

---

## 🔮 Future Enhancements

Potential improvements for future versions include:

- [ ] Database integration using SQLite or MySQL.
- [ ] Automatic data persistence between sessions.
- [ ] Improved input validation and error handling.
- [ ] Support for issuing multiple books to a single student.
- [ ] Secure API-key management using environment variables.
- [ ] User authentication and librarian access controls.
- [ ] A graphical user interface (GUI).

---

## 🎓 Learning Outcomes

BookBuddy demonstrates the practical implementation of fundamental Python programming concepts, including:

- Functions and modular programming
- Dictionaries and data structures
- Conditional statements and loops
- File handling and CSV operations
- Data analysis using Pandas
- Data visualisation using Matplotlib
- API integration and AI-powered functionality

---

## 👨‍💻 Project Overview

**BookBuddy** is a beginner-friendly Python project that combines core programming concepts with practical library management operations and modern AI integration.

It demonstrates how different Python modules and external libraries can work together to build a functional, real-world application.

---

⭐ **If you find BookBuddy interesting, consider giving this repository a star!**

*Built with Python 🐍 | Powered by Gemini AI 🤖*
