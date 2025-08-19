# 🔍 인스티즈 댓글 크롤링 프로젝트

> 인스티즈(instiz) 게시판의 댓글을 자동으로 수집하고 분석하는 Python 크롤링 도구입니다.

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python&logoColor=white)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Status](https://img.shields.io/badge/Status-Active-green.svg)](https://github.com/username/instiz-crawler)

## 📋 목차

- [프로젝트 소개](#-프로젝트-소개)
- [주요 기능](#-주요-기능)
- [설치 방법](#-설치-방법)
- [사용법](#-사용법)
- [설정 옵션](#-설정-옵션)
- [출력 데이터 형식](#-출력-데이터-형식)
- [주의사항](#-주의사항)
- [기여하기](#-기여하기)
- [라이선스](#-라이선스)

## 🎯 프로젝트 소개

이 프로젝트는 인스티즈 커뮤니티의 댓글 데이터를 효율적으로 수집하여 트렌드 분석, 감정 분석, 키워드 추출 등의 목적으로 활용할 수 있도록 도와줍니다.

### 개발 배경
- 인스티즈 커뮤니티의 실시간 여론 파악 필요성
- 특정 주제에 대한 댓글 트렌드 분석
- 데이터 기반 의사결정을 위한 정보 수집

## ✨ 주요 기능

- 📊 **다양한 게시판 지원**: 아이차트, 연예가화제, 인기글 등
- 🔄 **실시간 크롤링**: 새로운 댓글 자동 감지 및 수집
- 💾 **다양한 저장 형식**: CSV, JSON, Excel 지원
- 🛡️ **안전한 크롤링**: Rate limiting 및 IP 차단 방지 기능
- 🔍 **키워드 필터링**: 특정 키워드 포함 댓글만 수집 가능
- 📈 **통계 분석**: 댓글 수, 반응 수 등 기본 통계 제공

## 🚀 설치 방법

### 요구사항
- Python 3.8 이상
- pip 패키지 매니저

### 설치 단계

1. **저장소 클론**
```bash
git clone https://github.com/username/instiz-comment-crawler.git
cd instiz-comment-crawler
```

2. **가상환경 생성 (권장)**
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

3. **의존성 설치**
```bash
pip install -r requirements.txt
```

## 📖 사용법

### 기본 사용법

```python
from instiz_crawler import InstizCrawler

# 크롤러 초기화
crawler = InstizCrawler()

# 특정 게시글의 댓글 크롤링
comments = crawler.crawl_comments(
    post_url="https://www.instiz.net/pt/12345678",
    max_comments=100
)

# 결과 저장
crawler.save_to_csv(comments, "comments.csv")
```

### 고급 사용법

```python
# 설정 옵션과 함께 사용
crawler = InstizCrawler(
    delay=2.0,  # 요청 간 딜레이 (초)
    user_agent="custom-user-agent",
    max_retries=3
)

# 키워드 필터링
filtered_comments = crawler.crawl_with_filter(
    post_url="https://www.instiz.net/pt/12345678",
    keywords=["아이돌", "콘서트"],
    exclude_keywords=["광고", "스팸"]
)
```

### CLI 사용법

```bash
# 단일 게시글 크롤링
python main.py --url "https://www.instiz.net/pt/12345678" --output comments.csv

# 여러 게시글 일괄 처리
python main.py --urls urls.txt --output-dir ./results/

# 실시간 모니터링 모드
python main.py --monitor --board "ichart" --interval 300
```

## ⚙️ 설정 옵션

### config.json 파일 설정

```json
{
    "crawler": {
        "delay": 1.5,
        "max_retries": 3,
        "timeout": 30,
        "user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
    },
    "output": {
        "format": "csv",
        "encoding": "utf-8",
        "include_timestamp": true
    },
    "filters": {
        "min_comment_length": 5,
        "max_comment_length": 1000,
        "exclude_deleted": true
    }
}
```

### 환경 변수

```bash
# .env 파일에 설정
INSTIZ_DELAY=2.0
INSTIZ_MAX_RETRIES=3
INSTIZ_OUTPUT_DIR=./data/
```

## 📊 출력 데이터 형식

### CSV 형식
```csv
댓글ID,작성자,내용,작성시간,좋아요수,신고수,게시글URL,수집시간
12345,user123,정말 재미있네요!,2024-08-19 15:30:22,15,0,https://instiz.net/pt/12345678,2024-08-19 16:00:00
```

### JSON 형식
```json
{
    "comments": [
        {
            "comment_id": "12345",
            "author": "user123",
            "content": "정말 재미있네요!",
            "created_at": "2024-08-19T15:30:22",
            "likes": 15,
            "reports": 0,
            "post_url": "https://instiz.net/pt/12345678",
            "crawled_at": "2024-08-19T16:00:00"
        }
    ],
    "metadata": {
        "total_comments": 1,
        "crawl_duration": "00:05:32",
        "success_rate": 0.98
    }
}
```

## ⚠️ 주의사항

### 법적 고려사항
- 개인정보 보호법 준수 필요
- 저작권법 위반 방지
- 서비스 이용약관 확인 필수

### 기술적 주의사항
- **Rate Limiting**: 과도한 요청으로 인한 IP 차단 방지
- **로봇 배제 표준**: robots.txt 파일 준수
- **서버 부하**: 적절한 딜레이 설정으로 서버 부하 최소화

### 윤리적 가이드라인
- 수집한 데이터의 악용 금지
- 개인정보 식별 정보 제거
- 연구 및 분석 목적으로만 사용

## 📈 성능 최적화

```python
# 멀티스레딩 사용
crawler = InstizCrawler(
    workers=4,  # 동시 스레드 수
    batch_size=50  # 배치 처리 크기
)

# 캐싱 활용
crawler.enable_cache(
    cache_dir="./cache/",
    cache_duration=3600  # 1시간
)
```

## 🐛 문제 해결

### 자주 발생하는 문제

**403 Forbidden 오류**
```python
# User-Agent 변경
crawler = InstizCrawler(
    user_agent="Mozilla/5.0 (compatible; InstizBot/1.0)"
)
```

**연결 타임아웃**
```python
# 타임아웃 설정 증가
crawler = InstizCrawler(timeout=60)
```

**인코딩 문제**
```python
# 인코딩 명시적 설정
crawler.save_to_csv(comments, "output.csv", encoding="utf-8-sig")
```

## 🤝 기여하기

기여를 환영합니다! 다음 단계를 따라주세요:

1. 저장소를 Fork합니다
2. 새로운 기능 브랜치를 생성합니다 (`git checkout -b feature/새기능`)
3. 변경사항을 커밋합니다 (`git commit -am '새 기능 추가'`)
4. 브랜치에 Push합니다 (`git push origin feature/새기능`)
5. Pull Request를 생성합니다

### 개발 환경 설정

```bash
# 개발용 의존성 설치
pip install -r requirements-dev.txt

# 코드 스타일 검사
flake8 instiz_crawler/

# 테스트 실행
pytest tests/
```

## 📝 변경 로그

### v1.2.0 (2024-08-19)
- 실시간 모니터링 기능 추가
- JSON 출력 형식 지원
- 성능 최적화

### v1.1.0 (2024-08-01)
- 키워드 필터링 기능 추가
- CLI 인터페이스 개선
- 버그 수정

### v1.0.0 (2024-07-15)
- 초기 릴리즈
- 기본 크롤링 기능 구현

## 📄 라이선스

이 프로젝트는 MIT 라이선스 하에 배포됩니다. 자세한 내용은 [LICENSE](LICENSE) 파일을 참조하세요.

## 🔗 관련 링크

- [인스티즈 공식 사이트](https://www.instiz.net)
- [프로젝트 이슈 트래커](https://github.com/username/instiz-crawler/issues)
- [개발자 블로그](https://blog.example.com)

## 👨‍💻 개발자

**Your Name** - [@yourusername](https://github.com/yourusername)

프로젝트에 관한 질문이나 제안사항이 있으시면 언제든 연락주세요!

---

⭐ 이 프로젝트가 도움이 되셨다면 스타를 눌러주세요!
