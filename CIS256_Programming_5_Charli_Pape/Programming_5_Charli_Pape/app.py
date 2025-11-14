# Charli Pape
# CIS256 Fall 2025
# Programming 5

from flask import Flask, render_template_string, request
from flask_bcrypt import Bcrypt
import re


app = Flask(__name__)
bcrypt = Bcrypt(app)

#username and password
USERNAME = "test_user_CSE"
PASSWORD = "TestPassword123"

#hashed password
hashed_password = bcrypt.generate_password_hash(PASSWORD).decode('utf-8')


#This route is to display the login form
@app.route('/login', methods=['GET'])
def login_form():
    # HTML section
    form_html = """
    <!DOCTYPE html>
    <html lang="en">
    <head><title>Login</title></head>
    <body>
        <form method="POST" action="/login">
            <label for="username">Username: </label>
            <input type="text" id="username" name="username">
            <label for="password">Password: </label>
            <input type="password" id="password" name="password">
            
            <input type="submit" value="Login">
        </form>
    </body>
    """
    return render_template_string(form_html)

#This route handles the form submission
@app.route('/login', methods=['POST'])
def login():
    #requests the form data
    username = request.form['username']
    password = request.form['password']

    #Checks if the username has any special characters using re library's search function
    #I allowed _ because the test username you wanted us to use had an underscore
    special_char_check = r'[^A-Za-z0-9_]'
    if re.search(special_char_check, username):
        print("alert")
        return "No special characters allowed"

    #Checks if password length is long enough
    if len(password) < 8:
        return "Passwords must contain at least 8 characters"

    #Checks if password has letters and numbers using any()
    letters = any(x.isalpha() for x in password)
    numbers = any(x.isdigit() for x in password)

    if not(letters and numbers):
        return "Passwords must contain at least one number and letter"

    #Checks that the credentials match using bcrypt's check_password_hash function
    if bcrypt.check_password_hash(hashed_password, password):
        print("Password matches")
        return f"Username: {username}, Password: {password}"
    else:
        return "Password doesn't match"




if __name__ == '__main__':
   app.run(debug=True, host='127.0.0.1', port=5000)
