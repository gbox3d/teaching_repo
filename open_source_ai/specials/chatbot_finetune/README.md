# 특강: 기말 챗봇 파인튜닝(데이터로 점수 올리기)

14주차 원광대학교 소개 챗봇을 파인튜닝으로 개선하려는 학생이 학습 문항을 늘리고 다듬어 점수를 올리는 특강이다. 7주차 LoRA와 14주차 채점기를 배운 뒤에 듣는다. 과제 규칙은 14주차에 있고 이 특강은 그 규칙을 바꾸지 않는다. 학생은 `examples/data/`의 학습 문항을 고치고, 다시 학습할 때마다 하네스 [student_bot](examples/src/student_bot/__init__.py)의 `MODEL` 한 줄을 새 이름으로 바꾼다. 하네스의 프롬프트·검색·후처리와 양자화는 선택이다. LoRA 학습, 병합, GGUF 변환, Ollama 등록, 채점은 키트(`examples/`의 uv 프로젝트)의 라이브러리 `botkit`이 맡고, 채점에는 14주차 채점기를 그대로 쓴다.

## 목표

- 예시 문항을 고치지 않고 문항 점검(`ex01`), 학습·등록(`ex02`), 평가(`ex03`)를 한 번 돌려 기준이 되는 첫 모델을 만들고, 실패 종류 표에서 잃은 점수가 가장 큰 종류를 찾는다.
- 실패 종류 하나를 겨냥한 학습 문항을 더하고 새 이름으로 다시 학습해, 같은 하네스와 같은 검증 문항으로 이전 모델과 견준다.
- 문항을 더 고쳐 다시 학습하고, 지금까지 만든 모델을 공개 20문항으로 함께 재서 `ex03`의 비교 표와 '기록할 값'을 남긴다.

## 세 교시 흐름

| 교시 | 주제 | 예제 | 안내 |
|---|---|---|---|
| 1 | 키트 한 바퀴: 점검·학습·평가 | `ex01` 문항 점검, `ex02` 학습·등록, `ex03` 평가, `chat` 대화 | [1교시](examples/period1/README.md) |
| 2 | 실패 종류에서 학습 문항 더하기 | 학습 문항을 더한 뒤 `ex01` → `ex02` → `ex03` | [2교시](examples/period2/README.md) |
| 3 | 다시 학습하고 공개 문항으로 기록하기 | `ex01` → `ex02` → `ex03`(`QUESTION_SET = "public"`), `ex04` 양자화(선택) | [3교시](examples/period3/README.md) |

