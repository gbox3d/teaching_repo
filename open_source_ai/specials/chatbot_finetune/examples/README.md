# 특강 예제: 문항 점검·학습·평가

한 uv 프로젝트로 된 키트에서 문항 점검(`ex01`), LoRA 학습과 Ollama 등록(`ex02`), 14주차 채점기로 재는 모델 비교(`ex03`), 대화(`chat`)를 실행한다. 학생이 고치는 것은 `data/`의 학습 문항, 하네스 [student_bot](src/student_bot/__init__.py)의 `MODEL` 한 줄, 예제 맨 위의 상수 몇 개다. 학습·병합·GGUF 변환·Ollama 등록·채점은 라이브러리 [botkit](src/botkit/__init__.py)이 한다.

| 교시 | 안내 | 진입점 | 실행 |
|---|---|---|---|
| 1 | [키트 한 바퀴: 점검·학습·평가](period1/README.md) | [ex01_data](src/ex01_data/__init__.py), [ex02_train](src/ex02_train/__init__.py), [ex03_evaluate](src/ex03_evaluate/__init__.py), [shared](src/shared/__init__.py)의 `chat` | `uv run ex01`, `uv run ex02`, `uv run ex03`, `uv run chat` |
| 2 | [실패 종류에서 학습 문항 더하기](period2/README.md) | [ex01_data](src/ex01_data/__init__.py), [ex02_train](src/ex02_train/__init__.py), [ex03_evaluate](src/ex03_evaluate/__init__.py) | `uv run ex01`, `uv run ex02`, `uv run ex03` |
| 3 | [다시 학습하고 공개 문항으로 기록하기](period3/README.md) | [ex01_data](src/ex01_data/__init__.py), [ex02_train](src/ex02_train/__init__.py), [ex03_evaluate](src/ex03_evaluate/__init__.py), [ex04_quantize](src/ex04_quantize/__init__.py)(선택) | `uv run ex01`, `uv run ex02`, `uv run ex03`, `uv run ex04`(선택) |

