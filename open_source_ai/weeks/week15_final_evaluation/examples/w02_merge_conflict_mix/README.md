[문제은행 목록](../README.md) · [15주차 안내](../../README.md)

# w02_merge_conflict_mix — 같은 줄 충돌을 규칙대로 섞어 merge commit 만들기

출처: [2주차 실습](../../../week02_git_github_license/lab.md#1교시-실습--원격-연결과-충돌-1회-해결) · 권장 8분 · 영역 A 개발 환경·Git·재현

2주차 1교시의 같은 줄 충돌을 스크립트로 다시 만들고, 이번에는 두 쪽 값을 줄마다 골라 섞어서 해결한다. 해결한 연습 저장소는 번들 파일로 남겨 commit한다.

## 시작 파일

| 파일 | 지금 상태 |
|---|---|
| `make_conflict.ps1` | 이 폴더 안 `work/`에 연습 저장소를 만든다. `settings.env`를 main과 `feature/model`에서 같은 두 줄을 다르게 고쳐 commit한 뒤 `git merge feature/model`에서 충돌로 멈춘다. 고치지 않는다 |
| `export_evidence.ps1` | merge commit을 만든 뒤 실행한다. `work/` 저장소의 모든 branch를 `evidence/merge.bundle`로, 그래프를 `evidence/graph.txt`로 저장한다. 고치지 않는다 |
| `.gitignore` | `work/`를 막아 연습 저장소가 바깥 저장소에 들어가지 않게 한다 |

## 할 일

1. 이 폴더에서 `powershell -ExecutionPolicy Bypass -File .\make_conflict.ps1`을 실행한다. PowerShell 7이면 `powershell` 대신 `pwsh`를 써도 된다. 끝에 `CONFLICT` 줄과 충돌 표시가 든 `settings.env`가 보인다.
2. `work/settings.env`를 연다. 충돌 표시 세 줄(`<<<<<<<`, `=======`, `>>>>>>>`)을 지우고, 충돌한 두 키를 값 표의 「고를 쪽」대로 main 쪽(`HEAD`) 줄 또는 branch 쪽 줄에서 하나씩 남긴다. 키마다 한 줄만 남기고 충돌 밖의 줄은 손대지 않는다.
3. `work/`로 들어가 `git add settings.env` 다음 `git commit -m "Merge branch 'feature/model'"`로 merge commit을 만든다.
4. 이 폴더로 돌아와 `powershell -ExecutionPolicy Bypass -File .\export_evidence.ps1`을 실행한다.
5. `evidence/merge.bundle`과 `evidence/graph.txt`를 commit한다. `work/`는 commit하지 않는다.

## 확인할 것

- [ ] `work/`에서 `git log --graph --oneline --all`을 보면 `feature/model` 갈래와 부모가 둘인 merge commit이 있고 `main`이 그 commit을 가리킨다. 첫 부모는 main의 `Use large model with long timeout` commit, 둘째 부모는 `feature/model` 끝 commit이다.
- [ ] merge 뒤 main의 `settings.env`가 충돌 표시 없이 다음 네 줄이다: `OLLAMA_HOST=http://localhost:11434`, `OLLAMA_MODEL=qwen3.5:2b`, `OLLAMA_TIMEOUT=300`, `HF_TOKEN=`.
- [ ] `feature/model`의 `settings.env`는 스크립트가 만든 그대로다(`OLLAMA_MODEL=qwen3.5:2b`, `OLLAMA_TIMEOUT=60`). branch 쪽에서 merge하지 않았다.
- [ ] `evidence/merge.bundle`과 `evidence/graph.txt`가 있다. `git clone evidence/merge.bundle`로 받은 저장소에서도 위 세 줄이 그대로 보인다.

## 힌트

- 실행 정책 오류가 나면 위 명령처럼 `-ExecutionPolicy Bypass`를 붙인다.
- 처음부터 다시 하려면 이 폴더에서 `Remove-Item -Recurse -Force work`로 `work/`를 지우고 스크립트를 다시 실행한다. merge 도중이면 `work/`에서 `git merge --abort`로 merge 전으로 돌아갈 수도 있다.
- VS Code의 「Accept Current Change」와 「Accept Incoming Change」는 충돌한 두 줄을 한쪽 값으로 한꺼번에 고른다. 이 문제는 줄마다 고를 쪽이 다르다.
- `git commit`에서 `-m`을 빼면 편집기가 열린다. 메시지를 저장하고 편집기를 닫으면 commit이 끝난다.

## 이 문제의 값

| 값 | 이 문제에서 |
|---|---|
| branch 이름 | `feature/model` |
| 처음(main 첫 commit) 값 | `OLLAMA_MODEL=qwen3:8b` · `OLLAMA_TIMEOUT=180` |
| main 쪽 값 | `OLLAMA_MODEL=qwen3:14b` · `OLLAMA_TIMEOUT=300` |
| branch 쪽 값 | `OLLAMA_MODEL=qwen3.5:2b` · `OLLAMA_TIMEOUT=60` |
| 고를 쪽 | `OLLAMA_MODEL`은 branch(`feature/model`) 쪽, `OLLAMA_TIMEOUT`은 main 쪽 |

시험에서는 같은 문제를 이 표의 값만 바꿔서 낸다. 표에는 숫자·이름과 함께 경계·순서·계산식 같은 규칙 칸이 있고 이 칸도 바뀐다. 문장 구조·할 일·확인하는 방법은 그대로다.

## 받기와 실행

- 교재 저장소를 `git pull`로 최신본으로 받은 뒤 이 폴더를 통째로(이 `README.md` 포함) 자기 연습 저장소에 복사한다(예: `osa-week15/practice/w02_merge_conflict_mix/`).
- 복사한 폴더 안에서 실행한다. 명령: `powershell -ExecutionPolicy Bypass -File .\make_conflict.ps1`
- Windows PowerShell 5.1 또는 PowerShell 7에서 실행한다.
- Git이 필요하다.
- `NOTES.md`의 세 칸(바꾼 곳, 확인한 방법과 결과, 못 끝냈다면 증상·관찰·시도)을 채운다. 시험에서도 슬롯마다 같은 칸을 쓴다.
- 해답은 공개하지 않는다. 위 "확인할 것"이 모두 맞으면 된 것이다.
