from flask import Flask,render_template

from routes.agenda import agenda_bp

from routes.adicionar import adicionar_bp

app = Flask(__name__)

import os

app.secret_key = os.environ.get('SECRET_KEY', 'default_secret_key')

@app.route('/')
def homepage():
    return render_template('homepage.html')

app.register_blueprint(agenda_bp, url_prefix='/agenda')

app.register_blueprint(adicionar_bp, url_prefix='/adicionar')

if __name__ == '__main__':
    app.run(debug=True)