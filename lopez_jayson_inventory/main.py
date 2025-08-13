from flask import Flask
from flask_mysqldb import MySQL
import hashlib

app = Flask(__name__)

app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = ''
app.config['MYSQL_DB'] = 'inventory_system'

SALT = 'kdjjdljjsjhywgjidggdg'

mysql = MySQL(app)

@app.rout('/')
def index():
    return 'hello world'

@app.route('check_user/')
def check_user():
    password = 'password12345'
    salted = str(SALT + password).encode('utf-8')
    hash = hashlib.sha512(salted).hexdigest()
    return hash 

@app.route('/get-products',methods=['GET'])


if __name__ == '__main__':
    app.run()
    