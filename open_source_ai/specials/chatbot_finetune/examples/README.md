# 원광대학교 소개 챗봇 과제 틀

챗봇 과제에서 원광대학교 소개 챗봇을 학습 데이터로 개선하는 틀이다. 학생은 `data/`의 학습 문항을 고치고(필요하면 `training.toml`의 학습 설정도) `uv run train "메모"`를 실행한다. 이 명령 하나가 LoRA 학습, GGUF 변환, Ollama 등록, 검증 문항과 공개 20문항 평가를 차례로 하고, 결과를 `runs/`에 run 하나로 기록한 뒤 바로 앞 run과 견준 결과를 보여 준다. 문항을 고쳐 다시 학습하기를 되풀이하면 `runs/`에 실험 기록이 쌓이고, 이 기록이 보고서의 실험 표가 된다.

챗봇 과제는 모두 이 틀로 한다(필수). [템플릿 저장소](https://github.com/gbox3d/wku-chatbot-template)에서 Use this template → Create a new repository로 자기 저장소를 만들고, 그 저장소를 clone한 폴더에서 [설치와 준비](#설치와-준비)부터 한다. 과제 규칙의 정본은 14주차 [과제 안내](https://github.com/gbox3d/teaching_repo/blob/main/open_source_ai/weeks/week14_chatbot_project/assignment_brief.md)와 [평가 명세](https://github.com/gbox3d/teaching_repo/blob/main/open_source_ai/weeks/week14_chatbot_project/evaluation_spec.md)다. 한 강의에서 첫 run 만들기 → 학습 문항 수정 → 재학습과 비교를 실습한다. 순서는 [특강 안내](https://github.com/gbox3d/teaching_repo/blob/main/open_source_ai/specials/chatbot_finetune/README.md)와 [실습지](https://github.com/gbox3d/teaching_repo/blob/main/open_source_ai/specials/chatbot_finetune/lab.md)에 있다.

## 한 바퀴

```text
data/의 학습 문항 고치기 → uv run check → uv run train "무엇을 바꿨는지" → 비교 읽기 → 다시 고치기
```

1. `data/train_questions.json`과 `data/train_answers.json`에서 문항을 더하거나 고치거나 뺀다. 문항 형식과 규칙은 [문항 작성 규칙](data/README.md)에 있다. 에폭·학습률 같은 학습 설정을 바꿔 볼 때는 `training.toml`을 고친다([학습 설정](#학습-설정)).
2. `uv run check`로 문항을 검사한다. 오류·경고 수, 학습에서 빠지는 문항, 학습 설정, 마지막 run 이후 바뀐 문항과 설정, 다음 run의 이름이 나온다.
3. `uv run train "무엇을 바꿨는지"`로 run 하나를 만든다. 따옴표 안의 글은 메모로 기록된다(예: `uv run train "unknown 문항 6개 더함"`).
4. 끝에 표시된 점수 변화를 읽고 상세 결과 파일을 연다. `uv run compare`로 두 run을 비교하면 터미널에 public 점수 요약이 나오고, 점수가 내린 문항의 질문·정답·두 응답은 `outputs/compare/`의 비교 파일에 쓰인다. 이를 보고 다음에 바꿀 문항을 정한다([실패 종류에서 다음 문항 정하기](#실패-종류에서-다음-문항-정하기)).

한 run에서는 한 가지만 바꾼다. 문항과 학습 설정도 따로 바꾼다. 여러 방향으로 한꺼번에 바꾸면 점수 차이가 어느 변화에서 왔는지 가를 수 없다.

## 고치는 곳

| 파일 | 고치는 때 |
|---|---|
| `data/train_questions.json`, `data/train_answers.json` | run마다. 이 과제의 주 작업이다 |
| `data/valid_questions.json`, `data/valid_answers.json` | 선택. 바꾸면 그 뒤 run의 valid 점수는 앞 run과 바로 견줄 수 없다(실험 표에 `*`가 붙는다) |
| `training.toml` | 선택. 에폭·학습률·rank·학습 길이 한도. 쓴 값은 run 기록에 남고, 기본값과 다른 값은 실험 표의 `학습 설정` 칸에 보인다([학습 설정](#학습-설정)) |
| `src/student_bot/__init__.py`의 `MODEL` 한 줄 | 제출할 때 한 번. 교수자가 내려받을 이름을 적는다([제출 안내](submission.md)) |

그 밖의 파일은 고치지 않는다. 하네스의 검색·시스템 지시·후처리도 그대로 둔다([하네스와 모델](#하네스와-모델)). 명령행 옵션과 `.env`는 없다. 명령 뒤에 적는 것은 `train`의 메모, `compare`·`chat`의 run 번호, `chat`에 줄 수 있는 Ollama 모델 이름뿐이다.

## 설치와 준비

uv, Git(2.37 이상, `git --version`으로 확인), Ollama를 먼저 설치한다. 그다음 이 폴더(이 틀로 만든 내 저장소의 루트)에서 다음을 한 번 실행한다.

```powershell
uv sync --locked
uv run prepare
```

`uv sync --locked`는 `uv.lock`에 적힌 버전 그대로 의존성(CUDA용 torch, transformers, peft 등)을 `.venv/`에 설치한다. Python 기준 버전은 3.12다(`.python-version`). 이 폴더를 다른 곳에 복사해 쓸 때는 숨김 파일 `.python-version`·`.gitignore`와 `uv.lock`을 함께 복사하고 `.venv/`는 뺀 뒤 `uv sync --locked`를 다시 실행한다.

`uv run prepare`는 네 단계를 차례로 한다. 인터넷, Git, 실행 중인 Ollama가 필요하다. 끝난 단계는 건너뛰므로 중간에 끊겨도 다시 실행하면 이어진다.

| 단계 | 하는 일 |
|---|---|
| `[1/4] 기본 모델 받기` | `Qwen/Qwen2.5-0.5B-Instruct`를 고정한 revision으로 `models/Qwen2.5-0.5B-Instruct/`에 받는다 |
| `[2/4] GGUF 변환기 받기` | 7주차와 같은 commit의 llama.cpp 변환기를 `tools/llama.cpp/`에 받는다 |
| `[3/4] 학습 전 모델을 GGUF로 바꿔 등록` | 기본 모델을 `outputs/wku-base/wku-base.gguf`로 바꿔 Ollama에 `wku-base`로 등록한다 |
| `[4/4] 기준 모델 평가와 기록` | 학습 전 모델을 검증 문항과 공개 20문항으로 재서 `runs/run-00/`에 기록한다. 학습한 run은 이 기록과 견준다 |

평가 중에는 문항을 마칠 때마다 점 하나를 표시하고 세트별 평균과 오류 수를 출력한다. 문항별 정답·응답·실패 분석은 `runs/run-00/README.md`에서 읽는다.

끝에 `준비 완료: wku-base`, `상세 결과: runs/run-00/README.md`, `다음: uv run check`가 나오면 준비가 끝난 것이다. `runs/run-00/`이 이미 있으면 `기존 기록 사용: runs/run-00/`를 표시한다.

기준은 NVIDIA GPU, VRAM 8GB다. 설치를 마친 뒤 학습 환경이 GPU를 잡는지 본다.

```powershell
uv run python -c "import torch; print(torch.version.cuda, torch.cuda.is_available())"
```

`12.8 True`가 나와야 한다. GPU가 있는 PC에서 `12.8 False`가 나오면 `nvidia-smi`로 GPU와 드라이버를 확인한다. GPU를 찾지 못해도 `train`은 멈추지 않고 CPU에서 float32로 훨씬 느리게 학습한다.

## 명령

| 명령 | 하는 일 | 필요한 것 |
|---|---|---|
| `uv run prepare` | 처음 한 번. 기본 모델·변환기 받기, `wku-base` 등록, 기준 기록 `run-00` | 인터넷, Git, 실행 중인 Ollama |
| `uv run check` | 세 문항 세트(`train`·`valid`·`public`)와 `training.toml` 검사, 근거 문서별 사실 수, 학습 예시 수와 제외된 문항, 학습 설정, 첫 학습 예시, 마지막 run 이후 바뀐 문항과 학습 설정, 다음 run 이름 | 없음(GPU와 Ollama 없이 돈다) |
| `uv run train "메모"` | run 하나. 학습 → 병합 → GGUF 변환 → 등록 → 평가 → `runs/`에 기록 → 앞 run과 비교 | GPU(VRAM 8GB 기준), 실행 중인 Ollama |
| `uv run compare` | 마지막 두 run의 public 점수를 견주고 문항별 차이를 `outputs/compare/run-AA-run-BB.md`에 쓴다. `uv run compare 3`은 run-03과 그 앞 run을, `uv run compare 1 3`은 run-01과 run-03을 견준다 | 없음(기록 파일만 읽는다) |
| `uv run chat` | 마지막 run의 모델과 대화한다. `uv run chat 2`는 run-02의 모델과, `uv run chat <Ollama 모델 이름>`은 그 모델과 대화한다 | 실행 중인 Ollama |
| `uv run verify` | 제출 전 확인. 하네스의 `MODEL`(내려받은 모델)로 검증 문항과 공개 20문항을 다시 재고 run 기록과 대조한다 | 실행 중인 Ollama, 내려받은 모델 |

명령은 `pyproject.toml`이 있는 이 폴더에서 실행한다. run 번호는 `3`, `03`, `run-03` 가운데 어느 꼴로 적어도 된다.

`pyproject.toml`의 `[project.scripts]`가 명령 이름을 [botkit/commands.py](src/botkit/commands.py)의 함수에 연결한다. `[build-system]`의 `uv_build`는 `src/`의 세 패키지(`[tool.uv.build-backend]`의 `module-name`에 적은 `botkit`·`shared`·`student_bot`)를 가상 환경에 설치하고, 이때 명령도 함께 설치된다. scripts나 `module-name`을 바꾸면 `uv sync`를 다시 실행해야 하지만 과제에서는 `pyproject.toml`을 고치지 않는다. `data/`의 문항만 고쳤다면 같은 명령을 다시 실행하면 된다. 프로젝트 구조는 별도의 빈 위치에서 `uv init --package --python 3.12 --vcs none <이름>`으로 새 프로젝트를 만들어 `.python-version`, `pyproject.toml`, `src/`를 이 폴더와 견줘 본다.

`uv run chat`은 `나> ` 뒤에 질문을 받아 하네스의 `answer()`로 응답을 만들고 `AI> ` 뒤에 응답 JSON을 보여 준다. 빈 줄은 건너뛰고 `/bye`나 Ctrl+C로 끝낸다. 이전 대화는 모델에 보내지 않으므로 질문마다 따로 답한다. 모델이 응답 형식을 지키지 못하면 모델이 쓴 글 대신 `응답 오류: …`가 나오며, 모델이 쓴 글은 run 기록의 `응답`에서 본다.

## train의 단계와 출력

`train`은 현재 문항으로 run 하나를 만들고 여섯 단계의 진행을 표시한다.

```text
[1/6] 문항 검사와 학습 예시 만들기
[2/6] LoRA 학습
[3/6] 병합
[4/6] GGUF 변환 (f16)
[5/6] Ollama 등록: wku-run-01
[6/6] 평가와 기록: valid, public
```

`[1/6]`에서 이 run에 쓸 `training.toml`의 학습 설정을 한 줄로 보여 준다. 학습 중에는 step 진행 막대를 보고, 끝나면 걸린 시간과 평균 loss를 읽는다. 평가 중에는 문항이 끝날 때마다 점이 하나씩 찍히며 세트별 평균과 오류 수가 나온다. 문항 오류·제외 사유와 실행에 필요한 경고도 표시된다.

마지막에는 run 이름, valid·public 점수와 이전 run 대비 변화, 상세 결과 파일, 비교·대화 명령이 나온다. 평가 문항이 달라졌으면 점수 옆에 `평가 문항 변경`을 표시한다.

문항별 정답·응답·실패 분석은 `runs/run-NN/README.md`에, 전체 응답과 채점 결과는 `result.json`에 있다. `runs/README.md`의 실험 표에는 run별 메모와 점수가 쌓인다. 실패 종류 표는 잃은 점수를 형식 오류, 거절 오류, 사실 누락, 출처 누락 등으로 나눠 보여 준다.

두 run을 자세히 비교하려면 다음 명령을 실행한다.

```powershell
uv run compare 1 2
```

`compare`는 public(14주차 공개 20문항)만 견준다. 공개 문항은 기준 확인용이고 최종 평가는 같은 형식의 비공개 문항으로 한다. valid 점수는 `train`의 마지막 출력과 실험 표에서 본다. 터미널에는 바뀐 학습 문항, public의 전체·범주별 점수와 오름·내림 문항 수가 나온다. 두 run의 학습 설정이 다르면 `학습 설정: epochs 3 → 5`처럼 그 차이도 나온다. 문항별 내용은 마지막 줄에 표시한 `outputs/compare/run-01-run-02.md`에 마크다운으로 쓴다. 점수가 내린 문항에는 질문·정답과 두 run의 응답이 붙고, 오른 문항은 한 줄씩 적힌다. 같은 두 run을 다시 비교하면 이 파일을 덮어쓴다. 질문이나 정답이 바뀐 평가 문항은 문항별 비교에서 빼고 그 수를 알린다. 평가 중에 Ctrl+C로 멈추면 그 run은 기록되지 않으며 다시 실행한 `train`이 같은 번호로 시작한다.

## run 기록

```text
runs/
├─ README.md        실험 표. train이 run을 기록할 때마다 다시 만든다
├─ run-00/          학습 전 모델(wku-base)의 기준 기록. prepare가 만든다
└─ run-01/
   ├─ README.md     모델 카드. 학습 정보, 점수, 실패 종류 표, 실패한 문항
   ├─ result.json   전체 결과. 문항마다 질문·정답·응답·점수·오류, 학습 설정, GGUF sha256
   └─ data/         이 run을 시작할 때의 학습·검증 문항 사본
```

실험 표는 run마다 한 줄이다.

| 열 | 내용 |
|---|---|
| run, 메모 | run 폴더 링크와 `train` 뒤에 적은 메모 |
| 학습 문항, 학습 예시 | 학습 문항 수와, 제외된 문항을 빼고 학습에 쓴 예시 수 |
| 바뀐 학습 문항 | 바로 앞 run과 견준 변화. `+n`은 더함, `-n`은 뺌, `고침 n`은 질문이나 정답을 고친 문항 수 |
| 학습 설정 | `training.toml`의 값 가운데 과제 틀의 기본값과 다른 것(예: `epochs 5`). 모두 기본값이면 `기본값` |
| loss | 학습의 평균 loss |
| valid, public | 세트의 전체 평균(100점 만점). 뒤의 `*`는 앞 run과 그 세트의 문항이 달라 바로 견줄 수 없다는 표시다 |

표 아래에는 세트·범주(fact, composite, unknown)별 평균이 run마다 한 줄씩 있다.

`runs/`는 커밋한다. 무엇을 바꿨을 때 점수가 어떻게 변했는지가 run마다 남으므로, 보고서의 실험 표와 공개 평가 결과(14주차 과제 안내의 [제출물](https://github.com/gbox3d/teaching_repo/blob/main/open_source_ai/weeks/week14_chatbot_project/assignment_brief.md#제출물) 4번)로 쓴다. 기록 파일은 직접 고치지 않고 기록 폴더도 지우지 않는다. run 번호는 `runs/`에 있는 가장 큰 번호의 다음이라, 마지막 run 폴더를 지우면 다음 run이 그 번호를 다시 쓴다. 기록은 LF 줄바꿈으로 쓰므로 어느 PC에서 만들어도 같은 파일이 된다.

`compare`의 비교 파일은 `outputs/compare/`에, 학습한 모델의 파일은 `outputs/wku-run-NN/`에 있다. `train.jsonl`(학습 예시), `adapter/`(LoRA 어댑터), `wku-run-NN.gguf`, `Modelfile`이다. `.venv/`, `models/`, `tools/llama.cpp/`, `outputs/`는 실행하면 생기는 것이라 커밋하지 않으며, 이 폴더의 `.gitignore`가 막는다.

## 실패 종류에서 다음 문항 정하기

실패 종류마다 바꿔 볼 학습 문항이 다르다.

| 실패 종류 | 뜻 | 바꿔 볼 학습 문항 |
|---|---|---|
| 형식 오류 | 응답이 JSON 세 키(`answers`, `sources`, `abstain`)를 지키지 않았다 | 그 질문과 닮은 모양의 문항. 학습 예시 수가 너무 적지 않은지 본다 |
| 답변 불가인데 답함 | 참고 자료에 없는 것을 지어냈다 | 주제가 다른 `unknown` 문항(실시간·개인 정보, 익숙한 주제에서 자료에 없는 세부) |
| 답할 수 있는데 거절 | 자료에 있는 사실을 거절했다 | 그 문서의 사실을 묻는 `fact` 문항. `unknown` 비율이 너무 높지 않은지 본다 |
| 사실 누락·불필요한 답 | 다른 사실을 골랐거나 일부만 답했다 | 같은 사실을 다른 문장으로 묻는 문항, 여러 사실을 함께 묻는 `composite` 문항 |
| 출처 누락·불필요한 출처 | 답은 맞았지만 근거 문서가 틀렸다 | 근거 문서가 둘 이상인 `composite` 문항 |
| 시간 초과·실행 오류 | 문항이 아니라 실행 환경의 문제다 | 문항을 바꾸지 않는다. [막히는 곳](#막히는-곳)을 본다 |

표는 방향만 적은 것이고, 바꾼 문항이 통했는지는 run을 다시 만들어 확인한다. 문항을 더하는 것 말고도, 점수가 내린 문항과 관련된 학습 문항의 질문이나 별칭을 고칠 수 있다. 앞 run에서 더한 문항 묶음을 빼고 run을 하나 더 만들면 그 묶음이 점수에 준 영향을 따로 볼 수 있다.

같은 문항과 같은 설정으로 다시 학습해도 결과가 조금씩 달라진다([기준 PC 실측](#기준-pc-실측)). 한두 문항의 점수 차이를 개선으로 단정하지 않고, 범주 평균과 여러 run의 흐름을 함께 본다. 예시 문항으로 얻은 점수를 읽는 법은 [문항 작성 규칙](data/README.md#예시-데이터를-읽을-때-알아-둘-점)에 있다.

## 하네스와 모델

하네스는 모델 앞뒤의 코드다. [student_bot](src/student_bot/__init__.py) 한 파일이 질문을 받아 검색 → 메시지 만들기 → 모델 호출 → 후처리 순서로 응답을 만든다. 응답 계약, 시스템 지시, 검색, 요청 값은 14주차 기준 봇과 같고 임베딩 모델을 쓰지 않는다.

| 함수 | 하는 일 |
|---|---|
| `retrieve(question)` | 참고 자료 문서 5개 가운데 질문과 낱말·두 글자 조각이 많이 겹치는 `TOP_K`(3)개를 고른다 |
| `messages(question, documents)` | 시스템 지시와, 질문·문서를 담은 JSON으로 모델에 보낼 대화를 만든다 |
| `postprocess(content)` | 모델이 쓴 글을 JSON으로 읽어 응답으로 돌려준다. 읽지 못하면 원문을 그대로 돌려준다 |
| `answer(question)` | `retrieve` → `messages` → Ollama `/api/chat` 요청 → `postprocess` 순서로 부른다 |

학습 예시도 이 파일의 `retrieve`와 `messages`로 만든다. 학습 때와 평가 때 모델이 같은 모양의 입력을 받게 하려는 것이다. 그래서 하네스를 고치면 모델이 받는 입력이 달라져, 학습 문항과 설정을 바꿔 견주는 run 비교가 성립하지 않는다. run 기록마다 하네스 파일의 sha256 앞 12자리가 남는다. `MODEL` 줄은 값을 비우고 계산하므로 `MODEL`만 바꾼 하네스는 같은 값이 나온다.

`MODEL`은 교수자가 내려받아 채점할 모델의 이름이다. `train`·`chat`은 이 값을 쓰지 않고 run마다 정한 이름(`wku-run-NN`)을 하네스에 끼워 넣고, `compare`는 기록 파일만 읽는다. `MODEL`을 쓰는 것은 `verify`와 채점이다. 기본값 `"wku-base"`는 제출할 때 내려받을 이름으로 바꾼다.

채점하는 프로세스는 정답을 들고 있으므로 하네스를 import하지 않는다. 하네스의 `answer()`는 채점기가 따로 띄운 워커 프로세스([botkit/worker.py](src/botkit/worker.py)) 안에서만 부르고, 워커에는 질문 문자열만 전달된다.

## 학습 설정

학습과 병합은 7주차 `ex03`·`ex05`와 같은 순서다. 학생이 바꿀 수 있는 네 값은 루트의 `training.toml`에 있고, 나머지 값은 [botkit/training.py](src/botkit/training.py)에 있다. `check`와 `train`이 `training.toml`을 검사하고, `train`이 쓴 값은 run 기록의 `training`에 남는다.

| `training.toml` | 기본값 | 뜻 |
|---|---|---|
| `epochs` | 3 | 학습 예시 전체를 보는 횟수. step 수는 올림(학습 예시 수 / 4) × `epochs`이고 학습 시간도 그만큼 는다 |
| `learning_rate` | 2e-4 | 한 step에 가중치를 고치는 크기 |
| `rank` | 16 | LoRA rank. `lora_alpha`는 그 두 배다. 크면 어댑터가 커지고 GPU 메모리가 더 든다 |
| `max_length` | 1024 | 학습 예시 하나의 토큰 한도. 넘는 예시가 있으면 학습을 멈춘다. 올리면 GPU 메모리가 더 든다 |

한 줄에 `이름 = 값` 하나씩 적고 네 값을 모두 둔다. `epochs`·`rank`·`max_length`는 1 이상의 정수, `learning_rate`는 0보다 큰 수다. [기준 PC 실측](#기준-pc-실측)은 기본값으로 잰 것이므로 값을 바꾸면 시간과 VRAM이 달라진다.

7주차와 다른 값은 다음과 같다.

| 값 | 7주차 | 이 틀 | 이유 |
|---|---|---|---|
| 학습 길이 한도 | 256 | 1024(`max_length`) | 검색 문서 3개가 든 학습 예시가 기준 PC에서 600~758토큰이었다 |
| dtype | float32 | bfloat16(CUDA일 때) | 8GB GPU에서 메모리를 줄인다 |
| gradient checkpointing | 없음 | 사용(CUDA일 때) | 중간 계산을 다시 해서 메모리를 줄인다 |
| rank, 대상 층 | 8, q·v | 16(`rank`), 7개 선형층 | 형식과 답 고르기를 함께 학습한다 |
| 학습률 | 5e-4 | 2e-4(`learning_rate`) | LoRA에서 흔히 쓰는 값으로 정했다. 두 값을 비교해 재지는 않았다 |
| 누적(`gradient_accumulation_steps`) | 2 | 4 | 학습 예시 4건마다 가중치를 한 번 고친다 |
| 학습량 | step 수 고정(`STEPS = 30`) | `epochs = 3` | 학습 문항을 늘리면 step 수가 함께 늘어난다 |
| 패딩 | 없음 | 64토큰 단위(`pad_to_multiple_of=64`) | 길이가 제각각인 예시로 step을 많이 돌리면 GPU 메모리 조각이 쌓인다 |
| 병합 | 학습과 같은 장치(CUDA면 GPU) | CPU float32 | 학습과 같은 프로세스에서 이어서 하므로 GPU 메모리와 겹치지 않게 한다 |

batch 1, seed 42, 정답(assistant) 토큰만 loss에 쓰는 점, 한도를 넘는 학습 예시를 자르지 않고 멈추는 점은 7주차와 같다. GGUF 변환은 7주차와 같은 llama.cpp commit(`ccd360f060a0f17b87ee0d4c5d91ee84cfdff484`)의 `convert_hf_to_gguf.py`를 이 프로젝트의 Python으로 실행한다. 기본 모델은 Hugging Face revision `7ae557604adf67be50417f59c2c2f167def9a775`로 고정했다. 등록에 쓰는 `Modelfile`은 `FROM ./<이름>.gguf`와 `PARAMETER temperature 0` 두 줄이다. 시스템 지시는 하네스가 요청마다 보내므로 `SYSTEM`은 넣지 않는다.

## 기준 PC 실측

Windows 11, Intel Core Ultra 9 285, RTX 5060 8GB에서 Python 3.12.13과 이 폴더의 lock(torch 2.11.0+cu128, transformers 4.57.6, peft 0.18.1, accelerate 1.15.0)으로, 기본 학습 설정에서 잰 값이다. 다른 PC에서는 수업 전에 다시 잰다.

| 항목 | 값 | 잰 날, Ollama |
|---|---|---|
| `uv sync --locked` | 처음 설치할 때 약 4.3GB를 받았다. 설치된 `.venv`는 4.4GB | 2026-12-03 |
| 기본 모델과 변환기 받기 | `models/` 954MB, `tools/llama.cpp/` 7.6MB. 받기·변환·등록을 합쳐 2분 32초였다(받는 시간은 회선에 따라 다르다) | 2026-12-03, 0.40.17 |
| `uv run prepare`(모델과 변환기를 받아 둔 상태) | 60초. f16 GGUF 변환(994MB), 등록, 기준 기록 | 2026-12-04, 0.40.21 |
| `uv run train`(학습 문항 40개, 학습 예시 39건) | 명령 전체 85초. 600~758토큰, 30 step, 학습 34.9초(모델 읽기 포함), 병합 20.5초, GGUF 변환 14.9초(994MB), 등록 1.6초, 나머지는 40문항 평가와 기록. GPU 최대 할당 2,485MiB, 최대 예약 3,998MiB | 2026-12-04, 0.40.21 |
| `uv run train`(학습 문항 48개, 학습 예시 47건) | 명령 전체 90초. 36 step | 2026-12-04, 0.40.21 |
| `uv run verify` | 40문항에 12초 | 2026-12-04, 0.40.21 |
| GPU 없이 학습(`CUDA_VISIBLE_DEVICES=-1`로 GPU를 숨기고 학습 단계만 실행) | 30 step에 282.6초(float32, CPU) | 2026-12-03 |

자기 PC의 값은 `train`이 찍는 `학습 n초 (모델 읽기 포함)`, `병합 n초`, `GGUF 변환 n초: n MB`, `Ollama 등록 n초`, `GPU 최대 할당 메모리: n MiB`, `GPU 최대 예약 메모리: n MiB` 줄에서 읽는다. 예약이 할당보다 훨씬 크면 메모리 조각이 쌓인 것이다.

기준 PC에서 확인한 것과 확인하지 않은 것을 나눠 적는다.

- 확인함: Ollama 0.40.17은 병합한 safetensors 폴더를 바로 등록하지 못했다. 그래서 GGUF로 바꿔 등록한다.
- 확인함: 같은 예시 문항과 같은 설정으로 세 번 학습했을 때 평균 loss가 0.1184, 0.1193, 0.1192로 조금씩 달랐다. 점수도 run마다 조금씩 흔들릴 수 있다.
- 확인하지 않음: 실습실 PC(다른 GPU)에서의 시간·VRAM, 학습 문항을 크게 늘렸을 때(step이 많을 때)의 시간·VRAM.
- 확인하지 않음: macOS(MPS), Ollama의 다른 버전, 기본 모델을 바꿨을 때의 동작.

## 디스크 정리

run 하나마다 `outputs/wku-run-NN/`에 약 1GB(GGUF 994MB, 어댑터 35MB)가 남고, Ollama도 같은 크기의 사본을 자기 저장소에 둔다. 실행 중에는 병합 폴더 약 2GB가 더 들고 변환이 끝나면 지워진다. 그래서 `train`은 디스크 여유가 4GB보다 적으면 시작하지 않는다. 쓰지 않는 run의 모델은 다음처럼 지운다.

```powershell
ollama rm wku-run-03
Remove-Item -Recurse -Force outputs/wku-run-03
```

`runs/`의 기록과 `wku-base`는 남긴다. 기록이 남으므로 `compare`는 그대로 되지만, 모델을 지운 run과는 `chat`을 할 수 없다. 제출할 run의 모델은 올리기 전에 지우지 않는다.

## 제출

제출 방식의 정본은 14주차 과제 안내의 [제출물](https://github.com/gbox3d/teaching_repo/blob/main/open_source_ai/weeks/week14_chatbot_project/assignment_brief.md#제출물)이다. 모델은 Hugging Face나 Ollama(ollama.com)에 올려 교수자가 내려받게 하고, 과제 틀로 만든 자기 저장소는 GitHub URL과 commit ID로 낸다. 마감은 강좌 공지를 따른다. 순서는 [제출 안내](submission.md)에 있다.

1. 낼 run을 고른다. GGUF 파일은 `outputs/wku-run-NN/wku-run-NN.gguf`이고, 대조 값(GGUF sha256)과 모델 카드는 `runs/run-NN/`에 있다.
2. GGUF와 모델 카드를 Hugging Face나 Ollama에 올린다.
3. 하네스의 `MODEL`을 내려받을 이름으로 바꾸고 `ollama pull`로 받은 뒤 `uv run verify`로 같은 파일, 같은 점수인지 확인한다.
4. 이 상태로 commit·push하고 commit ID를 적는다.

## 막히는 곳

증상은 화면에 나오는 문구이거나 보이는 현상이다. `…`는 실행마다 달라지거나 줄인 부분이다.

| 증상 | 확인할 것 |
|---|---|
| `error: Failed to spawn: train`(`program not found`) | 이 폴더가 아닌 곳에서 실행했다. `pyproject.toml`이 있는 폴더로 옮긴다 |
| `ollama 명령을 찾지 못했습니다. …` 또는 `git 명령을 찾지 못했습니다. …` | Ollama나 Git이 설치되지 않았거나 설치 뒤 터미널을 새로 열지 않았다 |
| `Ollama에 연결하지 못했습니다(…). Ollama를 켠 뒤 다시 실행하세요.` | Ollama가 꺼져 있다. 켠 뒤 다시 실행한다 |
| `기본 모델이나 GGUF 변환기가 없습니다. 먼저 uv run prepare를 실행하세요.` | 준비가 끝나지 않았다. `uv run prepare`는 끊긴 곳부터 이어서 한다 |
| `기본 모델을 다 받지 못했습니다. 인터넷 연결을 확인하고 uv run prepare를 다시 실행하세요.` | `[1/4]` 기본 모델 받기가 끊겼다. 인터넷 연결을 확인하고 다시 실행한다 |
| `… 폴더가 있지만 받다 만 상태입니다. …` 또는 `변환기를 ccd360f로 맞추지 못했습니다. …` | 변환기 받기가 끊겼다. 안내 문장대로 `Remove-Item -Recurse -Force tools/llama.cpp`로 폴더를 지우고 `uv run prepare`를 다시 실행한다. 지우고 다시 해도 같으면 Git이 2.37보다 오래된 것이므로 Git을 새로 설치한다 |
| `오류를 고친 뒤 다시 실행하세요. …` | 학습 문항 검사 오류다. 위에 나온 `[문항 id]` 줄을 고치고 `uv run check`로 확인한다 |
| `valid 문항의 오류를 고친 뒤 다시 실행하세요. …` | 검증 문항을 고치다 생긴 오류다. `uv run check`의 `[valid]` 줄 아래를 본다 |
| `… 파일을 JSON으로 읽지 못했습니다. 쉼표·따옴표와 저장 인코딩(BOM 없는 UTF-8)을 확인하세요. …` | 문항 파일의 쉼표·따옴표가 틀렸다. 마지막 문항 줄 끝에는 쉼표가 없어야 한다. BOM을 붙여 저장했을 때도 같은 문구가 나온다 |
| `학습 설정 파일 training.toml이 없습니다. …` | `training.toml`을 지웠거나 옮겼다. 과제 틀에서 다시 복사한다 |
| `training.toml을 읽지 못했습니다. …` | 한 줄에 `이름 = 값` 하나씩 적지 않았다. 문구 끝의 `at line n`이 틀린 줄이다 |
| `training.toml에는 epochs, learning_rate, rank, max_length 네 값을 적어야 합니다. …` | 값 이름을 잘못 적었거나(`epoch` 등) 지웠다. 뒤에 빠진 값과 모르는 값이 나온다 |
| `training.toml의 … 여야 합니다: …` | 값이 0 이하이거나, 정수 자리에 소수나 따옴표 친 값을 적었다 |
| `한도보다 긴 학습 예시가 있습니다. …` | 학습 예시 하나가 `max_length`(기본 1024)토큰을 넘었다. 질문이나 정답이 너무 긴 학습 문항을 줄이거나 `training.toml`의 `max_length`를 올린다(GPU 메모리가 더 든다). 하네스를 고쳤다면 되돌린다 |
| `디스크 여유 공간이 4GB보다 적습니다. …` | 쓰지 않는 run의 모델을 지운다([디스크 정리](#디스크-정리)) |
| `실패한 명령: …` | 외부 도구(git, ollama, 변환기)가 실패했다. 바로 위에 그 도구가 남긴 출력이 있다 |
| `하네스에 MODEL = "이름" 줄이 없습니다. …`, `하네스에 문법 오류가 있습니다: …`, `하네스(src/student_bot/__init__.py)를 불러오지 못했습니다. …` | 하네스 파일을 고치다 생긴 오류다. 표시된 줄이나 바로 위에 나온 오류를 고친다 |
| `경고: 평가 뒤 Ollama에 올라가 있는 모델 목록에 지정한 모델이 없습니다: …` | 하네스가 끼워 넣은 이름 대신 다른 모델을 불렀다. 하네스를 고쳤다면 되돌린다 |
| `Ollama가 모델을 내리지 못했습니다: …` | 다른 터미널의 `chat`·`train`·`verify`가 모델을 쓰고 있다. 끝낸 뒤 다시 실행한다 |
| `평가를 멈췄습니다. run-NN 기록은 남기지 않았습니다. …` | 평가 중에 Ctrl+C를 눌렀다. `uv run train`을 다시 실행하면 같은 번호로 처음부터 한다 |
| `run 기록이 없습니다: …. 있는 run: …` | `compare`나 `chat`에 준 번호의 run이 없다. 뒤에 나온 목록에서 고른다 |
| `비교할 run이 둘 이상 있어야 합니다. …` | 기록된 run이 하나뿐이다. `uv run train`으로 run을 하나 더 만든다 |
| `Ollama에 wku-run-NN 모델이 없습니다. …` | `chat`으로 부른 run의 모델을 지웠다. 다른 run을 고른다 |
| `chat`에서 `응답 오류: ValueError: 응답에는 answers, sources, abstain 세 키만 있어야 합니다.` | 모델이 응답 형식을 지키지 못했다. 모델이 쓴 글은 run 기록의 `응답`에서 본다 |
| 학습 step 시간이 점점 늘어남(오류 없음) | VRAM이 넘쳐 시스템 메모리를 쓰고 있다. 다른 프로그램의 GPU 사용을 줄인다 |
| `NVIDIA GPU(CUDA)를 찾지 못해 cpu로 학습합니다. GPU보다 훨씬 오래 걸립니다.` | 오류가 아니다. GPU가 있는 PC라면 [설치와 준비](#설치와-준비)의 GPU 확인 명령이 `12.8 True`를 내는지 본다 |

`verify`에서 나오는 문구는 [제출 안내의 막히는 곳](submission.md#막히는-곳)에 있다.

## 시험

```powershell
uv run python -B -m unittest discover -s tests
```

GPU와 Ollama 없이 돈다. 시험은 127개다. `tests/test_official_copy.py`의 두 시험과 `tests/test_harness.py`의 한 시험은 14주차 원본과 대조하므로, 14주차 폴더가 없는 곳(이 틀로 만든 저장소)에서는 이 세 시험을 건너뛴다. `tests/test_data.py`의 `ShippedDataTests`는 `data/`의 문항을 읽어 검사를 통과하는지 보므로, 문항을 크게 바꾸면 실패할 수 있다. 일부 시험은 `training.toml`을 읽으므로 이 파일이 틀려도 실패한다. 문항과 설정은 `uv run check`로 확인한다.
