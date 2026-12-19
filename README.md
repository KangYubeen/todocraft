# ⛏ TodoCraft

<img width="1899" height="936" alt="1797694253591_image" src="https://github.com/user-attachments/assets/9fbb0d58-4755-4755-85e2-651146bb6cfe" />


마인크래프트에서 영감을 받은 픽셀 아트 디자인의 할 일 관리 웹 애플리케이션입니다.
Flask와 Flask-SQLAlchemy로 만들었습니다.

## 주요 기능
- 할 일 추가 / 수정 / 완료 표시 / 삭제 (CRUD)
- 마감일 설정, 기한이 지난 할 일 강조 표시
- ⭐ 중요 표시 (중요한 할 일이 위로 정렬)
- 키워드 검색
- 최신순 / 마감일순 정렬, 전체 · 진행 중 · 완료 필터
- 검색어와 정렬, 필터 상태를 함께 유지
- 마인크래프트 감성의 픽셀 노을 테마 디자인 (CSS 애니메이션: 흐르는 구름, 반딧불, 버튼 효과 등)

## 기술 스택
- **Backend**: Python, Flask
- **Database**: SQLite, Flask-SQLAlchemy (ORM)
- **Frontend**: Jinja2 템플릿, HTML, CSS (외부 UI 라이브러리 없이 직접 작성)

## 실행 방법
```bash
pip install -r requirements.txt
python app.py
```
브라우저에서 http://127.0.0.1:5000 에 접속하세요.

## 프로젝트 구조
```
todocraft/
├── app.py              # 라우팅, DB 모델, CRUD 로직
├── requirements.txt
└── templates/
    └── index.html      # 화면 (Jinja2 템플릿 + CSS)
```

## 배운 점
- Flask 라우팅(`@app.route`)으로 URL과 기능을 연결하는 구조를 익혔습니다.
- SQLAlchemy ORM으로 SQL을 직접 쓰지 않고 DB를 다루는 방법을 익혔습니다.
- 쿼리에 필터, 검색, 정렬 조건을 단계적으로 덧붙이는 방식으로 기능을 확장했습니다.
- POST 요청 후 리다이렉트하는 PRG 패턴으로 새로고침할 때 중복 등록되는 문제를 막았습니다.
- 모델을 바꿀 때 기존 DB와 구조가 맞지 않는 문제를 겪으면서, 실제 서비스에서는 Flask-Migrate 같은 마이그레이션 도구가 필요하다는 것을 알게 됐습니다.
