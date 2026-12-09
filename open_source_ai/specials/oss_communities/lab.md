# 오픈소스 커뮤니티 특강 실습 — 저장소·모델·패키지를 근거로 판단하라

## 공통 규칙

- 수업 전 준비: Git, VS Code, uv, Ollama가 설치되어 있고 `ollama list`에 `qwen3.5:2b`가 있어야 한다. 실습 중에는 모델을 내려받지 않는다.
- 작업 폴더는 `$HOME\osa-practice\community-special`이다. 교재의 [예제 폴더](examples/README.md) `examples`를 이 아래에 한 번 통째로 복사하고, 그 루트에서 `uv sync`한 뒤 `uv run exNN`으로 실행한다. 1교시에 만드는 연습 저장소 `osa-community-student01`도 같은 작업 폴더에 둔다. 블록을 다른 날에 나눠 하면 그날 마칠 때 아래 정리 2단계로 연습 저장소를 가져가고, 다음 블록을 시작할 때 같은 자리(`$dst\osa-community-student01`)에 다시 둔다. 교재 폴더와 복사한 `examples` 안에서는 `uv init`·`git init`을 하지 않는다.
- 실행하기 전에 무엇이 나올지 한 줄로 예상하고, 실행한 뒤 실제 결과와 비교한다.
- 기록은 연습 저장소의 `notes/`에 남긴다. 1교시는 `community_check.md`와 `issue_draft.md`, 2교시는 `lineage.md`, 3교시는 `package_card.md`다. 양식은 복사한 `examples`에 있다. 교시가 끝날 때마다 commit한다.
- 이 특강은 토큰이 필요 없다. 공개 정보만 읽는다. GitHub·Hugging Face·ollama.com에 로그인하는 확장 문제는 브라우저 InPrivate 창에서 하고, 토큰을 쓰는 TestPyPI 확장은 개인 노트북에서만 한다.
- 실제 오픈소스 프로젝트에 연습 이슈·PR을 열지 않는다. 연습은 내 연습 저장소와 2주차 짝 저장소에서만 한다.
- `git reset --hard`, `git push --force`처럼 기록을 지우는 명령은 이 특강에서도 쓰지 않는다.

```powershell
$src = "<교재 저장소>\open_source_ai\specials\oss_communities\examples"
$dst = "$HOME\osa-practice\community-special"
New-Item -ItemType Directory -Force $dst | Out-Null
if (-not (Test-Path "$dst\examples")) { Copy-Item -Recurse $src "$dst\examples" }
Set-Location "$dst\examples"
$env:PYTHONUTF8=1
uv sync
```

`if (-not (Test-Path …))`는 이미 복사한 폴더에 다시 복사해 `examples\examples`가 생기는 것을 막는다. `$env:PYTHONUTF8=1`은 지금 연 PowerShell 창에만 적용되므로 새 창을 열면 다시 실행한다.

**수업을 마칠 때 공용 PC 정리**(3교시 실습 뒤 5분)

1. 실행 중인 VS Code를 모두 닫는다.
2. 연습 저장소를 가져간 뒤 지운다. 확장에서 내 GitHub에 push했다면 `git status`에 남은 변경이 없고 `git log`가 원격과 같은지 확인한다. push하지 않았다면 `osa-community-student01` 폴더를 통째로 USB나 개인 클라우드에 복사한다. 리셋 도구가 GitHub 인증을 지우므로 push는 이 단계에서 끝낸다. 조교가 준비한 `examples`는 남긴다.

   ```powershell
   Set-Location "$HOME\osa-practice\community-special"
   Remove-Item -Recurse -Force .\osa-community-student01
   ```

3. 파일 탐색기에서 `<교재 저장소>\tools\github-classroom-pc-reset`을 열고 `Preview-Reset.bat`으로 지울 항목을 미리 본다.
4. `GitHub-Classroom-Reset.bat`을 실행하고 확인 질문에 `Y`를 누른다. Git 전역 이름·이메일과 GitHub 인증 흔적이 지워진다. Git Credential Manager의 `credential.helper` 설정은 다음 학생이 로그인할 수 있게 도구가 남겨 두므로 따로 지우지 않는다.
5. Hugging Face나 ollama.com에 로그인했다면 리셋 도구가 다루지 않으므로 직접 로그아웃한다.

   ```powershell
   Set-Location "$HOME\osa-practice\community-special\examples"
   uv run hf auth logout
   ollama signout
   ```

6. InPrivate 창을 모두 닫는다. 로그인 화면이 일반 브라우저 창으로 열려 그 창에서 로그인했다면 그 사이트에서 로그아웃한다. 리셋 도구는 브라우저 쿠키를 지우지 않는다.

