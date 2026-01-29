from flask import Flask, jsonify, request
from flask_cors import CORS

from config import Config
from models import Todo, db


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    CORS(app)

    with app.app_context():
        db.create_all()

    register_routes(app)
    return app


def register_routes(app):
    # ── GET /todos ── 전체 목록 조회 ──
    @app.route("/todos", methods=["GET"])
    def get_todos():
        todos = Todo.query.order_by(Todo.created_at.desc()).all()
        return jsonify([t.to_dict() for t in todos])

    # ── GET /todos/<id> ── 단건 조회 ──
    @app.route("/todos/<int:todo_id>", methods=["GET"])
    def get_todo(todo_id):
        todo = db.session.get(Todo, todo_id)
        if todo is None:
            return jsonify({"error": "Todo not found"}), 404
        return jsonify(todo.to_dict())

    # ── POST /todos ── 새 할일 생성 ──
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

    # ── PUT /todos/<id> ── 수정 ──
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
            todo.completed = data["completed"]

        db.session.commit()
        return jsonify(todo.to_dict())

    # ── DELETE /todos/<id> ── 삭제 ──
    @app.route("/todos/<int:todo_id>", methods=["DELETE"])
    def delete_todo(todo_id):
        todo = db.session.get(Todo, todo_id)
        if todo is None:
            return jsonify({"error": "Todo not found"}), 404

        db.session.delete(todo)
        db.session.commit()
        return jsonify({"message": "Todo deleted"}), 200

    # ── Health check ──
    @app.route("/health", methods=["GET"])
    def health():
        return jsonify({"status": "ok"})


app = create_app()

if __name__ == "__main__":
    app.run(debug=True, port=5000)
