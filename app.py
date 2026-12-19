import os
from datetime import datetime, date

from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///todo.db"  # 같은 폴더(instance/)에 DB 파일 생성
app.secret_key = os.environ.get("SECRET_KEY", "dev-only-secret")  # 배포 시 환경 변수로 설정

db = SQLAlchemy(app)


# ---- 모델: DB 테이블 구조 ----
class Todo(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    done = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.now)
    due = db.Column(db.Date)   # 마감일 (비워도 됨)
    star = db.Column(db.Boolean, default=False)   # 중요 표시


with app.app_context():
    db.create_all()  # 테이블이 없으면 만들어 줌


# ---- 라우트 ----
@app.route("/")
def index():
    show = request.args.get("show", "all")  # all / active / done
    q = request.args.get("q", "").strip()     # 검색어
    sort = request.args.get("sort", "new")   # 정렬: new 또는 due
    query = Todo.query
    if show == "active":
        query = query.filter_by(done=False)
    elif show == "done":
        query = query.filter_by(done=True)
    if q:
        query = query.filter(Todo.title.contains(q))

    if sort == "due":
        query = query.order_by(Todo.done, Todo.due.is_(None), Todo.due)
    else:
        query = query.order_by(Todo.done, Todo.star.desc(), Todo.created_at.desc())
    todos = query.all()

    left = Todo.query.filter_by(done=False).count()
    return render_template("index.html", todos=todos, left=left, show=show, q=q, sort=sort, today=date.today())


@app.route("/add", methods=["POST"])
def add():                                   # Create
    title = request.form.get("title", "").strip()
    if not title:
        flash("할 일을 입력해 주세요.")
    elif len(title) > 200:
        flash("200자 이내로 입력해 주세요.")
    else:
        due_str = request.form.get("due")
        due = date.fromisoformat(due_str) if due_str else None
        db.session.add(Todo(title=title, due=due))
        db.session.commit()
    return redirect(url_for("index"))


@app.route("/toggle/<int:todo_id>", methods=["POST"])
def toggle(todo_id):                         # Update
    todo = db.get_or_404(Todo, todo_id)
    todo.done = not todo.done
    db.session.commit()
    return redirect(request.referrer or url_for("index"))

@app.route("/star/<int:todo_id>", methods=["POST"])
def toggle_star(todo_id):
    todo = db.get_or_404(Todo, todo_id)
    todo.star = not todo.star
    db.session.commit()
    return redirect(request.referrer or url_for("index"))


@app.route("/edit/<int:todo_id>", methods=["POST"])
def edit(todo_id):                           # Update
    todo = db.get_or_404(Todo, todo_id)
    title = request.form.get("title", "").strip()
    if title:
        todo.title = title[:200]
        db.session.commit()
    return redirect(request.referrer or url_for("index"))


@app.route("/delete/<int:todo_id>", methods=["POST"])
def delete(todo_id):                         # Delete
    todo = db.get_or_404(Todo, todo_id)
    db.session.delete(todo)
    db.session.commit()
    return redirect(request.referrer or url_for("index"))


@app.route("/clear-done", methods=["POST"])
def clear_done():
    Todo.query.filter_by(done=True).delete()
    db.session.commit()
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)
