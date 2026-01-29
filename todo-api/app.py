from flask import Flask, request, jsonify
from models import db, Todo

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///todos.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

with app.app_context():
    db.create_all()


# ---------------------
#  GET /todos - 전체 목록 조회
# ---------------------
@app.route("/todos", methods=["GET"])
def get_todos():
    todos = Todo.query.order_by(Todo.created_at.desc()).all()
    return jsonify([t.to_dict() for t in todos]), 200


# ---------------------
#  GET /todos/<id> - 단건 조회
# ---------------------
@app.route("/todos/<int:todo_id>", methods=["GET"])
def get_todo(todo_id):
    todo = db.session.get(Todo, todo_id)
    if todo is None:
        return jsonify({"error": "Todo not found"}), 404
    return jsonify(todo.to_dict()), 200


# ---------------------
#  POST /todos - 새 항목 생성
# ---------------------
@app.route("/todos", methods=["POST"])
def create_todo():
    data = request.get_json()
    if not data or not data.get("title"):
        return jsonify({"error": "title is required"}), 400

    todo = Todo(
        title=data["title"],
        description=data.get("description", ""),
    )
    db.session.add(todo)
    db.session.commit()
    return jsonify(todo.to_dict()), 201


# ---------------------
#  PUT /todos/<id> - 항목 수정
# ---------------------
@app.route("/todos/<int:todo_id>", methods=["PUT"])
def update_todo(todo_id):
    todo = db.session.get(Todo, todo_id)
    if todo is None:
        return jsonify({"error": "Todo not found"}), 404

    data = request.get_json()
    if not data:
        return jsonify({"error": "Request body is required"}), 400

    if "title" in data:
        todo.title = data["title"]
    if "description" in data:
        todo.description = data["description"]
    if "completed" in data:
        todo.completed = bool(data["completed"])

    db.session.commit()
    return jsonify(todo.to_dict()), 200


# ---------------------
#  DELETE /todos/<id> - 항목 삭제
# ---------------------
@app.route("/todos/<int:todo_id>", methods=["DELETE"])
def delete_todo(todo_id):
    todo = db.session.get(Todo, todo_id)
    if todo is None:
        return jsonify({"error": "Todo not found"}), 404

    db.session.delete(todo)
    db.session.commit()
    return jsonify({"message": "Todo deleted"}), 200


if __name__ == "__main__":
    app.run(debug=True, port=5000)
