# Todo API

Flask + SQLite 기반 할일 관리 REST API

## 설치 및 실행

```bash
cd todo-api
pip install -r requirements.txt
python app.py
```

서버가 `http://localhost:5001`에서 실행됩니다.

## API 엔드포인트

### 할일 추가

```
POST /todos
Content-Type: application/json

{
  "title": "장보기",
  "description": "우유, 계란 구매"
}
```

**응답 (201):**
```json
{
  "todo": {
    "id": 1,
    "title": "장보기",
    "description": "우유, 계란 구매",
    "completed": false,
    "created_at": "2026-01-29T12:00:00"
  }
}
```

### 전체 할일 조회

```
GET /todos
```

**응답 (200):**
```json
{
  "todos": [
    {
      "id": 1,
      "title": "장보기",
      "description": "우유, 계란 구매",
      "completed": false,
      "created_at": "2026-01-29T12:00:00"
    }
  ]
}
```

### 특정 할일 조회

```
GET /todos/1
```

**응답 (200):**
```json
{
  "todo": {
    "id": 1,
    "title": "장보기",
    "description": "우유, 계란 구매",
    "completed": false,
    "created_at": "2026-01-29T12:00:00"
  }
}
```

### 할일 수정

```
PUT /todos/1
Content-Type: application/json

{
  "completed": true
}
```

**응답 (200):**
```json
{
  "todo": {
    "id": 1,
    "title": "장보기",
    "description": "우유, 계란 구매",
    "completed": true,
    "created_at": "2026-01-29T12:00:00"
  }
}
```

### 할일 삭제

```
DELETE /todos/1
```

**응답 (200):**
```json
{
  "message": "Todo 1 deleted"
}
```

## 에러 응답

| 상태 코드 | 설명 |
|-----------|------|
| 400 | 잘못된 요청 (빈 제목 등) |
| 404 | 할일을 찾을 수 없음 |