교시마다 설명 20분, 실습 30분, 휴식 10분이다. 30분 실습은 [실습지](lab.md)에, 수업 전 준비(`uv sync --locked`와 `uv run prepare`)는 [예제 안내](examples/README.md#설치와-수업-전-준비)에 있다. 의존성과 모델은 수업 전에 받아 두고 수업 중에는 내려받지 않는다.

세 교시는 같은 한 바퀴를 한 번씩 돈다. 한 바퀴는 문항 고치기 → `ex01` → `MODEL`을 새 이름으로 바꾸기 → `ex02` → `ex03` → 실패 종류 표에서 다음에 더할 문항 정하기다. 실패 종류 표는 `ex03`이 모델마다 잃은 점수를 일곱 종류로 나눠 보여 주는 표다. 1교시는 문항과 이름(`wku-lora-01`)을 그대로 두고 돌아 기준을 만들고, 2교시부터는 `wku-lora-02`처럼 끝 번호를 올린다. 이전 모델이 남으므로 `ex03`의 `COMPARE_WITH`에 그 이름을 더해 함께 재고, 이미 등록된 이름으로는 `ex02`가 시작하지 않는다.

바꿀 값은 파일 맨 위의 상수다. 값을 고치고 같은 명령을 다시 실행하며 명령행 옵션과 `.env`는 쓰지 않는다. 명령과 상수는 [예제 안내](examples/README.md#명령과-상수)에, 오류 문구별로 볼 곳은 같은 문서의 [막히는 곳](examples/README.md#막히는-곳)에 있다.

## 폴더 구성

```text
chatbot_finetune/
├─ README.md, lab.md, slides.md, slides_en.md
└─ examples/                  uv 프로젝트 하나. 이 폴더만 복사해도 실행된다
   ├─ pyproject.toml, uv.lock, .python-version, .gitignore
   ├─ README.md               예제 안내. 설치와 수업 전 준비, 명령과 상수, 기준 PC 실측, 막히는 곳
   ├─ submission.md           제출 안내. 모델 올리기(Hugging Face·Ollama), 모델 카드, 하네스를 GitHub에 올리기
   ├─ model_card_template.md  모델 카드 양식
   ├─ period1/ ~ period3/     교시별 안내
   ├─ data/                   학생이 고치는 문항
   │  ├─ README.md            문항 형식과 작성 규칙
   │  ├─ train_questions.json, train_answers.json   학습 문항(예시 40문항). 한 줄에 문항 하나
   │  └─ valid_questions.json, valid_answers.json   검증 문항(예시 20문항)
   ├─ src/
   │  ├─ student_bot/__init__.py   하네스. MODEL 한 줄은 다시 학습할 때마다, 나머지는 선택 확장에서 고친다
   │  ├─ botkit/              라이브러리(문항 검사, 학습·병합·변환·등록, 모델 비교). 고치지 않는다
   │  ├─ shared/              14주차 shared 패키지의 사본(채점기, 응답 계약, 참고 자료 문서 5개, 공개 20문항). 고치지 않는다
   │  └─ ex01_data/, ex02_train/, ex03_evaluate/, ex04_quantize/   예제 명령
   ├─ tests/                  GPU·Ollama 없이 도는 시험
   ├─ models/                 prepare가 받는 기본 모델. 커밋하지 않는다
   ├─ tools/llama.cpp/        prepare가 받는 GGUF 변환기. 커밋하지 않는다
   └─ outputs/                이름마다 폴더 하나. 커밋하지 않는다
      ├─ wku-base/            학습 전 모델의 GGUF와 Modelfile
      └─ <이름>/              학습한 모델의 train.jsonl, adapter/, <이름>.gguf, Modelfile
```

학습 문항은 `examples/data/`의 질문·정답 JSON(`train_questions.json`, `train_answers.json`)이고, 학습 예시는 학습 문항을 하네스가 실제로 보낼 대화로 바꾸고 정답을 붙인 한 줄(`examples/outputs/<이름>/train.jsonl`)이다. 검색 결과에 근거 문서가 없는 학습 문항은 학습 예시에서 빠지고 `ex01`이 그 문항을 알린다. 검증 문항(`valid`)은 `ex03`이 기본값으로 재는 같은 폴더의 `valid_questions.json`·`valid_answers.json`이고, 공개 20문항(`public`)은 `examples/src/shared/data/`에 있는 14주차 공개 평가 문항의 사본이다. 둘 다 평가 문항이라 학습에 넣지 않는다.

하네스는 모델 앞뒤의 코드다. `examples/src/student_bot/__init__.py` 한 파일이 질문을 받아 검색 → 메시지 만들기 → 모델 호출 → 후처리 순서로 응답을 만든다. 기본 모델은 학습할 원본 `Qwen/Qwen2.5-0.5B-Instruct`이고, 학습 전 모델(`wku-base`)은 기본 모델을, 학습한 모델(`wku-lora-01` 등)은 어댑터를 합친 모델을 GGUF로 바꿔 Ollama에 등록한 것이다. 학습 전 모델은 `uv run prepare`가 만들고, 학습한 모델과 견주는 기준으로 쓴다.

`examples/src/shared/`는 14주차 `shared` 패키지의 사본이다. 채점기와 응답 계약, 참고 자료 문서 5개, 공개 20문항이 들어 있어 `examples/`만 복사한 곳에서도 14주차와 같은 채점기로 잰다. 명령 이름 `ex01`~`ex03`은 14주차와 같지만 하는 일이 다르다. 14주차의 `uv run ex02`·`uv run evaluate`(공개 평가)는 이 키트에서 `QUESTION_SET = "public"`으로 둔 `uv run ex03`이고, 14주차의 `uv run ex01`(대화)은 이 키트의 `uv run chat`이다. 이 키트의 `ex01`(문항 점검)과 `ex02`(학습·등록)는 14주차와 이름만 같다.

## 과제와의 관계

- 과제 규칙의 정본은 14주차 [과제 안내](../../weeks/week14_chatbot_project/assignment_brief.md)와 [평가 명세](../../weeks/week14_chatbot_project/evaluation_spec.md)다. 이 특강과 키트는 그 규칙을 바꾸지 않는다.
- 파인튜닝은 과제가 허용하는 방법 가운데 하나이고 필수 조건이 아니다. 방법은 학생이 고르며, 키트를 쓰지 않은 제출물도 14주차 규격으로 평가한다.
- 최종 성능은 같은 형식의 비공개 문항을 같은 채점기로 잰다(14주차 과제 안내). 검증 문항과 공개 20문항의 점수는 그 전에 개선 여부를 가늠하는 개발용이다. 같은 문항과 같은 설정으로 다시 학습해도 결과가 조금 달라질 수 있으므로 작은 점수 차이를 개선으로 단정하지 않는다. 예시 문항으로 얻은 점수를 읽는 법은 [문항 작성 규칙](examples/data/README.md#예시-데이터를-읽을-때-알아-둘-점)에 있다.
- 키트가 남기는 것은 세 곳에 있다. 하네스는 `examples/src/student_bot/__init__.py` 파일 하나다. 학습한 모델은 이름마다 `examples/outputs/<이름>/`에 GGUF 파일(`<이름>.gguf`), `Modelfile`, 어댑터(`adapter/`), 학습 예시(`train.jsonl`)로 남는다. 학습 문항과 검증 문항은 `examples/data/`에 있다.
- 어느 모델을 어느 하네스로 쟀는지는 `ex02`와 `ex03`이 끝에 출력하는 '기록할 값'에서 옮겨 적는다. 기본 모델 ID와 revision, GGUF sha256, 하네스 sha256, Ollama ID, Ollama 버전이 나온다. 공개 20문항으로 잰 `ex03`의 비교 표는 14주차 [보고서 양식](../../weeks/week14_chatbot_project/report_template.md)의 실험 표와 같은 순서(전체, fact, composite, unknown)로 평균을 보여 준다.
- 평가 문항(검증 문항, 공개 20문항, 비공개 문항)을 학습 문항에 넣지 않는다. 학습한 질문으로 다시 재면 외운 답의 점수가 나와, 처음 보는 질문에서 나아졌는지 알 수 없다. 검증 문항·공개 20문항과 같은 질문은 `ex01`이 오류로 알리고 `ex02`는 학습을 시작하지 않는다.
- 제출은 14주차 과제 안내를 따른다. 모델은 Hugging Face나 Ollama에 올려 교수자가 내려받게 하고, 하네스는 GitHub 저장소와 commit ID로 낸다. 올리고 확인하는 순서는 [예제 안내의 제출 준비](examples/README.md#제출-준비)에 있다. 마감과 허용 모델 크기는 강좌 공지를 따른다.
- 임베딩 RAG와 추론 버그 잡기는 이 특강에서 다루지 않는다. 사이트에서 내리고 보존한 [이전 특강](../chatbot_rag_finetune/README.md)에 예제가 있다.

## 시험

```powershell
cd open_source_ai/specials/chatbot_finetune/examples
uv run python -B -m unittest discover -s tests
```

첫 줄은 저장소 루트에서 `examples/`로 옮기는 명령이다. 시험은 GPU와 Ollama 없이 돌며 문항 검사, 학습 예시 만들기, 실패 종류 나누기, 하네스의 요청 모양, `examples/src/shared/`가 14주차 원본과 같은지를 확인한다. 시험 수와 건너뛰는 시험은 [예제 안내](examples/README.md#시험)에 있다. `examples/data/`의 문항을 고친 뒤에는 `uv run ex01`을 먼저 실행해 오류와 경고를 0건으로 맞춘다. 시험도 그 문항이 오류와 경고 없이 검사를 통과하는지 본다.

## 실행 환경

기본 모델 `Qwen/Qwen2.5-0.5B-Instruct`는 Hugging Face revision `7ae557604adf67be50417f59c2c2f167def9a775`로 고정했다. GGUF 변환기는 7주차와 같은 llama.cpp commit `ccd360f060a0f17b87ee0d4c5d91ee84cfdff484`의 `convert_hf_to_gguf.py`다. 둘 다 `uv run prepare`가 받는다. Python은 3.12이고 torch·transformers·peft 버전은 `examples/uv.lock`에 고정되어 있다.

uv, Git(2.37 이상), Ollama를 설치해 둔다. `prepare`·`ex02`·`ex03`·`ex04`·`chat`은 Ollama를 켠 채 실행하고, `ex01`과 시험은 Ollama 없이 돈다. 기준은 NVIDIA GPU, VRAM 8GB다. 학습은 8GB에 맞춰 CUDA에서 bfloat16과 gradient checkpointing을 쓴다. GPU가 없으면 같은 명령이 CPU에서 느리게 돈다.

기준 PC는 Windows 11, Intel Core Ultra 9 285, RTX 5060 8GB다. 이 PC에서 Ollama 0.40.17과 `examples/uv.lock`의 torch 2.11.0+cu128, transformers 4.57.6, peft 0.18.1로 2026-12-03에 쟀고, 단계별 시간·GPU 메모리·파일 크기는 [예제 안내](examples/README.md#기준-pc-실측)에 있다. 다른 GPU, 학습 문항을 크게 늘렸을 때, macOS, Ollama의 다른 버전은 확인하지 않았다. 다른 PC에서는 수업 전에 다시 잰다.

## 완료 기준

- 1교시에 예시 문항으로 학습한 첫 모델(`wku-lora-01`)의 `ex02`·`ex03` '기록할 값'을 남기고, 잃은 점수가 가장 큰 실패 종류를 기록표에 적었다.
- 2교시에 더한 학습 문항과 더한 이유, 이전 모델과 새 모델을 같은 검증 문항으로 잰 비교 표를 남겼다.
- 3교시에 지금까지 만든 모델을 공개 20문항으로 잰 비교 표와 GGUF sha256, 하네스 sha256을 옮겨 적었다.
- 평가 문항(검증 문항, 공개 20문항)을 학습 문항에 넣지 않았다.

자료: [실습지](lab.md) · [예제 안내](examples/README.md) · [문항 작성 규칙](examples/data/README.md) · [슬라이드](slides.md) · [영문 슬라이드](slides_en.md)
