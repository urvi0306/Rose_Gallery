from flask import Flask
from Roses.route import main_bp  # if routes.py is in a subfolder


app = Flask(__name__)
app.register_blueprint(main_bp)

if __name__ == '__main__':
    app.run(debug=True)
