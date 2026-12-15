"""
# Home page for food ordering app

Welcome page for the food ordering application.

Contains a welcome message and navigation to the menu.

"""

from components.header import render_header
from components.page_setup import setup_page

PAGE_INFO = {
    "html_title": "The Sluagh",
    "icon": "🧟‍♀️",
    "page_title": "Welcome to The Sluagh",
    "header_text": "Great food, Fast delivery, At a Horrible price..",
    "header_image": "assets/images/Logo_transparent_BG.png",
}


setup_page(PAGE_INFO)
render_header(PAGE_INFO)
