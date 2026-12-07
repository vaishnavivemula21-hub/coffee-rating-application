# Coffee Rating Application

A simple web application built with Python, Flask, and SQLite for VirtualWorks Internship Task 3.

Users can view a list of coffee drinks and vote for their favourite. Every vote is sent to the Flask backend and saved in an SQLite database. The updated vote count is displayed on the same page.

## Features

- Displays five coffee choices
- Vote button for every coffee item
- Saves votes in an SQLite database
- Updates the vote count after each click
- Responsive layout for desktop and mobile screens

## Technologies Used

- Python
- Flask
- SQLite
- HTML
- CSS

## Project Structure

```text
coffee-rating-application/
├── app.py
├── requirements.txt
├── README.md
├── templates/
│   └── index.html
└── static/
    └── style.css
```

## Run Locally

1. Install Python 3.
2. Open a terminal in the project folder.
3. Install the required package:

   ```bash
   pip install -r requirements.txt
   ```

4. Start the application:

   ```bash
   python app.py
   ```

5. Open this address in your browser:

   `http://127.0.0.1:5000`

The SQLite database file (`coffee_ratings.db`) is created automatically when the application starts. Vote counts remain saved when the page is refreshed or the application is restarted.