리셋 도구는 표준 이름의 SSH 키 파일도 지운다. 개인 노트북에서는 실행하지 않는다. 도구가 정리하는 항목과 한계는 [리셋 도구 안내](../../../tools/github-classroom-pc-reset/README.md#가장-쉬운-사용법)에 있다.

## 1교시 실습 — 내 저장소 커뮤니티 점검과 되돌리기

### 상황

팀 프로젝트를 시작하기 전에 팀장이 "처음 온 사람이 읽고 기여할 수 있는 저장소"를 연습으로 하나 만들어 보자고 한다. 라이선스와 기여 안내가 있어야 하고, 실수로 commit한 비밀 파일이 기록에 남지 않아야 하며, 문제가 생기면 다른 사람이 재현할 수 있는 이슈를 쓸 수 있어야 한다.

이어받는 것: 2주차에서 익힌 Git 명령(init·config·add·commit·remote·push)과 Fork→Issue→PR 흐름. 기억이 흐리면 [2주차 1교시 실습](../../weeks/week02_git_github_license/lab.md#1교시-실습--원격-연결과-충돌-1회-해결)을 먼저 훑는다.

### 준비

```powershell
$dst = "$HOME\osa-practice\community-special"
Set-Location $dst
$env:PYTHONUTF8=1
git --version
uv --version
```

공통 규칙의 복사와 `uv sync`를 마쳤는지 확인한다. 아래 코드 블록은 첫 줄의 `Set-Location`으로 폴더를 옮긴 뒤 실행한다. `uv run exNN`은 `examples`에서, `git` 명령은 연습 저장소에서 실행한다.

### 시간 배분

| 단계 | 시간 | 활동 |
|---|---:|---|
| 저장소 만들기 | 0–6분 | 문제 0: `uv init`, `git init`, 저장소 안 `git config`, `.gitignore`, 첫 commit |
| 점검(전) | 6–8분 | 문제 1: 일곱 항목 예상, `uv run ex01` |
| 커뮤니티 파일 | 8–17분 | 문제 1: LICENSE·CONTRIBUTING·CODE_OF_CONDUCT·SECURITY·이슈 템플릿 추가, `ex01` 다시, 경계 경로 |
| 되돌리기 | 17–25분 | 문제 2: `.env` 실수 commit을 reset, README 잘못 고친 commit을 revert, `git reflog` 기록 |
| 이슈 초안 | 25–30분 | 문제 3: `uv run ex02`, `notes/issue_draft.md`, commit |

### 문제

0. 연습 저장소를 작업 폴더에 만든다. 교재 폴더와 `examples` 안에서는 만들지 않는다. 시작하기 전에 `Test-Path "$dst\osa-community-student01"`이 `False`인지 본다. `True`면 앞 사용자가 남긴 폴더이므로 아래 명령을 실행하지 말고 조교에게 알린다.

   ```powershell
   Set-Location $dst
   uv init --package --python 3.12 --vcs none --author-from none osa-community-student01
   Set-Location "$dst\osa-community-student01"
   git init
   git branch -M main
   git config user.name "student01"
   git config user.email "student01@example.com"
   Set-Content .gitignore ".venv/", "dist/", "__pycache__/"
   New-Item -ItemType Directory -Force notes | Out-Null
   Copy-Item "$dst\examples\community_check_template.md" notes\community_check.md
   git add .
   git commit -m "연습 저장소 시작"
   git log --oneline
   ```

   - `--vcs none`: uv가 Git 저장소를 만들지 않는다. `git init`은 직접 실행한다.
   - `--author-from none`: Git 설정의 이름·이메일을 `pyproject.toml`의 `authors`에 복사하지 않는다. `authors`는 패키지 메타데이터로 공개된다. 3교시 문제 5에서 다시 확인한다.
   - `git branch -M main`: Git for Windows는 새 저장소의 기본 브랜치를 `master`로 만들 수 있다. 2주차처럼 `main`으로 맞춘다.
   - `git config`에 `--global`을 붙이지 않는다. 공용 PC에서는 이 저장소 안에서만 유효한 설정을 쓴다. `student01` 자리에는 강의자가 안내한 수업용 이름을 쓴다.
   - `.gitignore`에는 아직 `.env`가 없다. 문제 2에서 일부러 실수한 뒤 넣는다.

1. 커뮤니티 파일을 점검하고 채운다. 먼저 `notes/community_check.md`에 일곱 항목(README, LICENSE, CONTRIBUTING, CODE_OF_CONDUCT, SECURITY, 이슈 템플릿, PR 템플릿)이 지금 있을지 예상해 적고 점검한다.

   ```powershell
   Set-Location "$dst\examples"
   uv run ex01
   ```

   `폴더>`에 `..\osa-community-student01`을 입력해 결과를 예상과 비교하고 `/bye`로 끝낸다.

   VS Code로 연습 저장소 폴더를 열고 아래 파일을 만든다. PowerShell의 `Out-File`은 인코딩 문제가 생길 수 있으므로 한글이 든 파일은 편집기로 만든다.

   | 파일 | 내용 |
   |---|---|
   | `README.md` | `uv init`이 만든 빈 파일이다. 이 저장소가 무엇인지, 어떻게 실행하는지(`uv run osa-community-student01`)를 두세 줄로 쓴다 |
   | `LICENSE` | [choosealicense.com](https://choosealicense.com/)에서 고른 라이선스 전문. 연도와 이름 칸은 올해 연도와 `student01`로 바꾼다. 고른 이유를 `notes/community_check.md`에 한 줄로 적는다 |
   | `CONTRIBUTING.md` | 이슈를 먼저 연다, PR 하나에 목적 하나, AI 도구로 만든 내용은 PR 본문에 밝히고 제출자가 설명할 수 있어야 한다. 2주차 [CONTRIBUTING 예시](../../weeks/week02_git_github_license/examples/CONTRIBUTING_sample.md)를 줄여 써도 된다 |
   | `CODE_OF_CONDUCT.md` | [Contributor Covenant 3.0](https://www.contributor-covenant.org/version/3/0/code_of_conduct/)을 따른다는 문장과 신고 연락처(`student01@example.com`) |
   | `SECURITY.md` | 보안 문제는 공개 이슈로 올리지 말고 연락처로 알려 달라는 안내 |
   | `.github/ISSUE_TEMPLATE/bug_report.md` | 아래 양식 |

   ```powershell
   Set-Location "$dst\osa-community-student01"
   New-Item -ItemType Directory -Force .github\ISSUE_TEMPLATE | Out-Null
   ```

   ```markdown
   ---
   name: 버그 보고(bug report)
   about: 재현할 수 있는 문제를 알린다
   title: "[버그] "
   ---

   ## 재현 절차

   1.

   ## 기대한 결과

   ## 실제 결과

   (오류 메시지를 그대로 붙인다. 홈 경로·계정·토큰은 가린다.)

   ## 환경

   (`uv run ex02` 출력을 붙인다.)

   ## 확인한 것

   - [ ] 같은 내용의 이슈가 이미 있는지 검색했다.
   - [ ] 최신 버전에서도 같은 문제가 생긴다.
   ```

   저장한 뒤 `ex01`로 다시 점검하고, 점검 전후의 차이를 `notes/community_check.md`에 적은 다음 commit한다.

   ```powershell
   Set-Location "$dst\examples"
   uv run ex01
   ```

   ```powershell
   Set-Location "$dst\osa-community-student01"
   git add .
   git commit -m "커뮤니티 파일 추가"
   ```

   경계 경로도 확인한다. 먼저 `ex01`에 없는 폴더(`..\osa-community-student99`)를 넣고 메시지를 적는다. 다음으로 `CONTRIBUTING.md`를 `docs\`로 옮긴 뒤 `ex01`로 다시 점검해 찾는지 본다. GitHub도 커뮤니티 파일을 루트·`docs/`·`.github/` 세 곳에서 찾는다.

   ```powershell
   Set-Location "$dst\osa-community-student01"
   New-Item -ItemType Directory -Force docs | Out-Null
   git mv CONTRIBUTING.md docs\CONTRIBUTING.md
   ```

   확인한 뒤 루트로 되돌리고, 경계 시도 결과를 적은 `notes/community_check.md`를 commit한다. 마지막 `git status --short`에 아무것도 나오지 않으면 처음 상태다. notes를 고치지 않았다면 commit 줄은 `nothing to commit`으로 끝난다.

   ```powershell
   Set-Location "$dst\osa-community-student01"
   git mv docs\CONTRIBUTING.md CONTRIBUTING.md
   git add notes
   git commit -m "경계 경로 기록"
   git status --short
   ```

2. 실수한 commit을 되돌린다. 되돌리는 방법은 그 commit을 다른 사람과 공유했는지로 고른다.

   **push 전(내 PC에만 있는 commit)**: 가짜 토큰이 든 `.env`를 실수로 commit한다. 실제 토큰은 쓰지 않는다.

   ```powershell
   Set-Location "$dst\osa-community-student01"
   Set-Content .env "HF_TOKEN=<토큰>"
   git add .env
   git commit -m "설정 파일 추가"
   git log --oneline -3
   ```

   다음 명령을 한 줄씩 실행한다. 실행하기 전에 `.env`가 어디에 있을지(commit 안, 스테이징 영역, 작업 폴더) 짝에게 말로 예상하고, 실행한 뒤 `git status --short` 결과를 `notes/community_check.md`의 「2. 되돌리기」 표에 적는다.

   ```powershell
   git reset --soft HEAD~1
   git status --short
   git restore --staged .env
   git status --short
   Add-Content .gitignore ".env"
   git status --short
   git add .gitignore
   git commit -m ".env를 무시 목록에 추가"
   git log --oneline -3
   ```

   `git status --short`의 앞 두 칸은 스테이징 영역과 작업 폴더의 상태다. `??`는 Git이 추적하지 않는 새 파일, `A`는 스테이징된 새 파일, `M`은 고친 파일이다. 표를 적는 동안 ` M notes/community_check.md` 줄이 함께 보이는 것은 정상이다.

   **push 뒤(공유된 commit)**: README를 잘못 고친 commit이 이미 push되어 팀원이 받았다고 가정한다. 공유된 commit을 reset으로 지우면 팀원의 기록과 갈라진다. 그래서 그 commit은 그대로 두고, 바꾼 내용을 반대로 되돌리는 commit을 새로 만든다.

   ```powershell
   Set-Location "$dst\osa-community-student01"
   Add-Content README.md "This line was added by mistake."
   git add README.md
   git commit -m "README 수정"
   git revert HEAD --no-edit
   git log --oneline -5
   git reflog
   ```

   `git log --oneline`과 `git reflog` 출력을 `notes/community_check.md`에 붙인다. reflog에서 reset 줄과 revert 줄을 찾아 각각 무엇을 했는지 한 줄씩 적는다.

3. 다른 사람이 재현할 수 있는 이슈 초안을 쓴다. 1교시에 실제로 겪은 일 하나(명령 오타, 없는 폴더 메시지, `Author identity unknown` 같은 오류)를 골라 이 예제의 관리자에게 알린다고 생각하고 쓴다. 실제로 올리지는 않는다.

   ```powershell
   Set-Location "$dst\examples"
   uv run ex02
   ```

   VS Code로 `notes/issue_draft.md`를 만들어 `bug_report.md`의 절(재현 절차·기대한 결과·실제 결과·환경·확인한 것)을 채우고, 환경 절에 `ex02` 출력을 붙인다. 붙인 뒤 홈 경로·실명·이메일·토큰이 없는지 한 줄씩 확인하고 commit한다.

   ```powershell
   Set-Location "$dst\osa-community-student01"
   git add notes
   git commit -m "1교시 기록"
   ```

완료 조건:

- [ ] `notes/community_check.md`에 `ex01` 점검 전후의 차이와 LICENSE를 고른 이유가 있다.
- [ ] `git log --oneline`에 `.env`가 든 commit이 없고 revert commit이 있다. `git status`에 `.env`가 보이지 않는다.
- [ ] `git reflog`의 reset 줄과 revert 줄이 무엇을 했는지 한 줄씩 적었다.
- [ ] `notes/issue_draft.md`에 재현 절차·기대·실제·환경이 있고 홈 경로·계정·토큰이 없다.

<details>
<summary>힌트</summary>

- `uv init` 뒤에 `Adding osa-community-student01 as member of workspace`가 나왔다면 `examples`나 교재 폴더 안에서 실행한 것이다. 그 폴더의 `pyproject.toml`에 새로 생긴 `[tool.uv.workspace]` 줄과 그 아래 `members = [...]` 줄만 지운다. 이 절은 파일 끝이 아니라 `[tool.uv]` 바로 앞에 들어가므로, 그 뒤의 `exclude-newer = "7 days"`는 남긴다. 복사한 `examples`라면 교재의 `examples\pyproject.toml`을 다시 복사해 덮어도 된다. 그다음 잘못 만든 `osa-community-student01` 폴더를 지우고 `$dst`에서 다시 만든다.
- `git add` 때 나오는 `LF will be replaced by CRLF` 경고는 줄바꿈 변환 안내다. 오류가 아니다.
- commit이 `Author identity unknown`으로 멈추면 저장소 안 `git config user.name`·`user.email`을 빠뜨린 것이다. `--global` 없이 다시 설정한다.
- GitHub에 올릴 저장소라면 `user.email`에 GitHub의 noreply 주소(`ID+USERNAME@users.noreply.github.com` 형식, Settings → Emails에서 확인)를 쓰면 commit에 개인 이메일이 남지 않는다.
- `git mv`가 `No such file or directory`로 실패하면 옮겨 갈 폴더(`docs`)를 먼저 만든다.
- `.gitignore`는 이미 추적 중인 파일에 효과가 없다. 그래서 `.env`를 담은 commit부터 되돌린다. 이미 push했다면 토큰을 발급처에서 먼저 폐기하고 [GitHub 소스 배포 가이드](../../github_distribution.md#이미-추가한-파일-처리하기)를 따른다.
- `Add-Content`는 파일 끝에 줄바꿈이 없으면 마지막 줄에 이어 붙인다. `Get-Content .gitignore`로 `.env`가 따로 한 줄인지 확인한다.
- `git revert`를 `--no-edit` 없이 실행해 Vim 편집기가 열렸다면 `Esc`를 누르고 `:wq`를 입력한 뒤 Enter를 누른다.
- `git reset --hard`는 작업 폴더의 변경까지 지운다. 이미 push한 commit을 reset하면 `git push --force`로 원격 기록을 덮어써야 하고, 그 commit을 받은 팀원의 기록과 갈라진다. 두 명령 모두 이 특강에서 쓰지 않는다.

</details>

### 확장

- 자기 GitHub 계정에 빈 공개 저장소 `osa-community-student01`을 만들고 [2주차 1교시](../../weeks/week02_git_github_license/lab.md#1교시-실습--원격-연결과-충돌-1회-해결)의 순서대로 연결해 push한다. `https://github.com/<계정>/osa-community-student01/community`(Community Standards)의 체크 항목을 `ex01` 결과와 비교한다. 로그인은 InPrivate 창에서 하고, 끝나면 공용 PC 정리를 한다.
- 2주차 짝 저장소에 `bug_report.md` 양식으로 이슈 하나를 올린다. 실제 오픈소스 프로젝트에는 올리지 않는다.
- 2주차 [PR 템플릿 예시](../../weeks/week02_git_github_license/examples/pr_template/.github/PULL_REQUEST_TEMPLATE.md)를 `.github/PULL_REQUEST_TEMPLATE.md`로 더하고 `ex01`의 PR 템플릿 줄이 바뀌는지 본다.
- `git tag -a v0.1.0 -m "첫 연습 릴리스"`로 지금 commit에 버전 이름을 붙이고 `git tag`, `git show v0.1.0 --no-patch`로 확인한다.
- `git commit -s`로 commit하면 메시지 끝에 `Signed-off-by` 줄이 붙는다. [DCO](https://developercertificate.org/)의 (d) 조항을 읽고 이 줄이 무엇을 공개 기록으로 남기는지 적는다.
- 개인 노트북이라면 SSH 키로 GitHub에 연결해 본다. `ssh-keygen -t ed25519 -C "student01@example.com"`으로 키를 만들고 공개키(`.pub`)를 GitHub Settings → SSH and GPG keys에 등록한다. 나머지 절차는 [GitHub SSH 문서](https://docs.github.com/en/authentication/connecting-to-github-with-ssh/generating-a-new-ssh-key-and-adding-it-to-the-ssh-agent)를 따른다. 공용 PC에서는 만들지 않는다. 리셋 도구가 표준 이름의 키 파일을 지우고, GitHub에 등록한 공개키는 직접 지워야 한다.
- README를 웹 페이지로 공개하려면 [웹 프로그래밍 2주차](../../../web_programming/weeks/week02_github_pages/README.md)의 GitHub Pages 절차를 따른다.

## 2교시 실습 — 한 모델의 족보 추적표

### 상황

팀이 로컬 도우미의 생성 모델로 Ollama의 `qwen3.5:2b`를 쓰기로 했다. 팀장은 "누가 만든 모델이고, Hugging Face의 원본·GGUF 재배포본과 어떤 관계이며, 라이선스는 무엇을 근거로 보는지 정리해 달라. 이름만 적지 말고 commit과 digest까지 남겨 달라"고 한다.

이어받는 것: 1교시의 연습 저장소와 `notes/`. Ollama 이름·태그는 [4주차](../../weeks/week04_ollama_local_llm/README.md), 모델 카드 읽기는 [Hugging Face 특강](../huggingface_hub/README.md)에서 다뤘다.

### 준비

```powershell
$dst = "$HOME\osa-practice\community-special"
Set-Location "$dst\examples"
$env:PYTHONUTF8=1
ollama list
if (-not (Test-Path "$dst\osa-community-student01\notes\lineage.md")) { Copy-Item lineage_template.md "$dst\osa-community-student01\notes\lineage.md" }
```

`ollama list`에 `qwen3.5:2b`가 없으면 강의자에게 알린다. 수업 중에는 받지 않는다.

### 시간 배분

| 단계 | 시간 | 활동 |
|---|---:|---|
| 예상 | 0–3분 | `qwen3.5:2b`의 원본 저장소·라이선스·양자화 예상 |
| Ollama 쪽 | 3–8분 | 문제 1: `uv run ex03`, digest·FROM·라이선스 기록 |
| Hub 쪽 | 8–16분 | 문제 2: `uv run ex04`로 원본과 GGUF 재배포본, 족보 표 |
| 게이트·라이선스 | 16–21분 | 문제 3: Llama 원본과 재배포본 비교 |
| 실패 메시지 | 21–24분 | 문제 4: 오타 저장소, 받지 않은 모델 |
| 순위 | 24–30분 | 문제 5: 세 가지 정렬 비교, commit |

### 문제

1. `notes/lineage.md`에 `qwen3.5:2b`의 원본 저장소·라이선스·양자화를 예상해 적은 뒤 Ollama 쪽부터 읽는다.

   ```powershell
   Set-Location "$dst\examples"
   uv run ex03
   ```

   `모델>`에 `qwen3.5:2b`를 입력한다. `digest`·`계열`·`크기`·`양자화`·`FROM`·`라이선스`를 `notes/lineage.md`의 「1. 이 PC의 Ollama 모델」 표에 옮기고, `digest`를 `ollama list`의 ID 열과 견준다.

2. Hugging Face 쪽을 읽는다.

   ```powershell
   Set-Location "$dst\examples"
   uv run ex04
   ```

   `저장소>`에 `Qwen/Qwen3.5-2B`와 `unsloth/Qwen3.5-2B-GGUF`를 차례로 입력한다. `commit`·`라이선스`·`게이트`·`원본 모델`을 「2. 족보 표」에 옮기고, 문제 1의 `qwen3.5:2b` 행도 채운다. 행마다 원본과 이어진다는 근거(출력의 원본 모델 줄, 라이선스 글, 모델 페이지 설명)를 하나씩 적는다. 근거를 찾지 못한 연결은 「확인 못함」으로 둔다. 이름이 비슷하다는 것만으로는 근거가 되지 않는다.

3. 게이트가 있는 원본과 그 재배포본을 비교한다. 같은 `ex04`에 `meta-llama/Llama-3.2-1B-Instruct`와 `bartowski/Llama-3.2-1B-Instruct-GGUF`를 입력해 `게이트`와 `라이선스`를 적는다. 재배포본을 받아 쓸 때 어느 라이선스를 따라야 하는지 한 문장으로 적는다.

4. 실패 메시지를 읽는다. `ex04`에 철자가 틀린 이름(`Qwen/Qwen3.5-2B-Instrcut`)을, `ex03`에 이 PC에 받지 않은 모델 이름(`ollama list`에 없는 것, 예: `llama3.2:1b`)을 넣고 메시지를 옮겨 적는다. Hub가 없는 저장소와 비공개 저장소를 같은 오류로 돌려주는 이유를 한 문장으로 적는다. 두 명령 모두 `/bye`로 끝낸다.

5. 순위를 비교한다. 브라우저에서 [Hugging Face 모델 목록](https://huggingface.co/models)을 열고(로그인 필요 없음) 정렬을 Trending, Most downloads, Most likes로 바꿔 가며 위 3개씩 확인 시점과 함께 적는다. 세 목록이 왜 다른지 한 문장으로 적고 commit한다.

   ```powershell
   Set-Location "$dst\osa-community-student01"
   git add notes
   git commit -m "2교시 기록"
   ```

완료 조건:

- [ ] 족보 표에 원본·GGUF 재배포본·Ollama 세 행이 있고, 행마다 고정 수단(commit 또는 digest)·라이선스·원본과 이어지는 근거가 있다.
- [ ] Llama 원본과 재배포본의 게이트·라이선스를 비교한 문장이 있다.
- [ ] 실패 메시지 두 개와, 없는 저장소와 비공개 저장소를 구별할 수 없는 이유가 있다.
- [ ] 세 정렬의 위 3개, 확인 시점, 순위가 다른 이유가 있다.

<details>
<summary>힌트</summary>

- 태그(`2b`)는 같은 이름으로 다른 파일을 가리키게 바뀔 수 있다. 같은 모델인지는 digest로 확인한다. `ex03`은 digest 앞 `DIGEST_CHARS`자리만 보여 준다.
- `원본 모델: 카드에 없음`이면 모델 페이지의 model tree와 카드 본문을 본다.
- `Qwen/Qwen3.5-2B`처럼 원본 행에도 `원본 모델`(`Qwen/Qwen3.5-2B-Base`)이 나올 수 있다. 같은 조직이 먼저 올린 사전학습본이다. 족보 표에 없는 이름이므로 그 칸에 그대로 옮겨 적는다.
- 라이선스가 `other`면 카드에 적힌 라이선스 이름과 저장소의 LICENSE 파일이 기준이다.
- 게이트가 있는 모델은 카드만 읽힌다. 파일을 받으려면 로그인한 뒤 브라우저에서 조건에 동의해야 한다. 이 실습은 카드와 정보만 읽는다.
- `Hub에서 정보를 받지 못했습니다`가 나오고 둘째 줄이 `오류: HfHubHTTPError`면 실습실 전체가 공인 IP 하나로 요청해 로그인 없는 요청 한도에 걸렸을 수 있다. 몇 분 뒤 다시 한다.
- `ollama pull hf.co/<사용자>/<저장소>`로 Hugging Face의 GGUF를 Ollama로 바로 받을 수 있다. 이름 규칙만 알아 두고 수업 중에는 받지 않는다.

</details>

### 확장

- `ollama show qwen3.5:2b --modelfile`의 `FROM` 줄을 `ex03`의 `FROM`과 비교하고, `ollama show qwen3.5:2b --license`로 라이선스 전문을 읽는다. `--modelfile` 출력의 `FROM` 줄에는 홈 경로가 들어 있으므로 기록할 때 `~`로 가린다.
- 원본 모델 카드에 연결된 논문을 같은 arXiv 번호로 [Hugging Face Papers](https://huggingface.co/papers)와 [arXiv](https://arxiv.org/)에서 열어 비교한다. arXiv에는 동료심사를 거치지 않은 논문도 올라온다.
- [Kaggle Models](https://www.kaggle.com/models)와 [ModelScope](https://modelscope.ai/)에서 같은 계열 모델을 찾아 식별자 형식을 [커뮤니티 지도](community_map.md)와 비교한다. 계정 없이 둘러보기만 한다.

## 3교시 실습 — 패키지 판단 카드와 내 패키지 빌드

### 상황

팀원이 AI 코딩 도우미가 추천한 패키지를 바로 설치하려 한다. 팀장은 "설치하기 전에 PyPI에서 누가 올렸는지, 라이선스는 무엇인지, lock에 적힌 파일이 PyPI의 파일과 같은지 카드로 정리하자. 우리 저장소도 패키지로 묶을 수 있는지 보되, 실제로 올리지는 말자"고 한다.

이어받는 것: 1교시에 고른 LICENSE와 연습 저장소, [3주차](../../weeks/week03_reproducible_python/README.md)의 `uv add`·`uv.lock`.

### 준비

```powershell
$dst = "$HOME\osa-practice\community-special"
Set-Location "$dst\examples"
$env:PYTHONUTF8=1
if (-not (Test-Path "$dst\osa-community-student01\notes\package_card.md")) { Copy-Item package_card_template.md "$dst\osa-community-student01\notes\package_card.md" }
```

### 시간 배분

| 단계 | 시간 | 활동 |
|---|---:|---|
| 예상 | 0–2분 | 세 패키지의 라이선스와 소유자 예상 |
| 판단 카드 | 2–10분 | 문제 1: `uv run ex05`로 세 패키지, PyPI 페이지와 대조 |
| 없는 이름 | 10–12분 | 문제 2: `reqeusts`, AI가 추천한 이름 확인 |
| lock과 hash | 12–16분 | 문제 3: `uv run ex06`, PyPI Release files의 SHA-256과 대조 |
| 빌드 | 16–26분 | 문제 4: `pyproject.toml`, `uv build`, `tar -tf`, 격리 실행, dry-run, 글롭 실패 |
| 메타데이터·기록 | 26–30분 | 문제 5: `authors` 확인, commit |

### 문제

1. `ollama`, `huggingface-hub`, `wleno` 세 패키지의 라이선스와 소유자를 예상해 `notes/package_card.md`에 적고 판단 카드를 만든다.

   ```powershell
   Set-Location "$dst\examples"
   uv run ex05
   ```

   `패키지>`에 세 이름을 차례로 입력해 카드에 옮긴다. 브라우저에서 `https://pypi.org/project/<이름>/`을 열어 PyPI가 검증했다고 표시한 정보와 작성자가 적은 정보를 구분해 적는다. 라이선스는 [SPDX 목록](https://spdx.org/licenses/)에서 OSI 승인 여부를 찾고, 「PyPI에 있다」와 「오픈소스다」가 같은 말인지 세 패키지로 판단한다.

2. 없는 이름을 확인한다. `ex05`에 `reqeusts`를 입력하고 메시지를 적는다. AI 도우미가 추천한 패키지 이름이 있으면 설치하기 전에 같은 방법으로 먼저 확인한다. 없는 이름이 왜 위험할 수 있는지 한 문장으로 적는다.

3. lock 항목을 PyPI 파일과 대조한다.

   ```powershell
   Set-Location "$dst\examples"
   uv run ex06
   ```

   `패키지>`에 `huggingface-hub`를 입력해 `버전`, `sdist`와 `첫 wheel`의 파일 이름·hash 앞부분·올린 시각을 「3. lock 항목과 PyPI 대조」 표에 적는다. 브라우저에서 `https://pypi.org/project/huggingface-hub/<버전>/#files`를 열면 Release files 탭이 나온다. 같은 파일 행의 Details를 눌러 SHA-256 앞부분을 대조한다. `Huggingface_Hub`처럼 대소문자와 구분자를 바꾼 이름과, lock에 없는 이름도 넣어 본다.

4. 연습 저장소를 패키지로 묶는다. VS Code로 연습 저장소의 `pyproject.toml`을 열어 `[project]`의 `description`을 고치고 두 줄을 더한다.

   ```toml
   description = "오픈소스 커뮤니티 특강 연습 패키지"
   license = "MIT"
   license-files = ["LICENSE"]
   ```

   `license`에는 1교시에 고른 라이선스의 SPDX 식별자를 쓴다. MIT가 아니면 [SPDX 목록](https://spdx.org/licenses/)에서 찾는다. 빌드하고 wheel 안을 본다.

   ```powershell
   Set-Location "$dst\osa-community-student01"
   uv build
   Get-ChildItem dist
   tar -tf dist\<wheel 파일 이름>
   ```

   `<wheel 파일 이름>`은 `Get-ChildItem dist`에 보이는 `.whl` 파일 이름으로 바꾼다. 목록에서 라이선스 파일과 `METADATA`의 경로를 찾아 `notes/package_card.md`에 적는다. 이어서 이 wheel 하나만 설치한 임시 환경에서 명령을 실행하고, 올리기 직전 검사를 한다.

   ```powershell
   uv run --python 3.12 --isolated --no-project --with dist\<wheel 파일 이름> osa-community-student01
   uv publish --dry-run --trusted-publishing never --publish-url https://test.pypi.org/legacy/
   ```

   `main()`이 출력하는 한 줄이 나오면 격리 실행이 된 것이다. `uv publish --dry-run`은 `dist\`의 파일을 검사만 하고 올리지 않는다. 실제 PyPI에는 연습 패키지를 올리지 않는다.

   실패 경로: 파일 이름 대신 글롭을 넣어 본다.

   ```powershell
   uv run --python 3.12 --isolated --no-project --with dist\*.whl osa-community-student01
   ```

   오류 메시지를 적는다. PowerShell은 `uv` 같은 외부 프로그램에 넘기는 `dist\*.whl`을 펼치지 않으므로 wheel 파일 이름을 그대로 쓴다.

5. 메타데이터에 무엇이 공개되는지 확인한다.

   ```powershell
   Set-Location "$dst\osa-community-student01"
   Get-Content pyproject.toml
   tar -xOf dist\<wheel 파일 이름> <METADATA 경로>
   uv help init | Select-String "author-from" -Context 0,10
   ```

   `<METADATA 경로>`는 문제 4의 `tar -tf` 목록에서 찾은 경로다. `pyproject.toml`에 `authors`가 없는 이유와 METADATA에 이름·이메일 줄이 있는지를 적는다. `--author-from`의 설명을 읽고, 이 옵션 없이 공용 PC에서 `uv init`을 했다면 무엇이 공개될 수 있었는지 한 문장으로 적는다. 끝나면 commit한다.

   ```powershell
   Set-Location "$dst\osa-community-student01"
   git status --short
   git add pyproject.toml notes
   git commit -m "3교시 기록"
   ```

완료 조건:

- [ ] `notes/package_card.md`에 세 패키지의 카드, 「PyPI에 있다」와 「오픈소스다」를 구분한 판단, `reqeusts` 메시지가 있다.
- [ ] `ex06`의 sdist·wheel hash 앞부분과 PyPI Release files(Details)의 SHA-256을 대조했다.
- [ ] wheel 목록에서 라이선스 파일과 METADATA를 찾았고, 격리 실행과 `uv publish --dry-run`을 마쳤다.
- [ ] `authors`가 비어 있는 이유를 적었고, `git status`에 `dist/`가 보이지 않는다.

<details>
<summary>힌트</summary>

- `uv build`가 `did not match any files`로 끝나는 오류를 내면 `license-files`에 적은 이름의 파일이 없는 것이다. LICENSE 파일의 실제 이름(`LICENSE.txt`, `LICENSE.md` 등)에 맞춰 고친다.
- wheel 파일 이름을 직접 치기 어려우면 `$whl = (Get-ChildItem dist\*.whl).Name`으로 이름을 변수에 담고 `dist\$whl`로 쓴다. `Get-ChildItem`은 PowerShell 명령이라 `*`를 스스로 펼친다.
- `uv publish`는 파일을 지정하지 않으면 `dist\`의 배포 파일을 스스로 찾으므로 파일 이름이 필요 없다.
- `--isolated --no-project`는 현재 폴더의 프로젝트와 기존 환경을 쓰지 않고 임시 환경을 만든다. `--python 3.12`를 빼면 이 PC에 있는 다른 Python 버전을 쓸 수 있다.
- `릴리스 수: 확인 불가`는 PyPI JSON API가 그 키를 주지 않았다는 뜻이다. 프로젝트 페이지의 Release history에서 직접 센다.
- PyPI가 검증했다고 표시한 링크는 올릴 때 한 번 검증된 것이다. 링크된 저장소의 별 수 같은 통계는 PyPI가 검증하지 않는다. 다운로드 수는 PyPI 문서가 「널리 쓰인다는 뜻이지만 그 자체로 품질 신호는 아니다」라고 설명하는 값이다. PyPI 프로젝트 페이지에는 나오지 않는다.
- 아무도 쓰지 않은 이름은 누구든 먼저 등록할 수 있다. PyPI 문서는 LLM이 알려 준 패키지 이름을 반드시 확인하라고 권한다.

</details>

### 확장

- 과목 패키지 `wleno`를 올리는 [publish-wleno.yml](../../../.github/workflows/publish-wleno.yml)을 읽는다. `id-token: write`와 `uv publish --trusted-publishing always`를 찾고, 이 저장소 어디에도 PyPI 토큰이 없는데 어떻게 올라가는지 [Trusted Publishers 문서](https://docs.pypi.org/trusted-publishers/)로 설명한다.
- 새 릴리스를 며칠 기다렸다 받는 설정의 효과를 본다. 예제 `pyproject.toml`에는 이미 `exclude-newer = "7 days"`가 있다. `--upgrade`로 lock의 고정을 풀고, 7일 유예를 지킨 해석과 유예를 끈 해석을 비교한다. `--dry-run`이므로 `uv.lock`은 바뀌지 않는다.

  ```powershell
  Set-Location "$dst\examples"
  uv lock --dry-run --upgrade                          # 7일 유예를 지킨 최신
  uv lock --dry-run --upgrade --exclude-newer "0 days" # 유예를 끈 최신
  ```

  두 번째 명령에만 `Update 이름 v이전 -> v새것`으로 나오는 패키지가 7일 유예 때문에 빠진 최근 릴리스다. 하나를 골라 `ex05`의 `최신 버전`·`올린 시각`과 비교하고 확인 시점과 함께 적는다. `Update` 줄이 없으면 최근 7일 안에 새 릴리스가 없었다는 뜻이므로 그 사실을 확인 시점과 함께 적는다.
- 개인 노트북이라면 [TestPyPI](https://test.pypi.org/)로 올리고 받는 과정을 끝까지 해 본다. TestPyPI는 PyPI와 계정이 따로인 연습용 인스턴스이고 주기적으로 정리된다. 2FA를 켠 계정에서 API 토큰을 만들고, 토큰은 파일에 저장하지 않고 그 PowerShell 창의 환경 변수에만 둔다. 패키지 이름은 다른 사람과 겹치지 않게 `osa-community-<계정>`처럼 정해 `uv init`부터 다시 만든다. 올린 뒤에는 환경 변수를 지우고 TestPyPI 웹에서 토큰을 폐기한다. 받아 보는 방법은 [TestPyPI 안내](https://packaging.python.org/en/latest/guides/using-testpypi/)를 따르고, PyPI 인덱스와 섞어 받지 않는다. 아래 `Read-Host -MaskInput`은 PowerShell 7에서 쓴다.

  ```powershell
  $env:UV_PUBLISH_TOKEN = Read-Host -MaskInput "TestPyPI token"
  uv publish --publish-url https://test.pypi.org/legacy/
  Remove-Item Env:UV_PUBLISH_TOKEN
  ```

## 제출 체크

- `notes/community_check.md`: `ex01` 점검 전후, LICENSE를 고른 이유, 되돌리기 관찰 표, `git log --oneline`·`git reflog` 출력
- `notes/issue_draft.md`: 재현 절차·기대·실제·가린 환경 정보
- `notes/lineage.md`: 족보 표, 게이트·라이선스 비교, 실패 메시지 두 개, 순위 비교와 확인 시점
- `notes/package_card.md`: 판단 카드 세 장, `reqeusts` 메시지, hash 대조, wheel 목록, `authors` 확인
- 연습 저장소: `git log --oneline`에 revert commit과 교시별 기록 commit이 있고, `git status`에 `.env`·`.venv/`·`dist/`가 보이지 않는다
- 공용 PC: [공통 규칙](#공통-규칙)의 정리 여섯 단계를 마쳤다
