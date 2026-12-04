# 제출 안내: 모델 올리기·모델 카드·하네스 올리기

기말과제는 모델을 Hugging Face나 Ollama(ollama.com)에 올려 교수자가 내려받게 하고, 하네스(`answer(question)`을 가진 코드)는 GitHub 저장소로 낸다. 제출 방식의 정본은 14주차 [과제 안내](../../../weeks/week14_chatbot_project/assignment_brief.md#제출물)이고, 마감과 허용 모델 크기는 강좌 공지를 따른다. 이 문서는 기준 PC(Windows 11, Ollama 0.40.21)에서 2026-12-04에 실제로 올리고 내려받아 다시 잰 순서다. 웹 화면의 버튼 이름은 사이트가 바뀌면 달라질 수 있다.

순서는 낼 모델 고르기 → 모델 카드 쓰기 → 모델 올리기(Hugging Face나 Ollama 가운데 하나) → 내려받아 다시 재기 → 하네스를 GitHub에 올리기 → 제출할 값 모으기다.

## 1. 낼 모델과 대조 값

낼 모델을 만든 `uv run ex02`의 '기록할 값'에서 GGUF 파일(`outputs/<이름>/<이름>.gguf`)과 GGUF sha256을 찾는다. 올린 모델이 그 파일과 같은지는 GGUF sha256으로 대조한다.

Ollama ID(`ollama list`의 ID)는 대조 값으로 쓰지 않는다. 기준 PC에서 같은 모델이 이 PC에 등록할 때는 `3fb7e8fa6193`, ollama.com에 올렸다 받은 뒤에는 `025a85c1845e`, Hugging Face에서 받은 뒤에는 `88fd92563233`이었다. 파일 sha256은 세 경우 모두 같았다.

## 2. 모델 카드 쓰기

모델 카드는 모델이 무엇이고 어떻게 만들었고 얼마나 잘하는지 적은 설명서다. [양식](model_card_template.md)을 `outputs/<이름>/README.md`로 복사해 `<…>` 칸을 채운다.

| 칸 | 가져올 곳 |
|---|---|
| GGUF 파일 이름과 sha256, 학습 예시 수, 설정, 하네스 sha256 | `ex02`의 '기록할 값' |
| 평가 | `QUESTION_SET = "public"`으로 잰 `ex03`의 '비교 표'와 실행 시각·Ollama 버전 |
| 학습 데이터 | 학습 문항을 모은 방법, 범주별 문항 수, 묻는 참고 문서. AI 도구로 만든 문항이면 그렇게 적는다 |
| 한계 | `ex03`의 '실패 종류 표'에서 많이 잃은 종류 |

맨 위 `---` 두 줄 사이는 Hugging Face가 읽는 정보(라이선스, 언어, 기본 모델, 태그)다. ollama.com에 붙일 때는 이 부분을 빼고 그 아래만 붙인다. 카드에는 토큰, 개인 정보, 비공개 평가 문항을 넣지 않는다. 라이선스는 기본 모델 `Qwen/Qwen2.5-0.5B-Instruct`의 Apache-2.0을 따른다.

## 3-A. Hugging Face에 올리기

웹 화면만으로 올린다.

1. huggingface.co에 로그인하고 <https://huggingface.co/new>에서 모델 저장소를 만든다. Model name을 적고 License에서 `apache-2.0`을 고른 뒤 Public이나 Private를 골라 Create Model을 누른다.
2. 저장소의 Files and versions에서 파일 올리기 화면(`https://huggingface.co/<사용자>/<저장소>/upload/main`)을 열고, `<이름>.gguf`와 카드 `README.md` 두 파일을 넣은 뒤 Commit changes to main을 누른다. 994MB 파일이 기준 PC에서 몇 분 걸렸다.
3. 모델 페이지에 카드가 보이는지, 태그에 GGUF가 붙는지, 오른쪽 Use this model → Ollama에 `ollama pull hf.co/<사용자>/<저장소>`가 나오는지 본다.

내려받을 이름은 `hf.co/<사용자>/<저장소>`다. 저장소에는 GGUF 파일을 하나만 둔다.

비공개(Private) 저장소는 Ollama로 받지 못했다. `ollama pull hf.co/…`는 `realm host "huggingface.co" does not match original host "hf.co"`, `ollama pull huggingface.co/…`는 `401: {"error":"Invalid username or password."}`로 끝났다. 비공개로 올려 두었다가 확인하기 전에 저장소의 Settings → Model visibility에서 Public으로 바꾼다. 제출한 저장소는 교수자가 받을 수 있게 공개로 둔다.

## 3-B. Ollama(ollama.com)에 올리기

1. ollama.com 계정을 만들고 터미널에서 `ollama signin`으로 로그인한다. 이미 로그인했으면 `You are already signed in as user '<사용자>'`가 나온다.
2. 학습한 모델에 계정 이름을 붙이고 올린다.

```powershell
ollama cp wku-lora-03 <사용자>/<모델 이름>
ollama push <사용자>/<모델 이름>
```

끝에 `You can find your model at:`과 모델 페이지 주소가 나온다. 994MB 모델이 기준 PC에서 4분 15초 걸렸다. 내려받을 이름은 `<사용자>/<모델 이름>`이다.

3. 모델 카드는 웹에서 붙인다. 로그인한 상태로 모델 페이지를 열고 Readme 옆 Edit를 눌러 Write 칸에 카드(맨 위 `---` 부분을 뺀 것)를 붙이고 Preview로 본 뒤 Save changes를 누른다. 페이지 위쪽의 "No model summary" 옆 Edit에는 한 줄 요약을 적는다.

무료 계정의 모델은 공개로만 올라간다(Model settings에 "This model is currently public. Upgrade to create private models"가 나온다). 지울 때는 모델 페이지의 톱니(Model settings) → Remove model을 누른다. 터미널의 `ollama rm`은 이 PC의 사본만 지운다.

## 4. 내려받아 다시 재기

올린 이름으로 받아 같은 점수가 나오는지 본다. 교수자도 같은 방법으로 받는다.

```powershell
ollama pull <내려받을 이름>
ollama show --modelfile <내려받을 이름>
```

`FROM` 줄 끝의 `sha256-…`가 GGUF sha256과 같아야 한다. 같은 파일이 이 PC에 이미 있으면 `pull`이 몇 초 만에 끝나지만 이름과 파일 대조는 그대로 된다.

그다음 하네스 `src/student_bot/__init__.py`의 `MODEL`을 내려받을 이름으로 바꾸고, `src/ex03_evaluate/__init__.py`의 `COMPARE_WITH`에 학습한 이름(예: `"wku-lora-03"`)을 넣고 `QUESTION_SET = "public"`으로 `uv run ex03`을 실행한다. 두 모델의 줄이 같은 점수여야 한다. 기준 PC에서는 학습한 이름, ollama.com에서 받은 이름, Hugging Face에서 받은 이름이 모두 같은 점수였다. Hugging Face에서 받은 모델은 `ollama show`의 `template source`가 `go_template`(이 PC에서 등록한 모델은 `gguf_chat_template`)로 달랐지만 점수는 같았다. 다르게 나오면 제출하기 전에 원인을 찾는다.

`MODEL`이 `hf.co/…`처럼 내려받을 이름이면 `uv run ex02`는 이름 형식 안내를 내고 시작하지 않는다. 제출 뒤에 다시 학습하려면 `MODEL`을 새 이름(예: `"wku-lora-04"`)으로 바꾼다.

## 5. 하네스를 GitHub에 올리기

`examples/` 폴더를 복사해 쓰던 내 프로젝트 폴더에서, `MODEL`이 내려받을 이름인 상태로 올린다. GitHub에서 빈 저장소를 만든 뒤 다음을 실행한다.

```powershell
git init -b main
git add .
git status --short
git commit -m "기말 챗봇 하네스"
git remote add origin https://github.com/<사용자>/<저장소>.git
git push -u origin main
git rev-parse HEAD
```

`git status --short`에 `.venv/`, `models/`, `outputs/`, `tools/`가 없어야 한다. 이 폴더의 `.gitignore`가 막는다. `ex03`을 기록한 `*.log` 파일은 올라가며, 공개 평가 기록으로 함께 낸다. 마지막 줄이 제출할 commit ID다.

`gh repo create`로 저장소를 만들 때 `gh`가 SSH 방식으로 설정되어 있고 SSH 키가 없으면 push가 "Please make sure you have the correct access rights"로 실패했다. 위처럼 `https://` 주소를 쓰면 된다. 저장소는 교수자가 받을 수 있게 공개로 두거나 교수자 계정을 협업자로 초대한다. 어느 쪽인지는 강좌 공지를 따른다.

교수자처럼 받아 보려면 다른 폴더에서 저장소를 받아 그 commit으로 설치하고 잰다.

```powershell
git clone https://github.com/<사용자>/<저장소>.git check
cd check
git checkout <commit ID>
uv sync --locked
uv run ex03
```

기준 PC에서 `uv sync --locked`는 uv 캐시가 있어 57초 걸렸고, 받은 하네스가 내려받을 이름의 모델로 같은 점수를 냈다.

## 6. 제출할 값

| 값 | 찾는 곳 |
|---|---|
| GitHub 저장소 URL과 commit ID | 5절의 `git rev-parse HEAD` |
| 내려받을 이름 | `hf.co/<사용자>/<저장소>` 또는 `<사용자>/<모델 이름>` |
| GGUF sha256 | `ex02`의 '기록할 값'. 4절의 `ollama show --modelfile`로 확인한 값 |
| Hugging Face의 revision | 올린 저장소의 최근 commit(Hugging Face를 쓴 경우) |

마감 뒤에는 올린 모델과 저장소를 바꾸지 않는다. 교수자는 받은 파일의 sha256과 commit ID가 제출한 값과 같은지 확인하고 잰다.

## 막히는 곳

| 증상 | 확인할 것 |
|---|---|
| `Error: pull model manifest: realm host "huggingface.co" does not match original host "hf.co"` | Hugging Face 저장소가 비공개다. Public으로 바꾼다 |
| `Error: pull model manifest: 401: {"error":"Invalid username or password."}` | 같은 원인이다(`huggingface.co/` 이름으로 받을 때) |
| `ex02`가 `[5/5] Ollama 등록`에서 `실패한 명령: ollama create …`와 `Error: upgrade in progress...`로 멈춤 | Ollama가 업데이트 중이었다. 업데이트가 끝나면 학습을 다시 하지 않고 `outputs/<이름>` 폴더에서 `ollama create <이름> -f Modelfile`로 등록만 한다 |
| `git push`가 "Please make sure you have the correct access rights"로 실패 | SSH 주소로 연결되어 있다. `git remote set-url origin https://github.com/<사용자>/<저장소>.git` 뒤 다시 push한다 |
| `ollama pull` 뒤 점수가 학습한 이름과 다름 | `ollama show --modelfile`의 sha256이 GGUF sha256과 같은지, 하네스의 `MODEL`과 `COMPARE_WITH`에 쓴 이름이 맞는지 본다 |
