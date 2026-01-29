# Todo REST API

Flask와 SQLite를 사용한 Todo CRUD REST API입니다.

## 설치 및 실행

```bash
cd todo-api
pip install -r requirements.txt
python app.py
```

서버가 `http://localhost:5000` 에서 실행됩니다.

## API 엔드포인트

| Method | URL             | 설명          |
|--------|-----------------|---------------|
| GET    | /todos          | 전체 목록 조회 |
| GET    | /todos/:id      | 단건 조회      |
| POST   | /todos          | 새 항목 생성   |
| PUT    | /todos/:id      | 항목 수정      |
| DELETE | /todos/:id      | 항목 삭제      |

## 요청 예시

### 생성

```bash
curl -X POST http://localhost:5000/todos \
  -H "Content-Type: application/json" \
  -d '{"title": "장보기", "description": "우유, 계란 사기"}'
```

### 전체 조회

```bash
curl http://localhost:5000/todos
```

### 단건 조회

```bash
curl http://localhost:5000/todos/1
```

### 수정

```bash
curl -X PUT http://localhost:5000/todos/1 \
  -H "Content-Type: application/json" \
  -d '{"completed": true}'
```

### 삭제

```bash
curl -X DELETE http://localhost:5000/todos/1
```

## 기술 스택

- Python 3
- Flask
- Flask-SQLAlchemy
- SQLite