명령은 `pyproject.toml`이 있는 이 폴더에서 실행한다. `period1`~`period3`에는 안내만 있으며 교시마다 프로젝트나 문항을 복사하지 않는다. 이 폴더만 복사한 곳에서는 [특강 안내](../README.md), [실습지](../lab.md), 14주차 문서처럼 폴더 밖으로 나가는 링크가 열리지 않으므로 GitHub의 [특강 안내](https://github.com/gbox3d/teaching_repo/blob/main/open_source_ai/specials/chatbot_finetune/README.md)에서 찾아 들어간다.

14주차의 `uv run ex02`·`uv run evaluate`(공개 평가)는 이 키트에서 `QUESTION_SET = "public"`으로 둔 `uv run ex03`이고, 14주차의 `uv run ex01`(대화)은 이 키트의 `uv run chat`이다. 이 키트의 `ex01`·`ex02`는 14주차와 이름만 같고 하는 일이 다르다.

이 문서는 다음을 구분해 쓴다. 학습 문항은 `data/`의 질문·정답 JSON이고, 학습 예시는 학습 문항을 하네스가 실제로 보낼 대화로 바꾸고 정답을 붙인 한 줄(`outputs/<이름>/train.jsonl`)이다. 기본 모델은 학습할 원본 `Qwen/Qwen2.5-0.5B-Instruct`이고, 학습 전 모델(`wku-base`)은 기본 모델을, 학습한 모델(`wku-lora-01` 등)은 어댑터를 합친 모델을 GGUF로 바꿔 Ollama에 등록한 것이다.

## 설치와 수업 전 준비

```powershell
uv sync --locked
uv run prepare
ollama list
```

uv, Git(2.37 이상, `git --version`으로 확인), Ollama를 먼저 설치해 둔다. Python 기준 버전은 3.12다(`.python-version`). `uv sync --locked`는 `uv.lock`에 적힌 버전 그대로 의존성(CUDA용 torch, transformers, peft 등)을 `.venv/`에 설치한다. 이 폴더를 다른 곳에 복사해 쓸 때는 숨김 파일 `.python-version`·`.gitignore`와 `uv.lock`을 함께 복사하고 `.venv/`는 뺀다. 가상 환경은 만든 폴더의 경로를 적어 두므로 복사한 곳에서 `uv sync --locked`를 다시 실행한다.

`uv run prepare`는 수업 전에 한 번 실행하며 세 단계를 차례로 한다. `[1/3]`에서 기본 모델을 고정한 commit으로 `models/Qwen2.5-0.5B-Instruct/`에 받고, `[2/3]`에서 7주차와 같은 commit의 llama.cpp GGUF 변환기를 `tools/llama.cpp/`에 받고, `[3/3]`에서 기본 모델을 GGUF(`outputs/wku-base/wku-base.gguf`)로 바꿔 Ollama에 `wku-base`로 등록한다. 학습 전후를 같은 경로로 비교하려고 기본 모델도 GGUF로 등록해 둔다. 인터넷, Git, 실행 중인 Ollama가 필요하다. 끝난 단계는 건너뛰므로 중간에 끊겨도 다시 실행하면 이어진다.

끝에 `준비 완료: 기본 모델 Qwen2.5-0.5B-Instruct, 변환기 ccd360f, Ollama 모델 wku-base (ID …)`와 `uv run ex01부터 시작하세요.`가 나와야 한다. `ollama list`에는 `wku-base:latest`가 있어야 한다. 내려받은 것은 `.venv/`(의존성), `models/`(기본 모델), `tools/llama.cpp/`(변환기)에 있고, 받는 양과 걸린 시간은 [기준 PC 실측](#기준-pc-실측)에 있다. 수업 중에는 모델과 의존성을 내려받지 않는다.

기준은 NVIDIA GPU, VRAM 8GB다. `uv sync --locked`를 끝낸 뒤 학습 환경이 GPU를 잡는지 본다.

```powershell
uv run python -c "import torch; print(torch.version.cuda, torch.cuda.is_available())"
```

`12.8 True`가 나와야 한다. GPU가 있는 PC에서 `12.8 False`가 나오면 수업 전에 `nvidia-smi`로 GPU와 드라이버를 확인한다. `ex02`는 GPU를 찾지 못해도 멈추지 않고 학습을 CPU에서 float32로 느리게 돌리는데, 돌아가는 것만 확인한 보조 경로다.

예제 패키지의 `main()`이 명령의 시작점이고, `pyproject.toml`의 `[project.scripts]`가 `ex01` 같은 명령 이름을 `패키지:main`에 연결한다(`prepare`와 `chat`은 `main`이 아닌 함수에 연결했다). `[build-system]`의 `uv_build`는 `src/`의 패키지를 가상 환경에 설치한다. 패키지 이름이 프로젝트 이름과 달라 `[tool.uv.build-backend]`의 `module-name`에 일곱 패키지(`botkit`, `shared`, `student_bot`, `ex01_data`~`ex04_quantize`)를 적었다. scripts나 `module-name`을 바꾸면 `uv sync`를 다시 실행한다. Python 코드나 `data/`의 문항만 고쳤다면 같은 명령을 다시 실행하면 된다. 프로젝트 구조는 별도의 빈 위치에서 `uv init --package --python 3.12 --vcs none <이름>`으로 새 프로젝트를 만들어 `.python-version`, `pyproject.toml`, `src/`를 이 폴더와 견줘 본다.

## 명령과 상수

| 명령 | 진입점 | 하는 일 | 필요한 것 |
|---|---|---|---|
| `uv sync --locked` | | `uv.lock`대로 의존성(CUDA용 torch 등)을 설치한다. 수업 전에 끝낸다 | 인터넷 |
| `uv run prepare` | `botkit.training:prepare` | 수업 전 한 번. 기본 모델 받기 → GGUF 변환기 받기 → 학습 전 모델을 GGUF로 바꿔 `wku-base`로 등록 | 인터넷, Git, 실행 중인 Ollama |
| `uv run ex01` | `ex01_data:main` | 세 문항 세트(`train`·`valid`·`public`)를 검사하고 범주별 문항 수, 근거 문서별 사실 수, 학습 예시 수와 제외된 문항, 첫 학습 예시를 보여 준다 | 없음(GPU와 Ollama 없이 돈다) |
| `uv run ex02` | `ex02_train:main` | 하네스의 `MODEL` 이름으로 `[1/5]` 학습 문항 검사와 학습 예시 만들기 → `[2/5]` LoRA 학습 → `[3/5]` 병합 → `[4/5]` GGUF 변환 → `[5/5]` Ollama 등록을 차례로 하고 끝에 '기록할 값'을 보여 준다 | GPU(VRAM 8GB 기준), 실행 중인 Ollama |
| `uv run ex03` | `ex03_evaluate:main` | `COMPARE_WITH`의 모델과 하네스의 `MODEL`을 같은 하네스·같은 문항 세트로 14주차 채점기로 잰다. 모델마다 문항 줄과 '실패 종류 표'를, 끝에 '비교 표'와 '기록할 값'을 보여 준다 | 실행 중인 Ollama |
| `uv run chat` | `shared:chat` | 하네스의 `MODEL`과 대화한다(14주차와 같은 함수) | 실행 중인 Ollama, 등록된 `MODEL` |
| `uv run ex04`(선택) | `ex04_quantize:main` | 이미 학습한 어댑터(`outputs/<이름>/adapter`)로 q8_0 모델을 하나 더 만들어 `<이름>-q80`으로 등록한다. 다시 학습하지 않는다 | 실행 중인 Ollama |

`ex02`·`ex03`·`ex04`·`chat`은 `prepare`가 끝나 있고 Ollama가 켜져 있어야 돈다. 한 바퀴는 문항 고치기 → `uv run ex01` → `uv run ex02` → `uv run ex03` → '실패 종류 표'에서 다음에 더할 문항 정하기 순서다. 다시 학습할 때는 `ex02`를 실행하기 전에 하네스의 `MODEL`을 새 이름으로 바꾸고, 이전 모델과 견주려면 `COMPARE_WITH`에 이전 이름을 더한다.

`ex02`는 학습 전에, `ex03`은 모델마다 재기 전에 Ollama에 올라가 있던 모델을 모두 내리고 그 이름을 알린다. 학습이 VRAM을 나눠 쓰지 않게 하고, 모델을 새로 올린 같은 상태에서 재려는 것이다. `ex03`은 결과를 파일로 남기지 않으므로, '비교 표'와 '기록할 값'을 나중에 다시 확인할 수 있게 출력을 화면과 파일에 함께 남긴다.

```powershell
[Console]::OutputEncoding = [Text.Encoding]::UTF8; uv run ex03 | Tee-Object -FilePath ex03_valid_01.log
```

출력이 화면에 그대로 보이고 같은 내용이 파일에 남는다. 앞부분은 PowerShell이 프로그램의 UTF-8 출력을 UTF-8로 읽게 한다. 콘솔 코드 페이지가 한국어 Windows 기본값인 949이면 이 설정 없이는 화면과 파일의 한글이 깨진다. 파일 이름에는 문항 세트와 회차를 넣는다.

| 파일 | 상수 | 기본값 | 역할 |
|---|---|---|---|
| [student_bot](src/student_bot/__init__.py) | `MODEL` | `"wku-lora-01"` | 지금 만들고 쓰는 모델의 이름. 다시 학습할 때마다 `"wku-lora-02"`처럼 새 이름으로 바꾼다 |
| [ex02_train](src/ex02_train/__init__.py) | `EPOCHS` | `3` | 학습 예시 전체를 몇 번 볼지 |
| [ex02_train](src/ex02_train/__init__.py) | `LEARNING_RATE` | `2e-4` | 학습률 |
| [ex03_evaluate](src/ex03_evaluate/__init__.py) | `COMPARE_WITH` | `["wku-base"]` | 내 모델과 함께 잴 Ollama 모델. 이전에 학습한 이름을 더한다(예: `"wku-lora-01"`) |
| [ex03_evaluate](src/ex03_evaluate/__init__.py) | `QUESTION_SET` | `"valid"` | 잴 문항 세트. `"valid"`는 `data/`의 검증 문항, `"public"`은 14주차 공개 20문항 |
| [student_bot](src/student_bot/__init__.py) | `TOP_K`(선택) | `3` | 모델에 보낼 검색 문서 수. 바꾸면 다시 학습한다 |
| [student_bot](src/student_bot/__init__.py) | `SYSTEM_PROMPT`(선택) | 14주차 기준 봇과 같은 시스템 지시 | 모델에 보낼 시스템 지시. 바꾸면 다시 학습한다 |
| [ex04_quantize](src/ex04_quantize/__init__.py) | `QUANTIZATION`(선택) | `"q8_0"` | `ex04`가 만들 GGUF의 형식. `"f16"`과 `"q8_0"` 가운데 하나 |

바꿔 볼 값은 모두 파일 위쪽의 대문자 상수다. 값을 고치고 같은 명령을 다시 실행한다. 명령행 옵션과 `.env`는 없다. 하네스의 `OLLAMA_URL`과 `REQUEST_TIMEOUT`은 그대로 둔다. 준비·학습·평가 명령도 하네스와 같은 주소(`127.0.0.1:11434`)의 Ollama를 본다.

`uv run chat`은 `나> ` 뒤에 질문을 받아 하네스의 `answer()`를 부르고, `AI> ` 뒤에 응답 JSON을 보여 준 다음 다시 질문을 기다린다. 빈 줄은 건너뛰고 `/bye`나 Ctrl+C로 끝낸다. 질문은 되풀이해 입력할 수 있지만 이전 대화는 모델에 보내지 않는다. 앞 질문에 기대는 질문에는 필요한 말을 다시 적는다.

## 하네스와 모델

하네스는 모델 앞뒤의 코드다. [student_bot](src/student_bot/__init__.py) 한 파일이 질문을 받아 검색 → 메시지 만들기 → 모델 호출 → 후처리 순서로 응답을 만든다. 응답 계약, 시스템 지시, 검색, 요청 값은 14주차 기준 봇과 같고 임베딩 모델을 쓰지 않는다. 응답 계약과 채점 산식의 정본은 14주차 [평가 명세](../../../weeks/week14_chatbot_project/evaluation_spec.md)다.

| 함수 | 하는 일 |
|---|---|
| `retrieve(question)` | 참고 자료 문서 5개 가운데 질문과 낱말·두 글자 조각이 많이 겹치는 `TOP_K`개를 고른다 |
| `messages(question, documents)` | 시스템 지시와, 질문·문서를 담은 JSON으로 모델에 보낼 대화를 만든다 |
| `postprocess(content)` | 모델이 쓴 글을 JSON으로 읽어 응답으로 돌려준다. 읽지 못하면 원문을 그대로 돌려준다. 후처리를 더하려면 이 함수를 고친다(선택) |
| `answer(question)` | `retrieve` → `messages` → Ollama `/api/chat` 요청 → `postprocess` 순서로 부른다 |

모델 이름은 하네스의 `MODEL` 한 줄에서만 정한다. `ex02`는 이 이름으로 학습해 Ollama에 등록하고, `ex03`과 `chat`은 이 이름의 모델에 묻는다. 이름은 영문 소문자·숫자로 시작하고 영문 소문자·숫자·점·밑줄·하이픈만 쓴다. 이미 등록된 이름이면 `ex02`가 시작하지 않으므로 다시 학습할 때마다 `"wku-lora-02"`처럼 새 이름으로 바꾼다.

`answer()`는 부를 때마다 모듈 전역 `MODEL`을 읽는다. `ex03`은 이 값만 바꿔 끼워 `COMPARE_WITH`의 모델도 같은 하네스로 잰다. `MODEL` 값을 다른 상수나 함수 기본값에 미리 옮겨 두면 바꿔 끼운 이름이 요청에 들어가지 않는다. 하네스가 다른 모델을 불렀을 때는 그 모델의 평가 끝에 `경고: 평가 뒤 Ollama에 올라가 있는 모델 목록에 지정한 모델이 없습니다: …`가 나온다.

학습 예시도 하네스의 `retrieve`와 `messages`로 만든다. 그래서 `TOP_K`나 `SYSTEM_PROMPT`를 바꾸면 모델이 받는 입력이 달라지므로 새 이름으로 다시 학습한다. `postprocess`만 바꿨다면 다시 학습하지 않아도 된다. 모델과 하네스는 한 쌍이어서 `ex02`와 `ex03`의 '기록할 값'에 하네스 파일의 sha256 앞 12자리가 함께 나온다.

채점하는 프로세스는 정답을 들고 있으므로 하네스를 import하지 않는다. `ex03`은 `MODEL` 줄을 파일을 실행하지 않고 글자로 읽고, 하네스의 `answer()`는 채점기가 따로 띄운 워커 프로세스([botkit.worker](src/botkit/worker.py)) 안에서만 부른다. 워커에는 질문 문자열만 전달된다.

## 문항과 생성물

| 위치 | 내용 | 고치는가 |
|---|---|---|
| `data/` | 학습 문항 `train_questions.json`·`train_answers.json`(예시 40문항: fact 24, composite 5, unknown 11), 검증 문항 `valid_questions.json`·`valid_answers.json`(예시 20문항: fact 12, composite 4, unknown 4) | 학습 문항을 더하고 다듬는다. 검증 문항 더하기는 선택이다 |
| `src/shared/data/` | 14주차 `shared` 패키지 사본에 든 참고 자료 `corpus.json`(문서 5개)과 공개 20문항 `public_questions.json`·`public_answers.json` | 고치지 않는다 |
| `models/Qwen2.5-0.5B-Instruct/` | `prepare`가 받은 기본 모델. revision `7ae557604adf67be50417f59c2c2f167def9a775` | 고치지 않는다 |
| `tools/llama.cpp/` | `prepare`가 받은 GGUF 변환기. commit `ccd360f060a0f17b87ee0d4c5d91ee84cfdff484` | 고치지 않는다 |
| `outputs/wku-base/` | 학습 전 모델의 `wku-base.gguf`와 `Modelfile` | 고치지 않는다. 지우지 않는다 |
| `outputs/<이름>/` | `ex02`가 이름마다 만든다. `train.jsonl`(학습 예시), `adapter/`(LoRA 어댑터), `<이름>.gguf`, `Modelfile`. `ex04`가 만든 `outputs/<이름>-q80/`에는 GGUF와 `Modelfile`만 있다 | 고치지 않는다. 쓰지 않는 이름은 지운다 |

문항을 쓰는 순서와 규칙, `ex01`이 잡는 검사는 [문항 작성 규칙](data/README.md)에 있다. 세 문항 세트는 형식이 같고 정본은 14주차 [평가 명세](../../../weeks/week14_chatbot_project/evaluation_spec.md)다. 평가 문항(검증 문항, 공개 20문항, 비공개 문항)을 학습 문항에 넣지 않는다. 최종 성능은 같은 형식의 비공개 문항을 같은 채점기로 잰다([14주차 과제 안내](../../../weeks/week14_chatbot_project/assignment_brief.md#공개-자료와-비공개-평가)).

예시 학습 문항 40건 가운데 `train-25`는 기본 검색(`TOP_K = 3`)이 근거 문서 `wku-symbols`를 놓쳐 학습에서 빠지므로 학습 예시는 39건이다. 근거 문서가 빠진 대화로 정답을 가르치면 문서에 없는 답을 지어내도록 학습되기 때문에 뺀다. `ex01`과 `ex02`가 `제외 train-25: 검색 결과에 wku-symbols 없음`으로 알리며, 질문을 근거 문서의 낱말과 더 겹치게 고치면 다시 들어간다.

`.venv/`, `models/`, `tools/llama.cpp/`, `outputs/`는 실행하면 생기는 것이라 커밋하지 않는다. 이 폴더의 `.gitignore`가 막는다. 학습한 모델에서 남는 파일은 위 표의 `outputs/<이름>/`에 있고, 제출할 때 올리는 방법은 [제출 준비](#제출-준비)에 있다.

기준 PC에서 2026-12-03에 쟀을 때 이름 하나를 학습할 때마다 `outputs/<이름>/`에 약 1GB(GGUF 994MB, 어댑터 35MB)가 남았다(장비와 버전은 [기준 PC 실측](#기준-pc-실측)). Ollama도 같은 크기의 사본을 자기 저장소에 둔다. 실행 중에는 병합 폴더 약 2GB가 더 들었고, 이 폴더는 변환이 끝나면 지워진다. 쓰지 않는 이름은 다음처럼 지우고 `wku-base`는 남긴다.

```powershell
ollama rm wku-lora-01
Remove-Item -Recurse -Force outputs/wku-lora-01
```

수업 전에 시간을 재려고 학습한 이름도 이렇게 지우고, 그때 바꾼 상수와 문항은 되돌려 둔다. 같은 이름이 Ollama에 등록되어 있으면 `ex02`가 시작하지 않는다.

## 학습 설정의 근거

학습과 병합은 7주차 `ex03`·`ex05`와 같은 순서다. 값은 [botkit.training](src/botkit/training.py)에 있고, 예제 상수로 꺼낸 것은 `EPOCHS`와 `LEARNING_RATE` 둘이다. 7주차와 다른 값은 다음과 같다.

| 값 | 7주차 | 이 특강 | 이유 |
|---|---|---|---|
| 학습 길이 한도 | 256 | 1024 | 검색 문서 3개가 든 학습 예시가 기준 PC에서 600~758토큰이었다 |
| dtype | float32 | bfloat16(CUDA일 때) | 8GB GPU에서 메모리를 줄인다 |
| gradient checkpointing | 없음 | 사용(CUDA일 때) | 중간 계산을 다시 해서 메모리를 줄인다 |
| rank, 대상 층 | 8, q·v | 16, 7개 선형층 | 형식과 답 고르기를 함께 학습한다 |
| 학습률 | 5e-4 | 2e-4 | LoRA에서 흔히 쓰는 값으로 정했다. 두 값을 비교해 재지는 않았다 |
| 누적(`gradient_accumulation_steps`) | 2 | 4 | 학습 예시 4건마다 가중치를 한 번 고친다 |
| 학습량 | step 수 고정(`STEPS = 30`) | `EPOCHS`(기본 3) | 학습 문항을 늘리면 step 수가 함께 늘어난다 |
| 패딩 | 없음 | 64토큰 단위(`pad_to_multiple_of=64`) | 길이가 제각각인 예시로 step을 많이 돌리면 GPU 메모리 조각이 쌓인다 |
| 병합 | 학습과 같은 장치(CUDA면 GPU) | CPU float32 | 학습과 같은 프로세스에서 이어서 하므로 GPU 메모리와 겹치지 않게 한다 |

batch 1, seed 42, 정답(assistant) 토큰만 loss에 쓰는 점, 한도를 넘는 학습 예시를 자르지 않고 멈추는 점은 7주차와 같다. GGUF 변환은 7주차와 같은 llama.cpp commit의 `convert_hf_to_gguf.py`를 이 프로젝트의 Python으로 실행한다. 등록에 쓰는 `Modelfile`은 `FROM ./<이름>.gguf`와 `PARAMETER temperature 0` 두 줄이다. `SYSTEM`은 넣지 않는다. 시스템 지시는 하네스가 요청마다 보낸다.

## 기준 PC 실측

Windows 11, Intel Core Ultra 9 285, RTX 5060 8GB, Ollama 0.40.17, Python 3.12.13, 이 폴더의 lock(torch 2.11.0+cu128, transformers 4.57.6, peft 0.18.1, accelerate 1.15.0)에서 이 문서의 명령으로 2026-12-03에 잰 값이다. 학습 문항은 저장소의 예시 40문항(학습 예시 39건)이고 하네스는 기본값(`TOP_K = 3`)이다. 다른 PC에서는 수업 전에 다시 잰다.

| 단계 | 값 |
|---|---|
| `uv sync --locked` | 처음 설치할 때 약 4.3GB를 받았다. 설치된 `.venv`는 4.4GB |
| `uv run prepare` | 2분 32초(기본 모델 약 1GB 받기, 변환기 받기, f16 GGUF 변환, 등록 포함. 받는 시간은 회선에 따라 다르다). `models/` 954MB, `tools/llama.cpp/` 7.6MB, `outputs/wku-base/wku-base.gguf` 994MB |
| `uv run ex01` | 1초 안팎 |
| `uv run ex02` | 명령 전체 1분 17초. 600~758토큰, 30 step, `train_runtime` 29.6초, 학습 35.1초(모델 읽기 포함), 병합 21.9초, GGUF 변환 16.0초(994MB), 등록 1.9초. GPU 최대 할당 2,485MiB, 최대 예약 3,998MiB(실행 전 다른 프로그램이 쓰던 VRAM 약 2.1GB) |
| `uv run ex03` | 두 모델 × 20문항에 23.7초 |
| `uv run ex04` | 명령 전체 46초. 병합 27.7초, q8_0 변환 16.0초(531MB), 등록 1.0초 |
| GPU 없이 학습(`CUDA_VISIBLE_DEVICES=-1`로 GPU를 숨기고 `fit`만 실행) | 30 step에 282.6초(`train_runtime` 279.3초, float32, CPU) |

자기 PC의 값은 `ex02`가 찍는 `학습 n초 (모델 읽기 포함)`, `병합 n초`, `GGUF 변환 n초: n MB`, `Ollama 등록 n초`, `GPU 최대 할당 메모리: n MiB`, `GPU 최대 예약 메모리: n MiB` 줄에서 읽는다. 예약이 할당보다 훨씬 크면 메모리 조각이 쌓인 것이다. 이름 하나를 학습할 때마다 남는 크기와 지우는 방법은 [문항과 생성물](#문항과-생성물)에 있다.

기준 PC에서 확인한 것과 확인하지 않은 것을 나눠 적는다.

- 확인함: Ollama 0.40.17은 병합한 safetensors 폴더를 바로 등록하지 못했다. 그래서 GGUF로 바꿔 등록한다.
- 확인함: q8_0 GGUF는 531MB였다. f16과 답이 달라지는 문항이 있을 수 있다(기준 PC에서 검증 문항 한 건의 답이 달라졌다). `ex04` 뒤에는 `ex03`으로 같은 문항을 다시 잰다.
- 확인함: 같은 예시 문항과 같은 설정으로 두 번 학습했을 때 평균 loss가 0.1184와 0.1193으로 달랐다. 작은 점수 차이를 개선으로 단정하지 않는다.
- 확인하지 않음: 실습실 PC(다른 GPU)에서의 시간·VRAM, 학습 문항을 크게 늘렸을 때(step이 많을 때)의 시간·VRAM.
- 확인하지 않음: macOS(MPS), Ollama의 다른 버전, 기본 모델을 바꿨을 때의 동작.

## 제출 준비

제출 방식의 정본은 14주차 [과제 안내](../../../weeks/week14_chatbot_project/assignment_brief.md#제출물)다. 모델은 Hugging Face나 Ollama에 올려 교수자가 내려받게 하고, 하네스는 GitHub 저장소로 낸다. 마감과 허용 모델 크기는 강좌 공지를 따른다.

1. 낼 모델을 고른다. 그 모델을 만든 `ex02`의 '기록할 값'에서 GGUF 파일, GGUF sha256, Ollama ID를 찾는다.
2. 모델을 올린다. 둘 가운데 하나를 쓴다.
   - Hugging Face: huggingface.co에 모델 저장소를 만들고 `outputs/<이름>/<이름>.gguf` 파일 하나를 올린다(웹 화면의 파일 올리기, 또는 `huggingface_hub`의 `HfApi().upload_file`). 내려받을 이름은 `hf.co/<사용자>/<저장소>`다.
   - Ollama: ollama.com 계정에 이 PC의 Ollama 키를 등록하고, `ollama cp <이름> <사용자>/<이름>`으로 이름을 붙인 뒤 `ollama push <사용자>/<이름>`으로 올린다. 내려받을 이름은 `<사용자>/<이름>:latest`처럼 태그까지 붙인 이름이다(태그 없이 올리면 `latest`가 붙는다). 키 등록 방법은 Ollama 버전에 따라 다르므로 ollama.com의 안내와 `ollama --help`로 확인한다.
3. 내려받아 다시 잰다. `ollama pull <내려받을 이름>`으로 받은 뒤 하네스의 `MODEL`을 그 이름으로 바꾸고, `COMPARE_WITH`에 학습한 이름을 넣어 `uv run ex03`을 실행한다. 두 모델의 줄이 같은 점수인지 본다. Hugging Face에서 받은 모델은 Ollama가 채팅 형식을 GGUF에서 다시 읽으므로 이 확인을 빼지 않는다. 받은 파일이 올린 파일과 같은지는 `ollama show --modelfile <내려받을 이름>`의 `FROM` 줄 끝에 있는 sha256이 '기록할 값'의 GGUF sha256과 같은지로 본다. `ollama cp`로 붙인 이름은 Ollama ID가 원래 모델과 같다.
4. 하네스를 올린다. `MODEL`이 내려받을 이름인 상태로 이 폴더를 GitHub 저장소에 올리고, 제출할 commit의 ID를 적는다. `.gitignore`가 `.venv/`, `models/`, `tools/llama.cpp/`, `outputs/`를 막는다. 제출 뒤에 다시 학습하려면 `MODEL`을 새 이름(예: `"wku-lora-04"`)으로 바꾼다.
5. 제출할 값을 모은다. 저장소 URL과 commit ID, 내려받을 이름, 대조 값이다. 대조 값은 14주 과제 안내의 제출물 2번을 따른다(Hugging Face면 revision·GGUF 파일 이름·GGUF sha256, Ollama면 태그까지 붙인 이름과 `ollama list`의 ID). 마감 뒤에는 올린 모델을 바꾸지 않는다.

## 막히는 곳

증상은 화면에 나오는 문구이거나 보이는 현상이다. `…`는 실행마다 달라지거나 줄인 부분이다.

| 증상 | 확인할 것 |
|---|---|
| `error: Failed to spawn: ex02`(`program not found`) | 이 폴더가 아닌 곳에서 실행했다. `pyproject.toml`이 있는 폴더로 옮긴다 |
| `ollama 명령을 찾지 못했습니다. …` 또는 `git 명령을 찾지 못했습니다. …` | Ollama나 Git이 설치되지 않았거나 설치 뒤 터미널을 새로 열지 않았다 |
| `Ollama에 연결하지 못했습니다(…). Ollama를 켠 뒤 다시 실행하세요.` | Ollama가 꺼져 있다. 켠 뒤 다시 실행한다 |
| `기본 모델이나 GGUF 변환기가 없습니다. 먼저 uv run prepare를 실행하세요.` | 수업 전 준비가 끝나지 않았다. `uv run prepare`는 끊긴 곳부터 이어서 한다 |
| `기본 모델을 다 받지 못했습니다. 인터넷 연결을 확인하고 uv run prepare를 다시 실행하세요.` | `[1/3]` 기본 모델 받기가 끊겼다. 인터넷 연결을 확인하고 `uv run prepare`를 다시 실행한다 |
| `이미 Ollama에 등록된 이름입니다: wku-lora-01. …` | 다시 학습할 때 `MODEL`을 새 이름으로 바꾸지 않았다. 같은 이름으로 다시 만들려면 먼저 `ollama rm wku-lora-01`로 그 모델을 지운다 |
| `Ollama에 없는 모델입니다: …` | `COMPARE_WITH`나 `MODEL`의 이름이 등록되지 않았다. `ollama list`로 철자를 본다. 학습 전이면 `uv run ex02`를 먼저 실행한다 |
| `오류를 고친 뒤 다시 실행하세요. …` | 문항 검사 오류다. 위에 나온 `[id]` 줄을 고치고 `uv run ex01`로 확인한다 |
| `… 파일을 JSON으로 읽지 못했습니다. 쉼표·따옴표와 저장 인코딩(BOM 없는 UTF-8)을 확인하세요.` | 문항 파일의 쉼표·따옴표가 틀렸다. 마지막 문항 줄 끝에는 쉼표가 없어야 한다. BOM을 붙여 저장했을 때도 같은 문구가 나온다 |
| `한도보다 긴 학습 예시가 있습니다. …` | `TOP_K`를 올렸거나 `SYSTEM_PROMPT`가 길어져 1024토큰을 넘었다 |
| `디스크 여유 공간이 4GB보다 적습니다. …` | 쓰지 않는 모델을 지운다([문항과 생성물](#문항과-생성물)의 명령) |
| `… 폴더가 있지만 받다 만 상태입니다. …` 또는 `변환기를 ccd360f로 맞추지 못했습니다. …` | 변환기 받기가 끊겼다. 안내 문장대로 `Remove-Item -Recurse -Force tools/llama.cpp`로 폴더를 지우고 `uv run prepare`를 다시 실행한다. 지우고 다시 해도 같으면 Git이 2.37보다 오래된 것이므로 Git을 새로 설치한다 |
| `실패한 명령: …` | 외부 도구(git, ollama, 변환기)가 실패했다. 바로 위에 그 도구가 남긴 출력이 있다 |
| `하네스에 MODEL = "이름" 줄이 없습니다. …`, `하네스에 문법 오류가 있습니다: …`, `하네스(src/student_bot/__init__.py)를 불러오지 못했습니다. …` | 하네스 파일을 고치다 생긴 오류다. 표시된 줄이나 바로 위에 나온 오류를 고친다 |
| `경고: 평가 뒤 Ollama에 올라가 있는 모델 목록에 지정한 모델이 없습니다: …` | 하네스가 `MODEL`을 읽지 않고 다른 모델을 불렀다. `answer()`가 부를 때마다 전역 `MODEL`을 읽게 한다 |
| `Ollama가 모델을 내리지 못했습니다: …` | 다른 터미널의 `chat`이나 `ex03`이 모델을 쓰고 있다. 끝낸 뒤 다시 실행한다 |
| `chat`에서 `응답 오류: ValueError: 응답에는 answers, sources, abstain 세 키만 있어야 합니다.` | 모델이 응답 형식을 지키지 못했다. 모델이 쓴 글은 `ex03`의 `응답` 줄에서 본다 |
| 학습 step 시간이 점점 늘어남(오류 없음) | VRAM이 넘쳐 시스템 메모리를 쓰고 있다. 다른 프로그램의 GPU 사용을 줄인다 |
| `NVIDIA GPU(CUDA)를 찾지 못해 cpu로 학습합니다. GPU보다 훨씬 오래 걸립니다.` | 오류가 아니다. GPU가 있는 PC라면 [설치와 수업 전 준비](#설치와-수업-전-준비)의 GPU 확인 명령이 `12.8 True`를 내는지 본다 |

## 시험

```powershell
uv run python -B -m unittest discover -s tests
```

GPU와 Ollama 없이 돈다. 시험은 94개다. `tests/test_official_copy.py`의 두 시험은 `src/shared`의 파일이 저장소 14주차의 `shared` 패키지와 같은지 대조하고, `tests/test_harness.py`의 한 시험은 `SYSTEM_PROMPT`가 14주차 기준 봇과 같은지 대조한다. 이 폴더만 복사해 14주차 폴더가 없는 곳에서는 이 세 시험을 건너뛴다. 시험은 `data/`의 문항과 하네스도 읽으므로, 문항에 오류나 경고가 남아 있거나 `SYSTEM_PROMPT`·`postprocess()`를 고치면 기본 동작을 고정한 시험이 실패할 수 있다. 문항만 고쳤을 때는 `uv run ex01`로 먼저 확인한다.
