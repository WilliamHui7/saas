from flask import Flask, render_template_string, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///saas.db'
app.config['SECRET_KEY'] = 'dev'

db = SQLAlchemy(app)

# DATABASE MODEL
class UserAction(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    filename = db.Column(db.String(200))
    result = db.Column(db.String(200))



# SIMPLE HOME PAGE
@app.route("/")
def home():
    actions = UserAction.query.all()

    html = """
    <h1>Mini SaaS Dashboard</h1>
    <form method="POST" action="/add">
        <input name="file" placeholder="Enter fake file name" />
        <button type="submit">Add Action</button>
    </form>

    <h3>History</h3>
    <ul>
    {% for a in actions %}
        <li>{{a.filename}} → {{a.result}}</li>
    {% endfor %}
    </ul>
    """

    return render_template_string(html, actions=actions)

# ADD DATA
@app.route("/add", methods=["POST"])
def add():
    file = request.form["file"]

    action = UserAction(
        filename=file,
        result="would be organized"
    )

    db.session.add(action)
    db.session.commit()

    return redirect(url_for("home"))
with app.app_context():
    db.create_all()
if __name__ == "__main__":
    app.run(debug=True)