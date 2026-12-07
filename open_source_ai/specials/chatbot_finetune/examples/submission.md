# 제출 안내: 모델 올리기·모델 카드·저장소 올리기

챗봇 과제는 모델을 Hugging Face나 Ollama(ollama.com)에 올려 교수자가 내려받게 하고, 과제 틀로 만든 자기 저장소(고친 학습 문항과 `MODEL` 줄)는 GitHub로 낸다. `runs/`의 run 기록은 저장소에 올리지 않고 보고서에 정리해 낸다. 제출 방식의 정본은 14주차 과제 안내의 [제출물](https://github.com/gbox3d/teaching_repo/blob/main/open_source_ai/weeks/week14_chatbot_project/assignment_brief.md#제출물)이고, 마감은 강좌 공지를 따른다. 올리기와 내려받기는 기준 PC(Windows 11, Ollama 0.40.21)에서 2026-12-04에 실제로 해 본 순서다. 웹 화면의 버튼 이름은 사이트가 바뀌면 달라질 수 있다.

순서는 낼 run 고르기 → 모델 카드 준비 → 모델 올리기(Hugging Face나 Ollama 가운데 하나) → 내려받아 `uv run verify`로 확인 → 저장소를 GitHub에 올리기 → 제출할 값 모으기다.

## 1. 낼 run과 대조 값

낼 run은 실험 표(`runs/README.md`)에서 고른다. 검증 문항(valid)과 공개 20문항(public)의 점수를 함께 보고, 한 세트에서만 높은 run보다 두 세트에서 고르게 높은 run을 고른다. 최종 점수는 같은 형식의 비공개 문항으로 잰다([평가 방법](evaluation.md)).

고른 run의 GGUF 파일은 `outputs/wku-run-NN/wku-run-NN.gguf`다. 올린 모델이 이 파일과 같은지는 GGUF sha256으로 대조한다. 그 값은 `runs/run-NN/README.md`의 GGUF 줄과 `result.json`의 `gguf`에 있다.

Ollama ID(`ollama list`의 ID)는 대조 값으로 쓰지 않는다. 기준 PC에서 같은 모델이 이 PC에 등록할 때는 `3fb7e8fa6193`, ollama.com에 올렸다 받은 뒤에는 `025a85c1845e`, Hugging Face에서 받은 뒤에는 `88fd92563233`이었다. 파일 sha256은 세 경우 모두 같았다.

## 2. 모델 카드 준비

모델 카드는 모델이 무엇이고 어떻게 만들었고 얼마나 잘하는지 적은 설명서다. `uv run train`이 run마다 `runs/run-NN/README.md`에 모델 카드를 만들어 두었다. 학습 정보(기본 모델, 방법, 학습 문항과 학습 예시 수, 설정, loss, GGUF 파일과 sha256, 하네스 sha256), 평가(세트·범주별 점수, 실패 종류 표, 실패한 문항), 쓰는 법과 한계가 들어 있다.

카드를 GGUF가 있는 폴더로 복사하고, 복사한 카드의 '학습' 절 아래에 학습 문항을 모은 방법을 한 단락 더한다. 직접 썼는지 AI 도구로 만들어 고쳤는지, 어느 참고 문서의 사실을 묻는지 적는다. `runs/`의 기록은 고치지 않는다.

```powershell
Copy-Item runs/run-03/README.md outputs/wku-run-03/README.md
```

맨 위 `---` 두 줄 사이는 Hugging Face가 읽는 정보(라이선스, 언어, 기본 모델, 태그)다. ollama.com에 붙일 때는 이 부분을 빼고 그 아래만 붙인다. 카드에는 토큰, 개인 정보, 비공개 평가 문항을 넣지 않는다. 라이선스는 기본 모델 `Qwen/Qwen2.5-0.5B-Instruct`의 Apache-2.0을 따른다.

## 3-A. Hugging Face에 올리기

웹 화면만으로 올린다.

1. huggingface.co에 로그인하고 <https://huggingface.co/new>에서 모델 저장소를 만든다. Model name을 적고 License에서 `apache-2.0`을 고른 뒤 Public이나 Private를 골라 Create Model을 누른다.
2. 저장소의 Files and versions에서 파일 올리기 화면(`https://huggingface.co/<사용자>/<저장소>/upload/main`)을 열고, `outputs/wku-run-NN/`의 `wku-run-NN.gguf`와 `README.md` 두 파일을 넣은 뒤 Commit changes to main을 누른다. 994MB 파일이 기준 PC에서 몇 분 걸렸다.
3. 모델 페이지에 카드가 보이는지, 태그에 GGUF가 붙는지, 오른쪽 Use this model → Ollama에 `ollama pull hf.co/<사용자>/<저장소>`가 나오는지 본다.

내려받을 이름은 `hf.co/<사용자>/<저장소>`다. 저장소에는 GGUF 파일을 하나만 둔다.

비공개(Private) 저장소는 Ollama로 받지 못했다. `ollama pull hf.co/…`는 `realm host "huggingface.co" does not match original host "hf.co"`, `ollama pull huggingface.co/…`는 `401: {"error":"Invalid username or password."}`로 끝났다. 비공개로 올려 두었다면 확인하기 전에 저장소의 Settings → Model visibility에서 Public으로 바꾼다. 제출한 저장소는 교수자가 받을 수 있게 공개로 둔다.

## 3-B. Ollama(ollama.com)에 올리기

1. ollama.com 계정을 만들고 터미널에서 `ollama signin`으로 로그인한다. 이미 로그인했으면 `You are already signed in as user '<사용자>'`가 나온다.
2. 고른 run의 모델에 계정 이름을 붙여 올린다.

```powershell
ollama cp wku-run-03 <사용자>/<모델 이름>
ollama push <사용자>/<모델 이름>
```

끝에 `You can find your model at:`과 모델 페이지 주소가 나온다. 994MB 모델이 기준 PC에서 4분 15초 걸렸다. 내려받을 이름은 `<사용자>/<모델 이름>`이다.

3. 모델 카드는 웹에서 붙인다. 로그인한 상태로 모델 페이지를 열고 Readme 옆 Edit를 눌러 Write 칸에 카드(맨 위 `---` 부분을 뺀 것)를 붙이고 Preview로 본 뒤 Save changes를 누른다. 페이지 위쪽의 "No model summary" 옆 Edit에는 한 줄 요약을 적는다.

무료 계정의 모델은 공개로만 올라간다(Model settings에 "This model is currently public. Upgrade to create private models"가 나온다). 지울 때는 모델 페이지의 톱니(Model settings) → Remove model을 누른다. 터미널의 `ollama rm`은 이 PC의 사본만 지운다.

## 4. 내려받아 verify로 확인하기

교수자와 같은 방법으로 받아, 올린 파일과 점수가 run 기록과 같은지 본다.

```powershell
ollama pull <내려받을 이름>
```

같은 파일이 이 PC에 이미 있으면 `pull`이 몇 초 만에 끝나지만 이름과 파일 대조는 그대로 된다. 그다음 하네스 `src/student_bot/__init__.py`의 `MODEL`을 내려받을 이름으로 바꾸고 `uv run verify`를 실행한다.

```text
하네스의 MODEL: hf.co/<사용자>/<저장소>
GGUF sha256: …
run 기록과 대조: run-03의 GGUF와 같습니다.
…
| 세트 | 지금 잰 점수 | run-03 기록 | 차이 |
|---|---:|---:|---:|
| valid | n | n | +0.00 |
| public | n | n | +0.00 |

제출할 값
- 내려받을 이름: hf.co/<사용자>/<저장소>
- GGUF sha256: …
- run: run-03
- GitHub: MODEL 줄을 바꾼 이 상태로 commit·push하고 그 commit ID(git rev-parse HEAD)를 적습니다.
```

위는 출력 형식이다. `verify`는 받은 모델의 파일 sha256을 Ollama에서 읽어 run 기록의 GGUF sha256과 대조하고, 검증 문항과 공개 20문항을 그 모델로 다시 재서 run 기록의 점수와 견준다. 같은 파일이면 차이가 `+0.00`이어야 한다. 기준 PC에서 학습한 이름, ollama.com에서 받은 이름, Hugging Face에서 받은 이름이 모두 같은 점수였다. Hugging Face에서 받은 모델은 `ollama show`의 `template source`가 `go_template`(이 PC에서 등록한 모델은 `gguf_chat_template`)로 달랐지만 점수는 같았다. 차이가 나오면 제출하기 전에 원인을 찾는다([막히는 곳](#막히는-곳)).

파일 sha256은 직접 볼 수도 있다. `ollama show --modelfile <내려받을 이름>`의 `FROM` 줄 끝 `sha256-…`가 GGUF sha256과 같아야 한다.

## 5. 저장소를 GitHub에 올리기

`MODEL`이 내려받을 이름인 상태로 올린다. 저장소의 문항과 설정은 낸 모델을 만든 것이어야 한다. 낸 run이 마지막 run이 아니면 먼저 문항을 그 run을 시작할 때의 사본으로 되돌리고, `training.toml`의 네 값을 `runs/run-NN/result.json`의 `training`에 적힌 값과 같게 고친다.

```powershell
Copy-Item runs/run-03/data/*.json data/
```

[템플릿 저장소](https://github.com/gbox3d/wku-chatbot-template)에서 Use this template → Create a new repository로 만든 내 저장소를 clone해 썼다면 다음을 실행한다.

```powershell
git add .
git status --short
git commit -m "제출: run-03"
git push
git rev-parse HEAD
```

`git status --short`에 `.venv/`, `models/`, `outputs/`, `tools/`, `runs/`가 없어야 한다. 이 폴더의 `.gitignore`가 막는다. run 기록은 보고서에 정리해 낸다. 마지막 줄이 제출할 commit ID다.

작업하던 폴더가 git 저장소가 아니면(실습실 PC에 ZIP으로 받은 폴더 등) 빈 저장소를 새로 만들지 않는다. 템플릿으로 만든 내 저장소를 다른 폴더에 clone하고, 작업하던 폴더의 `data/`와 `runs/`(`training.toml`을 바꿨다면 그것도)를 그 폴더에 복사한다(`runs/`는 커밋되지 않고 그 폴더에서 이어 쓴다). 그 폴더의 하네스 `MODEL`도 내려받을 이름으로 바꾼 뒤 위의 다섯 줄을 실행한다. 템플릿으로 만든 저장소에는 첫 commit이 있어서, 새로 `git init`한 폴더에서 push하면 거절된다.

```powershell
git clone https://github.com/<사용자>/<저장소>.git
```

`gh`가 SSH 방식으로 설정되어 있으면 `gh repo create`와 `gh repo clone`이 SSH 주소를 쓴다. 기준 PC에서 SSH 키 없이 `gh repo create`로 만든 저장소는 push가 "Please make sure you have the correct access rights"로 실패했다. 위처럼 `https://` 주소로 clone하면 된다. 저장소는 교수자가 받을 수 있게 공개로 두거나 교수자 계정을 협업자로 초대한다. 어느 쪽인지는 강좌 공지를 따른다.

교수자처럼 받아 보려면 다른 폴더에서 저장소를 받아 그 commit으로 설치하고 `verify`를 실행한다. `verify`는 학습하지 않으므로 `prepare` 없이 돈다. 새로 받은 폴더에는 `runs/`가 없으므로 run 기록과의 대조는 건너뛰고, GGUF sha256과 지금 잰 점수만 나온다. 이 두 값이 작업하던 폴더의 `verify`와 같은지 본다.

작업 저장소 안에 받으면 다음 `git add .`에 함께 올라가므로, 한 단계 위 폴더에서 받는다.

```powershell
cd ..
git clone https://github.com/<사용자>/<저장소>.git check
cd check
git checkout <commit ID>
uv sync --locked
uv run verify
```

기준 PC에서 `uv sync --locked`는 uv 캐시가 있어 57초 걸렸다.

## 6. 제출할 값

| 값 | 찾는 곳 |
|---|---|
| GitHub 저장소 URL과 commit ID | 5절의 `git rev-parse HEAD` |
| 내려받을 이름 | `verify`의 '제출할 값'. `hf.co/<사용자>/<저장소>` 또는 `<사용자>/<모델 이름>` |
| GGUF sha256 | `verify`의 '제출할 값'. `runs/run-NN/README.md`의 GGUF 줄과 같다 |
| Hugging Face의 revision | 올린 저장소의 최근 commit(Hugging Face를 쓴 경우) |

마감 뒤에는 올린 모델과 저장소를 바꾸지 않는다. 교수자는 받은 파일의 sha256과 commit ID가 제출한 값과 같은지 확인하고 잰다.

## 막히는 곳

| 증상 | 확인할 것 |
|---|---|
| `Error: pull model manifest: realm host "huggingface.co" does not match original host "hf.co"` | Hugging Face 저장소가 비공개다. Public으로 바꾼다 |
| `Error: pull model manifest: 401: {"error":"Invalid username or password."}` | 같은 원인이다(`huggingface.co/` 이름으로 받을 때) |
| `train`이 `[5/6] Ollama 등록`에서 `실패한 명령: ollama create …`와 `Error: upgrade in progress...`로 멈춤 | Ollama가 업데이트 중이었다. 업데이트가 끝나면 `uv run train`을 다시 실행한다. 기록이 남지 않았으므로 같은 run 번호로 처음부터 한다 |
| `git push`가 "Please make sure you have the correct access rights"로 실패 | SSH 주소로 연결되어 있다. `git remote set-url origin https://github.com/<사용자>/<저장소>.git` 뒤 다시 push한다 |
| `주의: 이 PC에만 있는 이름입니다. …` | `MODEL`이 아직 이 PC의 이름(`wku-run-NN` 등)이다. 내려받을 이름으로 바꾸고 `ollama pull`로 받은 뒤 다시 실행한다 |
| `Ollama에 … 모델이 없습니다. ollama pull …으로 받은 뒤 다시 실행하세요.` | `MODEL`의 이름으로 받지 않았거나 철자가 다르다. `ollama list`로 이름을 본다 |
| `경고: 어느 run의 GGUF와도 같지 않습니다. …` | 올린 파일이 고른 run의 `outputs/wku-run-NN/wku-run-NN.gguf`가 아니거나, `runs/`에 그 run의 기록이 없다. 학습한 폴더에서 다시 실행한다 |
| `verify`의 차이가 `+0.00`이 아님 | GGUF가 같은데 점수가 다르면 그 run 뒤에 하네스의 `MODEL` 줄 밖을 고쳤는지 보고, 고쳤으면 되돌린다. 검증 문항을 바꿨다면 기록 칸이 `-`로 나오고 견주지 않는다 |
