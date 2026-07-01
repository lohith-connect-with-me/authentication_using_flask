from flask import Flask,request,render_template,url_for,redirect,flash
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.exc import IntegrityError
from flask_login import LoginManager, UserMixin, login_user,logout_user,login_required,current_user
from werkzeug.security import generate_password_hash, check_password_hash

app=Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI']= 'sqlite:///login.db'
app.config['SQLALCHEMY_BINDS'] = { 'enquires':'sqlite:///enquires.db'}
app.secret_key = 'replace-with-a-real-secret-key'
db=SQLAlchemy(app)

class users(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username=db.Column(db.String(100),unique=True,nullable=False)
    password=db.Column(db.String(10000), nullable=False)

class enquiry(db.Model):
    __bind_key__='enquires'
    id=db.Column(db.Integer, primary_key=True)
    Name=db.Column(db.String(100))
    phone=db.Column(db.String(10),unique=True)
    email=db.Column(db.String(100), unique=True)
    service=db.Column(db.String(50))
    message=db.Column(db.String(500))

with app.app_context():
    db.create_all()

@app.route('/', methods=['GET', 'POST'])
def User_reg():
    error1=None
    error2=None
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        confirm = request.form.get('confirm_password')

        if password != confirm:
            error1="Password does not match !!"
        elif users.query.filter_by(username=username).first():
                error2="Username already taken!!"
        else:   
            new_user = users(username=username, password=generate_password_hash(password))
            db.session.add(new_user)
            db.session.commit()

            flash('account created please log in')
            return redirect(url_for('user_login'))

    return render_template('register.html',error1=error1,error2=error2)


@app.route('/login', methods=['GET', 'POST'])
def user_login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')

        user = users.query.filter_by(username=username).first()

        if user and check_password_hash(user.password, password):
            flash("login successful")
            return redirect(url_for('enquire_request'))
        else:
            flash("username or password is not correct")
            return redirect(url_for('user_login'))

    return render_template('login.html')   



@app.route('/request', methods=['GET','POST'])
def enquire_request():
    error = None
    success=None
    if request.method=='POST':
        name=request.form['username']
        ph=request.form['phone']
        em=request.form['email']
        ser=request.form['service']
        me=request.form['message']

        try:

            new_entry=enquiry(Name=name, phone=ph, email=em, service=ser, message=me)
            db.session.add(new_entry)
            db.session.commit()
            success= f"hello {name} ,we have your request with us will get in touch soon, THANK YOU" 
        
        except IntegrityError:
            db.session.rollback()
            error="this E-mail or phone is already registred"
       
    return render_template('app.html',error=error,success=success)

if __name__=='__main__':
    app.run(debug=True)