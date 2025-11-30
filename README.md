# Email Refiner Agent

Google ADK를 사용하여 구현한 AI 에이전트 프로젝트입니다. 이메일 최적화 에이전트와 여행 조언 에이전트를 포함하고 있습니다.

## 프로젝트 구성

### Agents

1. **Email Refiner Agent** (`email_refiner/`)
   - 이메일을 최적화하고 개선하는 멀티 에이전트 시스템
   - 여러 전문가 에이전트들이 협력하여 이메일을 개선

2. **Travel Advisor Agent** (`travel_advisor_agent/`)
   - 여행 관련 질문에 답변하는 에이전트
   - 날씨, 환율, 명소 정보 제공

### 실행 모드

- **API Mode** (`api_mode.ipynb`): FastAPI 서버를 통한 HTTP 요청 방식
- **Code Mode** (`code_mode.ipynb`): 직접 코드로 에이전트 실행

## 기술 스택

- **Google ADK**: Google의 Agent Development Kit
- **Gemini 2.5 Flash**: Google의 Gemini 모델
- **Vertex AI**: Google Cloud의 ML 플랫폼 (배포용)
- **Python 3.13+**

## 설치

### 요구사항

- Python 3.13 이상
- `uv` 패키지 매니저

### 설치 방법

```bash
# 의존성 설치
uv sync

# 개발 의존성 포함 설치
uv sync --group dev
```

## 환경 설정

`.env` 파일을 생성하고 필요한 환경 변수를 설정하세요:

```env
# Google Cloud 설정 (배포 시 필요)
PROJECT_ID=your-project-id
LOCATION=asia-southeast1
BUCKET=gs://your-bucket-name
```

## 사용 방법

### 1. API 모드

FastAPI 서버를 실행하여 HTTP API로 에이전트를 사용할 수 있습니다.

```bash
# 서버 실행
adk api_server

# api_mode.ipynb 노트북에서 API 테스트
```

### 2. 코드 모드

Jupyter 노트북에서 직접 에이전트를 실행할 수 있습니다.

```bash
# Jupyter 노트북 실행
jupyter notebook code_mode.ipynb
```

### 3. Vertex AI 배포

에이전트를 Google Cloud Vertex AI에 배포할 수 있습니다.

```bash
# 배포 실행
python deploy.py

# 배포 관리 (조회, 삭제 등)
python remote.py
```

**주의**: `deploy.py`와 `remote.py`의 프로젝트 ID와 리전을 본인의 설정에 맞게 수정하세요.

## 프로젝트 구조

```
.
├── email_refiner/          # 이메일 리파이너 에이전트
│   ├── agent.py           # 에이전트 정의
│   └── prompt.py          # 프롬프트 정의
├── travel_advisor_agent/  # 여행 조언 에이전트
│   ├── agent.py           # 에이전트 정의
│   └── prompt.py          # 프롬프트 정의
├── api_mode.ipynb         # API 모드 예제
├── code_mode.ipynb        # 코드 모드 예제
├── deploy.py              # Vertex AI 배포 스크립트
├── remote.py              # 배포 관리 스크립트
├── main.py                # 메인 실행 파일
└── pyproject.toml         # 프로젝트 설정 및 의존성
```

## 의존성

주요 의존성:

- `google-adk[eval]>=1.12.0,<1.16.0`: Google Agent Development Kit
- `google-cloud-aiplatform[adk,agent-engines]>=1.111.0`: Vertex AI 플랫폼
- `google-genai>=1.31.0`: Google Gemini API
- `litellm>=1.76.0`: LLM 통합 라이브러리
- `requests>=2.32.5`: HTTP 요청 라이브러리
- `sseclient-py>=1.8.0`: Server-Sent Events 클라이언트

## 라이선스

이 프로젝트는 교육 및 학습 목적으로 작성되었습니다.
