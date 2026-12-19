# ✅ 할 일 목록 (Flask Todo App)

Flask와 Flask-SQLAlchemy로 만든 할 일 관리 웹 애플리케이션입니다.

## 주요 기능
- 할 일 추가 / 수정 / 완료 표시 / 삭제 (CRUD)
- 전체 · 진행 중 · 완료 필터
- 남은 할 일 개수 표시, 완료 항목 일괄 삭제
- SQLite DB에 저장되어 서버를 꺼도 데이터 유지

## 기술 스택
- Python, Flask
- Flask-SQLAlchemy (ORM), SQLite
- Jinja2 템플릿, HTML/CSS

## 실행 방법
```bash
pip install -r requirements.txt
python app.py
```
브라우저에서 http://127.0.0.1:5000 접속

## 구조
```
todo-app/
├── app.py              # 라우팅, DB 모델, CRUD 로직
├── requirements.txt
└── templates/
    └── index.html      # 화면 (Jinja2 템플릿)
```

## 배운 점
- Flask의 라우팅(`@app.route`)으로 URL과 기능을 연결하는 구조
- ORM(SQLAlchemy)으로 SQL 없이 DB를 다루는 방법
- POST 요청 후 redirect하는 PRG 패턴으로 새로고침 시 중복 등록 방지
