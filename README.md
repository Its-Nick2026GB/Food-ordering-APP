# Food-ordering-APP

Food Ordering application is a web-based application developed 
using Python, Streamlit and SQLite. It allows users to order food, 
adjust food menu and calculates the total price of the food ordered
through a user-friendly interface.


## 1. Project Purpose

The purpose of this application is to provide a simply tool for
ordering food, adjusting menu and calculate the total price of the
food ordered.

## 2. Main Features

- Food order input
- Addition all the food items
- Display total bill
- Adjust menu


## 3. Technical Requirements

- Programming language: Python
- User interface: Streamlit
- Database: SQLite
- Development environment: GitHub
- Version control: GitHub
- Hosting platform: Streamlit Community Cloud

## 4. Installation Instructions

1. Install Python 3.
2. Clone or download the GitHub repository.
3. Open the project folder in a terminal.

## 5. Development Setup

### 1. Create a virtual environment
```bash
python3 -m venv .venv
```

### 2. Activate the environment
```bash
source .venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

**Note:** The `.venv/` directory should be excluded from Git using `.gitignore`.

## 6. How to Run

Ensure your virtual environment is activated, then run:

```bash
streamlit run app.py
```

The application will open in your web browser.

To deactivate the virtual environment when finished:

```bash
deactivate
```

## 7. How to Use the Application

1. Adjust the food items
2. Select the food items
3. Place the order.
4. View the total bill.


## 8. Project Files
 - app.py - Main application source code.
 - requirements.txt - Required Python libraries.
 - README.md - Project documentation.

## 9. Deployment

The application is hosted on Streamlit Community Cloud.


Application link: https://food-ordering-app-gmovhjwczw7buyuciwzizz.streamlit.app/

## 10. Limitations

- Doesn't have a discount function.
- Does not store previous bill results.
- The customer review section doesn't have option to comment.

## 11. Future Improvements

- Add discount function.
- Add a comment feature for the customers to give reveiws.
- Store data of all the bills.

## 12. Maintenance

- Fix reported errors.
- Test new features before deployment.
- Commit application updates to GitHub.
- Monitor application performance.
