# 특강: 기말 챗봇 파인튜닝(데이터로 점수 올리기)

14주차 원광대학교 소개 챗봇을 학습 데이터로 개선하는 과제 틀(`examples/`)의 사용법을 한 강의에서 익히는 특강이다. 챗봇 과제는 모두 이 과제 틀로 한다(필수). 7주차 LoRA와 14주차 채점기를 배운 뒤에 듣는다. 학생은 `examples/data/`의 학습 문항을 고치고(필요하면 `examples/training.toml`의 학습 설정도) `uv run train "메모"`를 실행한다. 이 명령이 LoRA 학습, GGUF 변환, Ollama 등록, 검증 문항과 공개 20문항 평가를 하고, 결과를 `runs/`에 run 하나로 기록한 뒤 바로 앞 run과 견준다. 학습·변환·등록·채점은 과제 틀의 라이브러리 `botkit`이 맡고, 채점에는 14주차 채점기를 그대로 쓴다.

## 강의 영상 바로가기

더빙 없이 영어·중국어(간체)·한국어 자막과 배경음악으로 만든 특강 영상이다. 재생 설정(CC)에서 자막 언어를 바꿀 수 있다.

- [특강 — 기말 챗봇 파인튜닝: 데이터로 점수 올리기 (YouTube)](https://youtu.be/kLlR9KbAx4M)
- [전체 재생목록 — 오픈소스 AI 응용 (Open Source AI) 강의 (YouTube)](https://www.youtube.com/playlist?list=PLTTGRK2gBKCQ)

## 목표

- 예시 데이터로 첫 run을 만들고 학습 전 기준 기록과 비교한다.
- 실패 종류 하나를 겨냥해 학습 문항을 바꾸고, 다음 run의 점수와 응답 변화를 설명한다.
- 제출할 run을 고르고 모델을 올린 뒤 `verify`로 기록과 대조한다.

## 강의 흐름

| 순서 | 활동 | 명령·자료 |
|---|---|---|
| 1 | 예시 데이터 검사와 첫 run 만들기 | `check`, `train "예시 문항 그대로"` |
| 2 | 실패한 문항의 정답·실제 응답·근거 문서 읽기 | `runs/run-01/README.md`, `chat 1` |
| 3 | 학습 문항을 한 방향으로 고치고 다시 학습하기 | `check`, `train "바꾼 내용과 이유"` |
| 4 | 두 run을 비교하고 다음 실험 정하기 | `compare 1 2` |
| 5 | 제출할 run과 모델 확인하기 | [제출 안내](examples/submission.md), `verify` |

실습 순서는 [실습지](lab.md)에, 수업 전 준비(`uv sync --locked`와 `uv run prepare`)는 [과제 틀 안내](examples/README.md#설치와-준비)에 있다. 의존성과 모델은 수업 전에 받아 둔다.

한 강의에서 첫 run과 수정한 run을 비교하는 과정까지 익힌다. 수업 뒤에는 같은 바퀴를 반복하며 챗봇 과제의 실험 기록을 쌓는다. 한 run에서는 한 가지만 바꾼다. 여러 가지를 한꺼번에 바꾸면 점수 차이가 어느 변화에서 왔는지 가를 수 없다.

학생이 고치는 곳은 `data/`의 학습 문항과, 필요하면 `training.toml`의 학습 설정(에폭·학습률·rank·학습 길이 한도)이다. 제출할 때 하네스의 `MODEL` 한 줄을 내려받을 이름으로 바꾸고, 하네스의 나머지는 그대로 둔다. 명령행 옵션과 `.env`는 없고, 명령 뒤에 적는 것은 `train`의 메모, `compare`·`chat`의 run 번호, `chat`에 줄 수 있는 Ollama 모델 이름뿐이다. 명령과 출력은 [과제 틀 안내](examples/README.md#명령)에, 오류 문구별로 볼 곳은 같은 문서의 [막히는 곳](examples/README.md#막히는-곳)에 있다.

## 과제 틀의 배포

과제 틀은 `examples/` 폴더 하나이고, 이 폴더만 복사해도 실행된다. 학생에게는 이 폴더를 옮긴 GitHub 템플릿 저장소 <https://github.com/gbox3d/wku-chatbot-template>로 나눠 준다. 학생은 템플릿 저장소의 Use this template → Create a new repository로 자기 저장소를 만들어 쓰고, 고친 학습 문항을 그 저장소에 커밋한 뒤 그 저장소의 URL과 commit ID를 제출한다. `runs/`의 run 기록은 커밋하지 않고(과제 틀의 `.gitignore`가 막는다) 보고서에 정리해 낸다. 교재의 `examples/`를 고치면 템플릿 저장소에도 같은 내용을 올린다.

실습실 PC에는 수업 전에 템플릿 저장소를 ZIP으로 받아 풀고 `prepare`까지 끝낸 폴더를 둔다([조교 안내](../../ta_setup_guide.md)). 학생은 특강 실습을 그 폴더에서 하고, 수업이 끝나면 그 폴더의 `data/`와 `runs/`를 복사해 간다. 공용 PC에는 GitHub 로그인을 남기지 않는다. 이어 갈 PC에서 과제 틀로 만든 자기 저장소를 clone하고, 복사해 온 두 폴더를 그 안에 넣어 commit·push한다. 올라가는 것은 `data/`이고 `runs/`는 그 폴더에 남는다([제출 안내](examples/submission.md#5-저장소를-github에-올리기)). 그다음 그 폴더에서 `uv sync --locked`와 `uv run prepare`를 실행해 이어 간다. `runs/run-00/`이 이미 있으므로 `prepare`는 기준 기록을 다시 재지 않는다. 실습실에서 학습한 run의 모델을 낼 수도 있으면 커밋되지 않는 `outputs/wku-run-NN/`도 복사해 가서 같은 자리에 넣고, 그 폴더에서 `ollama create wku-run-NN -f Modelfile`로 다시 등록한다.

`runs/`와 `_forAI/`는 `examples/.gitignore`가 막으므로 교재 저장소, 템플릿 저장소, 학생 저장소 어디에도 커밋되지 않는다. 교재의 `examples/`를 실행해 만든 run 기록도 교재에 섞이지 않는다.

## 폴더 구성

```text
chatbot_finetune/
├─ README.md, lab.md, slides.md, slides_en.md
└─ examples/                  과제 틀. uv 프로젝트 하나이고 이 폴더만 복사해도 실행된다
   ├─ pyproject.toml, uv.lock, .python-version, .gitignore, .gitattributes(LF 줄바꿈)
   ├─ LICENSE                 저작권 안내. 과제 틀로 챗봇 과제 저장소를 만들어 쓰는 것을 허용한다
   ├─ README.md               과제 틀 안내(학생용). 한 바퀴, 고치는 곳, 설치와 준비, 명령과 출력, run 기록과 보고서, 막히는 곳
   ├─ evaluation.md           평가 방법. 성적 항목, AI 질의응답 평가의 순서와 문항 점수, 보고서 평가 항목
   ├─ submission.md           제출 안내. 모델 카드, 모델 올리기(Hugging Face·Ollama), verify, 저장소를 GitHub에 올리기
   ├─ data/                   학생이 고치는 문항
   │  ├─ README.md            문항 형식과 작성 규칙
   │  ├─ train_questions.json, train_answers.json   학습 문항(예시 40문항). 한 줄에 문항 하나
   │  └─ valid_questions.json, valid_answers.json   검증 문항(예시 20문항)
   ├─ src/
   │  ├─ student_bot/__init__.py   하네스. 제출할 때 MODEL 한 줄만 고친다
   │  ├─ botkit/              라이브러리(명령, 문항 검사, 학습·병합·변환·등록, 평가, run 기록). 고치지 않는다
   │  └─ shared/              14주차 shared 패키지의 사본(채점기, 응답 계약, 참고 자료 문서 5개, 공개 20문항). 고치지 않는다
   ├─ tests/                  GPU·Ollama 없이 도는 시험
   ├─ runs/                   run 기록. prepare와 train이 만든다. 커밋하지 않고 보고서에 정리한다
   │  ├─ README.md            실험 표
   │  └─ run-NN/              README.md(모델 카드), result.json(전체 결과), data/(그때의 문항 사본)
   ├─ models/                 prepare가 받는 기본 모델. 커밋하지 않는다
   ├─ tools/llama.cpp/        prepare가 받는 GGUF 변환기. 커밋하지 않는다
   └─ outputs/                모델 이름마다 폴더 하나. 커밋하지 않는다
      ├─ wku-base/            학습 전 모델의 GGUF와 Modelfile
      └─ wku-run-NN/          run의 train.jsonl, adapter/, wku-run-NN.gguf, Modelfile
```

학습 문항은 `examples/data/`의 질문·정답 JSON이고, 학습 예시는 학습 문항을 하네스가 실제로 보낼 대화로 바꾸고 정답을 붙인 한 줄(`examples/outputs/wku-run-NN/train.jsonl`)이다. 검색 결과에 근거 문서가 없는 학습 문항은 학습 예시에서 빠지고 `check`와 `train`이 그 문항을 알린다. 검증 문항(`valid`)은 같은 폴더의 `valid_questions.json`·`valid_answers.json`이고, 공개 20문항(`public`)은 `examples/src/shared/data/`에 있는 14주차 공개 평가 문항의 사본이다. `train`은 run마다 두 세트를 함께 잰다. 둘 다 평가 문항이라 학습에 넣지 않는다.

하네스는 모델 앞뒤의 코드다. `examples/src/student_bot/__init__.py` 한 파일이 질문을 받아 검색 → 메시지 만들기 → 모델 호출 → 후처리 순서로 응답을 만든다. 기본 모델은 학습할 원본 `Qwen/Qwen2.5-0.5B-Instruct`이다. 학습 전 모델(`wku-base`)은 기본 모델을, run의 모델(`wku-run-01` 등)은 어댑터를 합친 모델을 GGUF로 바꿔 Ollama에 등록한 것이다. 학습 전 모델은 `uv run prepare`가 만들고 기준 기록 `run-00`으로 잰다.

`examples/src/shared/`는 14주차 `shared` 패키지의 사본이다. 채점기와 응답 계약, 참고 자료 문서 5개, 공개 20문항이 들어 있어 `examples/`만 복사한 곳에서도 14주차와 같은 채점기로 잰다. 14주차의 `uv run evaluate`(공개 평가)에 해당하는 일은 이 틀에서 `train`의 `[6/6]`과 `verify`가 하고, 14주차의 `uv run ex01`(대화)은 이 틀의 `uv run chat`이다.

## 과제와의 관계

- 챗봇 과제는 이 과제 틀로 하고, 학생은 학습 데이터와 학습 설정(`training.toml`)만 바꾼다. 과제 규칙의 정본은 14주차 [과제 안내](../../weeks/week14_chatbot_project/assignment_brief.md)와 [평가 명세](../../weeks/week14_chatbot_project/evaluation_spec.md)다.
- 최종 성능은 같은 형식의 비공개 문항을 같은 채점기로 잰다(14주차 과제 안내). 검증 문항과 공개 20문항의 점수는 그 전에 개선 여부를 가늠하는 개발용이다. 같은 문항과 같은 설정으로 다시 학습해도 결과가 조금 달라질 수 있으므로 작은 점수 차이를 개선으로 단정하지 않는다. 예시 문항으로 얻은 점수를 읽는 법은 [문항 작성 규칙](examples/data/README.md#예시-데이터를-읽을-때-알아-둘-점)에 있다.
- `runs/`의 기록이 보고서의 실험 과정과 공개 평가 결과가 된다. 기록은 저장소에 올리지 않고 학생이 정리해 보고서로 낸다. run마다 메모(바꾼 것), 학습 문항의 변화, 세트·범주별 점수, 실패한 문항의 응답, GGUF sha256과 하네스 sha256이 남는다. 14주차 [보고서 양식](../../weeks/week14_chatbot_project/report_template.md)의 'run별 실험' 표에는 `runs/README.md` 실험 표의 메모·학습 문항·valid·public과, 범주별 점수 표의 public 칸(fact·composite·unknown)을 옮긴다.
- 평가 문항(검증 문항, 공개 20문항, 비공개 문항)을 학습 문항에 넣지 않는다. 학습한 질문으로 다시 재면 외운 답의 점수가 나와, 처음 보는 질문에서 나아졌는지 알 수 없다. 검증 문항·공개 20문항과 같은 질문은 `check`가 오류로 알리고 `train`은 학습을 시작하지 않는다.
- 제출은 14주차 과제 안내를 따른다. 모델은 Hugging Face나 Ollama에 올려 교수자가 내려받게 하고, 과제 틀로 만든 자기 저장소는 GitHub URL과 commit ID로 낸다. 모델 카드는 run 기록의 `README.md`를 쓰고, 올린 모델은 `uv run verify`로 run 기록과 대조한다. 순서는 [제출 안내](examples/submission.md)에 있다. 모델은 과제 틀의 기본 모델로 정해져 있고, 마감은 강좌 공지를 따른다.
- 임베딩 RAG와 추론 버그 잡기는 이 특강에서 다루지 않는다. 사이트에서 내리고 보존한 [이전 특강](../chatbot_rag_finetune/README.md)에 예제가 있다.

## 시험

```powershell
cd open_source_ai/specials/chatbot_finetune/examples
uv run python -B -m unittest discover -s tests
```

첫 줄은 저장소 루트에서 `examples/`로 옮기는 명령이다. 시험은 GPU와 Ollama 없이 돌며 문항 검사, 학습 설정 읽기, 학습 예시 만들기, 실패 종류 나누기, run 번호와 기록 파일, 두 run 비교, 명령의 출력, 하네스의 요청 모양, `examples/src/shared/`가 14주차 원본과 같은지를 확인한다.

시험은 128개다. `tests/test_official_copy.py`의 두 시험과 `tests/test_harness.py`의 한 시험은 14주차 원본과 대조하므로, 14주차 폴더가 없는 곳(과제 틀로 만든 저장소)에서는 이 세 시험을 건너뛴다. `tests/test_data.py`의 `ShippedDataTests`는 `data/`의 문항을 읽어 검사를 통과하는지 보므로, 학생이 문항을 크게 바꾸면 실패할 수 있다. 일부 시험은 `training.toml`을 읽으므로 이 파일이 틀려도 실패한다. 학생의 문항과 설정은 `uv run check`로 확인한다.

## 실행 환경

기본 모델 `Qwen/Qwen2.5-0.5B-Instruct`는 Hugging Face revision `7ae557604adf67be50417f59c2c2f167def9a775`로 고정했다. GGUF 변환기는 7주차와 같은 llama.cpp commit `ccd360f060a0f17b87ee0d4c5d91ee84cfdff484`의 `convert_hf_to_gguf.py`다. 둘 다 `uv run prepare`가 받는다. Python은 3.12이고 torch·transformers·peft 버전은 `examples/uv.lock`에 고정되어 있다.

uv, Git(2.37 이상), Ollama를 설치해 둔다. `prepare`·`train`·`chat`·`verify`는 Ollama를 켠 채 실행하고, `check`·`compare`와 시험은 Ollama 없이 돈다. 기준은 NVIDIA GPU, VRAM 8GB다. 학습은 8GB에 맞춰 CUDA에서 bfloat16과 gradient checkpointing을 쓴다. GPU가 없으면 같은 명령이 CPU에서 느리게 돈다.

기준 PC는 Windows 11, Intel Core Ultra 9 285, RTX 5060 8GB다. 이 PC에서 2026-12-03(Ollama 0.40.17)과 2026-12-04(Ollama 0.40.21)에 `examples/uv.lock`의 torch 2.11.0+cu128, transformers 4.57.6, peft 0.18.1로 쟀고, 단계별 시간·GPU 메모리·파일 크기는 [기준 PC 실측](#기준-pc-실측)에 있다. 다른 GPU, 학습 문항을 크게 늘렸을 때, macOS, Ollama의 다른 버전은 확인하지 않았다. 다른 PC에서는 수업 전에 다시 잰다.

## 7주차와 다른 학습 값

학습과 병합은 7주차 `ex03`·`ex05`와 같은 순서다. 학생이 바꿀 수 있는 네 값은 과제 틀 루트의 `training.toml`에 있고([과제 틀 안내](examples/README.md#학습-설정)), 나머지 값은 `examples/src/botkit/training.py`에 있다. 7주차와 다른 값은 다음과 같다.

| 값 | 7주차 | 과제 틀 | 이유 |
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

batch 1, seed 42, 정답(assistant) 토큰만 loss에 쓰는 점, 한도를 넘는 학습 예시를 자르지 않고 멈추는 점은 7주차와 같다. GGUF 변환은 7주차와 같은 llama.cpp commit의 `convert_hf_to_gguf.py`를 과제 틀의 Python으로 실행한다. 등록에 쓰는 `Modelfile`은 `FROM ./<이름>.gguf`와 `PARAMETER temperature 0` 두 줄이다. 시스템 지시는 하네스가 요청마다 보내므로 `SYSTEM`은 넣지 않는다.

## 기준 PC 실측

Windows 11, Intel Core Ultra 9 285, RTX 5060 8GB에서 Python 3.12.13과 `examples/uv.lock`(torch 2.11.0+cu128, transformers 4.57.6, peft 0.18.1, accelerate 1.15.0)으로, 기본 학습 설정에서 잰 값이다. 다른 PC에서는 수업 전에 다시 잰다.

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

## 완료 기준

- 예시 데이터로 첫 run을 만들고 학습 전 기준과 비교했다.
- 학습 문항을 한 방향으로 수정한 뒤 새 run의 점수와 응답 변화를 설명했다.
- 다음 실험에서 바꿀 것과 모델 업로드·`verify`·저장소 제출의 순서를 설명할 수 있다.
- 평가 문항(검증 문항, 공개 20문항)을 학습 문항에 넣지 않았다.

자료: [강의 영상 (YouTube)](https://youtu.be/kLlR9KbAx4M) · [실습지](lab.md) · [과제 틀 안내](examples/README.md) · [평가 방법](examples/evaluation.md) · [제출 안내](examples/submission.md) · [문항 작성 규칙](examples/data/README.md) · [슬라이드](slides.md) · [영문 슬라이드](slides_en.md)
