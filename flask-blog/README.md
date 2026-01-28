# Flask Personal Blog

Python Flask로 만든 간단한 개인 블로그 애플리케이션입니다.

## 기능

- 글 목록 보기
- 글 작성하기
- 글 상세 보기
- 관리자 페이지 (글 수정/삭제)

## 기술 스택

- **Backend**: Flask 3.0
- **Database**: SQLite (Flask-SQLAlchemy)
- **Frontend**: Bootstrap 5.3
- **Templating**: Jinja2

## 프로젝트 구조

```
flask-blog/
├── app.py              # 메인 Flask 애플리케이션
├── models.py           # 데이터베이스 모델
├── requirements.txt    # Python 패키지 의존성
├── README.md           # 프로젝트 설명
├── templates/          # HTML 템플릿
│   ├── base.html
│   ├── index.html
│   ├── post.html
│   ├── create.html
│   ├── admin.html
│   ├── admin_login.html
│   └── edit.html
└── static/             # 정적 파일
    └── style.css
```

## 설치 및 실행

### 1. 가상 환경 생성 (권장)

```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# 또는
venv\Scripts\activate     # Windows
```

### 2. 패키지 설치

```bash
pip install -r requirements.txt
```

### 3. 애플리케이션 실행

```bash
python app.py
```

### 4. 브라우저에서 접속

```
http://localhost:5000
```

## 관리자 접속

- URL: `http://localhost:5000/admin`
- 기본 비밀번호: `admin123`

> **주의**: 실제 운영 환경에서는 반드시 비밀번호를 변경하고, 환경 변수를 사용하세요.

## 주요 URL

| URL | 설명 |
|-----|------|
| `/` | 글 목록 |
| `/post/<id>` | 글 상세 보기 |
| `/create` | 새 글 작성 |
| `/admin` | 관리자 페이지 |
| `/admin/edit/<id>` | 글 수정 |

## 라이선스

MIT License
