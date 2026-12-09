# 패키지 판단 카드 — 오픈소스 커뮤니티 특강 3교시

> 작성자: student01 · 확인 시점:
> 실행하기 전에 예상 칸을 먼저 채운다. 카드의 값은 PyPI가 확인 시점에 준 값이다. 판단은 「쓴다」, 「조건부」, 「쓰지 않는다」 중 하나와 근거로 적는다.

## 1. 판단 카드 (`uv run ex05`)

| 항목 | `ollama` | `huggingface-hub` | `wleno` |
|---|---|---|---|
| 예상 라이선스 |  |  |  |
| 최신 버전 |  |  |  |
| 올린 시각 |  |  |  |
| 라이선스 |  |  |  |
| Python 요구 |  |  |  |
| 저장소 링크 |  |  |  |
| 저장소 링크 검증 여부(PyPI 페이지) |  |  |  |
| 소유자 |  |  |  |
| 릴리스 수 |  |  |  |
| 알려진 취약점 |  |  |  |
| 오픈소스인가(근거) |  |  |  |
| 판단과 근거 |  |  |  |

## 2. 없는 이름과 AI가 추천한 이름 (`uv run ex05`)

| 넣은 이름 | 어디서 나온 이름인가 | 예상 | ex05 결과 |
|---|---|---|---|
| `reqeusts` | 오타 |  |  |
|  | AI 추천 |  |  |
|  | AI 추천 |  |  |

- 없는 이름을 확인 없이 설치하려 할 때 생길 수 있는 일(한 문장):

## 3. lock 항목과 PyPI 대조 (`uv run ex06`)

대조한 PyPI 페이지 주소:

| 항목 | `uv.lock`(ex06) | PyPI Release files(Details) | 같은가 |
|---|---|---|---|
| 버전 |  |  |  |
| sdist 파일 이름 |  |  |  |
| sdist hash 앞부분 |  |  |  |
| 첫 wheel 파일 이름 |  |  |  |
| 첫 wheel hash 앞부분 |  |  |  |
| 올린 시각 |  |  |  |

## 4. 내 패키지 빌드 (연습 저장소)

| 확인 | 결과 |
|---|---|
| `pyproject.toml`에 넣은 `description` |  |
| `license` 값(1교시에 고른 라이선스) |  |
| `license-files` 값 |  |
| `uv build`가 만든 파일 이름 두 개 |  |
| `tar -tf`로 찾은 LICENSE 경로 |  |
| `tar -tf`로 찾은 `METADATA` 경로 |  |
| 격리 실행 출력 |  |
| `uv publish --dry-run` 출력에서 확인한 것 |  |

## 5. `authors`가 비어 있는 이유

- `pyproject.toml`의 `authors` 항목:
- `METADATA`의 `Author`나 `Author-email` 줄:
- `--author-from none`을 쓰지 않았다면 패키지와 함께 공개되었을 정보(한 문장):
