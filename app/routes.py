from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from .models import db, Users
from werkzeug.security import generate_password_hash, check_password_hash

main = Blueprint("main", __name__)

@main.route('/')
def home():
    users = Users.query.all()
    print(users)
    return render_template('index.html')

@main.route('/register', methods=['POST', 'GET'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        try:
            user = Users.query.filter_by(username=username).first()

            if user:
                flash("Username already exists, please choose another.", "danger")
                return redirect(url_for('main.register'))
            hash_password = generate_password_hash(password)

            new_user = Users(username = username, password = hash_password)

            db.session.add(new_user)
            db.session.commit()
            flash("Registration successful! You can now login.", "success")
            return redirect(url_for('main.login'))
        except Exception as e:
            flash("Error in register: " + str(e), "danger")
            return redirect(url_for('main.register'))
        
    return render_template('register.html')

@main.route('/login', methods=['POST', 'GET'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        user = Users.query.filter_by(username=username).first()

        if user and check_password_hash(user.password, password):
            session["user_id"] = user.id
            session["username"] = user.username
            flash("Logged in successfully!", "success")
            return redirect(url_for('main.dash'))
        
        flash("Invalid username or password", "danger")
        return redirect(url_for('main.login'))
    
    return render_template('login.html')

@main.route('/dash')
def dash():
    if 'user_id' not in session:
        flash("Please login to access dashboard.", "warning")
        return redirect(url_for('main.login'))
    
    return render_template("dashboard.html")

@main.route("/logout")
def logout():
    session.clear()
    flash("You have been logged out.", "info")
    return redirect(url_for('main.home'))