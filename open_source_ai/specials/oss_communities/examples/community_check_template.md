# 커뮤니티 점검표 — 오픈소스 커뮤니티 특강 1교시

> 작성자: student01 · 연습 저장소: `osa-community-student01` · 확인 시점:
> 실행하기 전에 예상 칸을 먼저 채운다. 결과 칸에는 출력에 나온 그대로 적는다. 진짜 토큰, 이메일, 홈 경로는 적지 않는다.

## 0. 연습 저장소 만들기

| 확인 | 결과 |
|---|---|
| 저장소 위치(`$HOME\osa-practice\community-special\` 아래) |  |
| 저장소 안 `git config user.name` |  |
| 저장소 안 `git config user.email` |  |
| `.gitignore`에 넣은 항목 |  |
| 첫 커밋(`git log --oneline` 한 줄) |  |
| `pyproject.toml`의 `authors` 항목 |  |

## 1. 커뮤니티 파일 점검 (`uv run ex01`)

| 항목 | 예상(추가 전) | ex01 결과(추가 전) | 추가한 파일 경로 | ex01 결과(추가 후) |
|---|---|---|---|---|
| README |  |  |  |  |
| LICENSE |  |  |  |  |
| CONTRIBUTING |  |  |  |  |
| CODE_OF_CONDUCT |  |  |  |  |
| SECURITY |  |  |  |  |
| 이슈 템플릿 |  |  |  |  |
| PR 템플릿 |  |  |  |  |
| LICENSE 첫 줄 |  |  |  |  |
| pyproject license |  |  |  |  |

- 고른 라이선스(choosealicense.com):
- 고른 이유 한 줄:

| 경계 시도 | 예상 | ex01 결과 |
|---|---|---|
| 없는 폴더 이름을 `폴더>`에 넣기 |  |  |
| CONTRIBUTING을 `docs/`에 두고 다시 점검 |  |  |

## 2. 되돌리기

`.env`에는 `HF_TOKEN=<토큰>`처럼 자리표시자만 쓴다. 진짜 토큰을 넣지 않는다.

push 전(내 PC에만 있는 기록):

| 단계 | 명령 | `git status`나 `git log --oneline`에서 확인한 상태 |
|---|---|---|
| `.env`를 실수로 커밋 |  |  |
| 커밋 되돌리기 | `git reset --soft HEAD~1` |  |
| 스테이징 풀기 | `git restore --staged .env` |  |
| `.gitignore`에 추가하고 다시 커밋 |  |  |

push 뒤(공유된 기록이라고 가정):

| 단계 | 명령 | `git log --oneline`에서 확인한 상태 |
|---|---|---|
| README를 잘못 고친 커밋 |  |  |
| 되돌리는 커밋 만들기 | `git revert HEAD --no-edit` |  |

`git log --oneline` 위 다섯 줄:

```text

```

`git reflog` 위 다섯 줄:

```text

```

- reset과 revert를 고르는 기준(한 문장):
- 이번 실습에서 `--hard`와 `--force`를 쓰지 않는 이유(한 문장):

## 3. 이슈 초안 (`notes/issue_draft.md`, `uv run ex02`)

| 확인 | 예/아니요 |
|---|---|
| 같은 내용의 이슈가 있는지 먼저 찾았다 |  |
| 제목만 읽어도 무엇이 문제인지 알 수 있다 |  |
| 재현 절차를 번호로 적었다 |  |
| 기대한 결과와 실제 결과를 나눠 적었다 |  |
| `ex02` 환경 정보를 붙였다 |  |
| 홈 경로, 계정 이름, 이메일, 토큰이 들어 있지 않다 |  |

- `ex02` 출력에서 가린 것(직접 지운 것 포함):
