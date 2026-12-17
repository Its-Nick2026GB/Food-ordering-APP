# Food-ordering-APP

Food Ordering application is a web-based application developed 
using Python, Streamlit and SQLite. It allows users to order food, 
adjust food menu and calculates the total price of the food ordered
through a user-friendly interface.


## 1. Project Purpose

The purpose of this application is to provide a simply tool for 
ordering food online, add food items to the basket, and calculate 
the total price of thefood ordered

## 2. Main Features

- Sign-up
- Login
- Select food items
- Order food items
- Display total bill and other details
- Logout


## 3. Technical Requirements

- Programming language: Python and CSS
- User interface: Streamlit
- Database: SQLite3
- Development environment: GitHub
- Version control: GitHub
- Hosting platform: Streamlit Community Cloud

## 4. Installation Instructions

1. Install Python 3.
2. Clone or download the GitHub repository.
3. Open the project folder in a terminal.
4. Install the required libraries.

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
streamlit run streamlit_app.py
```

The application will open in your web browser.

To deactivate the virtual environment when finished:

```bash
deactivate
```


## 7. How to Use the Application

1. Sign up and Register.
2. Log in.
3. Go to the menu page and select food items.
4. Check the basket to finalize food order.
5. Order the food.
6. Track your order.


## 8. Project Files
 - app_pages - Main application source code.
 - requirements.txt - Required Python libraries.
 - README.md - Project documentation.
 - database - Main data maintainance source code, stores, maintain and share data.
 - .devcontainer - Configures reproducible containerized development environments.
 - assets - reusable assets and images.
 - components - reusable user interface building blocks.
 - .gitignore - tells git which files to ignore.
 - streamlit_app.py - main entry script for streamlit app.

## 9. Deployment

The application is hosted on Streamlit Community Cloud.


Application link: https://food-ordering-app-gmovhjwczw7buyuciwzizz.streamlit.app/

## 10. Limitations

- Doesn't have a discount function.
- Cannot adjust the food items ordered.
- There is no customer food review page.

## 11. Future Improvements

- Add discount function.
- Add a feature for the customers to give reveiws.
- Add a way to adjust the food even after ordering.

## 12. Maintenance

- Fix reported errors.
- Test new features before deployment.
- Commit application updates to GitHub.
- Monitor application performance.
