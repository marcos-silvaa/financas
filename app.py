from Flask import Flask ,render_template , redirect ,request, url_for

from models import db , Usuario , lancamento
from flask_login import LoginManager , login_user,login_required , current_user
from werkzeug.security import generate_password_hash , check_password_hash
import pandas as pd

app = Flask(__name__)

app.config['SECRET_KEY'] = '123456'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite://banco.db'

db.init_app(app)