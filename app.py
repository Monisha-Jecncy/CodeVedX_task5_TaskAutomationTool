from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///tasks.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)


class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200))
    status = db.Column(db.String(20), default="Pending")


with app.app_context():
    db.create_all()


@app.route("/")
def home():
    tasks = Task.query.all()
    return render_template("index.html", tasks=tasks)


@app.route("/add", methods=["GET", "POST"])
def add_task():
    if request.method == "POST":
        task = Task(title=request.form["title"])

        db.session.add(task)
        db.session.commit()

        return redirect("/")

    return render_template("add_task.html")


@app.route("/complete/<int:id>")
def complete_task(id):
    task = Task.query.get_or_404(id)
    task.status = "Completed"

    db.session.commit()

    return redirect("/")


@app.route("/delete/<int:id>")
def delete_task(id):
    task = Task.query.get_or_404(id)

    db.session.delete(task)
    db.session.commit()

    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)
