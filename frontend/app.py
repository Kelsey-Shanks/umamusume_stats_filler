# Programmer: Kelsey Shanks
# Date: 07-18-2026 
# Description: This is the main program that centralizes the screencapture functions and statistics checking function.

from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)
