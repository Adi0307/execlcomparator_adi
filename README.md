# Excel Comparator

Excel Comparator is a Python Flask web application that allows users to upload two Excel files, select or define a primary key (by choosing columns or concatenating columns), and compare the files. The app uses pandas for Excel processing and provides a simple HTML frontend for file upload and key selection.

## Features
- Upload two Excel files
- Select a primary key column or define one by concatenating columns
- Compare the files and view differences
- Simple, user-friendly web interface
- Test-Driven Development (TDD) setup with pytest

## Setup Instructions
1. Create a Python virtual environment:
   ```powershell
   python -m venv venv
   .\venv\Scripts\activate
   ```
2. Install dependencies:
   ```powershell
   pip install flask pandas pytest
   ```
3. Run the application:
   ```powershell
   python app.py
   ```
4. Run tests:
   ```powershell
   pytest
   ```

## Usage
- Open the web app in your browser.
- Upload two Excel files.
- Select or define the primary key.
- View the comparison results.

## Project Structure
- `app.py`: Main Flask application
- `templates/`: HTML templates
- `static/`: Static files (CSS, JS)
- `tests/`: Pytest test cases

## License
MIT
