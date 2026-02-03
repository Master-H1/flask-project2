from flask import Blueprint, render_template

main = Blueprint("main", __name__)

@main.route('/')
def home():
    return render_template("index.html", name="Flask Developer")

# About us
@main.route('/about')
def about():
    return render_template("about.html")

# Services
@main.route('/services')
def services():
    return render_template("services.html")

# Contact us
@main.route('/contact')
def contact():
    return render_template("contact.html")

# User profile
@main.route('/profile/<name>/<int:age>')
def user_profile(name, age):
    return render_template("user_profile.html", name=name, age=age)