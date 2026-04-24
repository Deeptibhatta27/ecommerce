# ecommerce
E-commerce Website using python,Django.
Project Overview
Aura Shop is an advanced Django-based e-commerce platform designed with Vibe
Coding principles. It focuses on "Antigravity" UI—a concept where the interface feels
weightless, fluid, and reactive. By leveraging modern asynchronous patterns and JWT
authentication, Aura Shop removes the friction of traditional web reloads.

Core Features

Cinematic Landing Page
High-impact minimalist design with smooth-scroll entry and parallax "floating" product
categories.

JWT Authentication
Advanced security using JSON Web Tokens. Login and Logout flows are handled via
floating modals to maintain user context without page refreshes.

Antigravity Add-to-Cart
Asynchronous "Add to Cart" functionality. Items drift toward the cart icon using CSS
transitions and Fetch API, updating the state instantly.

Dynamic Media Handling

An Antigravity E-Commerce Experience

Optimized Django Media configurations to serve high-quality product imagery
seamlessly.

Tech Stack

Django 5.0 DRF / JWT Tailwind CSS HTMX / Fetch SQLite/Postgres

Installation & Setup
Follow these steps to manifest the project locally:

# 1. Clone & Navigate
git clone https://github.com/user/aura-shop.git
cd aura-shop
# 2. Environment Setup
python -m venv venv
source venv/bin/activate # or venv\Scripts ctivate
# 3. Dependencies
pip install django djangorestframework djangorestframework-simplejwt
# 4. Initialize Physics (Database)
python manage.py makemigrations
python manage.py migrate
# 5. Launch
python manage.py runserver
