from flask import Flask
from flask_restful import Api, Resource, reqparse, abort
from flask_cors import CORS
from models import db, Todo

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///todos.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
CORS(app)
api = Api(app)

with app.app_context():
    db.create_all()

# Request parsers
todo_parser = reqparse.RequestParser()
todo_parser.add_argument('title', type=str, help='Title is required', required=True)
todo_parser.add_argument('description', type=str, default='')
todo_parser.add_argument('completed', type=bool, default=False)

todo_update_parser = reqparse.RequestParser()
todo_update_parser.add_argument('title', type=str)
todo_update_parser.add_argument('description', type=str)
todo_update_parser.add_argument('completed', type=bool)


def get_todo_or_404(todo_id):
    todo = db.session.get(Todo, todo_id)
    if not todo:
        abort(404, message=f"Todo {todo_id} not found")
    return todo


class TodoListResource(Resource):
    def get(self):
        """Get all todos."""
        todos = Todo.query.order_by(Todo.created_at.desc()).all()
        return {'todos': [t.to_dict() for t in todos]}, 200

    def post(self):
        """Create a new todo."""
        args = todo_parser.parse_args()

        if not args['title'].strip():
            abort(400, message="Title cannot be empty")

        todo = Todo(
            title=args['title'].strip(),
            description=args.get('description', '') or '',
            completed=args.get('completed', False)
        )
        db.session.add(todo)
        db.session.commit()

        return {'todo': todo.to_dict()}, 201


class TodoResource(Resource):
    def get(self, todo_id):
        """Get a specific todo."""
        todo = get_todo_or_404(todo_id)
        return {'todo': todo.to_dict()}, 200

    def put(self, todo_id):
        """Update a todo."""
        todo = get_todo_or_404(todo_id)
        args = todo_update_parser.parse_args()

        if args['title'] is not None:
            if not args['title'].strip():
                abort(400, message="Title cannot be empty")
            todo.title = args['title'].strip()

        if args['description'] is not None:
            todo.description = args['description']

        if args['completed'] is not None:
            todo.completed = args['completed']

        db.session.commit()
        return {'todo': todo.to_dict()}, 200

    def delete(self, todo_id):
        """Delete a todo."""
        todo = get_todo_or_404(todo_id)
        db.session.delete(todo)
        db.session.commit()
        return {'message': f"Todo {todo_id} deleted"}, 200


api.add_resource(TodoListResource, '/todos')
api.add_resource(TodoResource, '/todos/<int:todo_id>')

if __name__ == '__main__':
    app.run(debug=True, port=5001)
