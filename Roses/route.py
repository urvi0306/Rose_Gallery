from flask import Blueprint, render_template

main_bp = Blueprint('main', __name__, template_folder='templates')

@main_bp.route('/')
def index():
    return render_template('home.html')

@main_bp.route('/home.html')
def home():
    return render_template('home.html')

@main_bp.route('/bouquets.html')
def bouquets():
    return render_template('bouquets.html')

@main_bp.route('/about.html')
def about():
    return render_template('about.html')
