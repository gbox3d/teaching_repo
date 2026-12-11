# 7주차 — 내 답변 예시로 배우는 LoRA

4·5주차에는 Ollama 모델과 대화했고, 6주차에는 신화 자료를 검색해 질문에 넣었다. 이번에는 신화 안내자의 답변 예시를 직접 수정해 작은 모델을 학습시킨다. 학습한 결과를 저장하고 다시 불러와 대화하는 것까지 이어 간다.

학습할 0.5B 모델은 세 줄로 답하라는 지시를 받아도 형식 없이 한두 문장으로 답했다(교재 검증 PC, 실습에서 직접 확인한다). 그래서 지시 대신 원하는 형식의 답변 예시를 보여 주며 학습시킨다. 각자 정한 항목 이름이 학습 뒤 답변에 나오는지로 학습 효과를 확인한다. 이번 실습은 짧은 학습으로 답변 형식이 어떻게 달라지는지 관찰하며, 사실의 정확성을 보장하지 않는다. 6주차 RAG로 자료를 넣을 때도 필요한 근거가 검색됐는지, 답변이 그 근거와 맞는지 확인해야 한다.

## 강의 영상 바로가기

더빙 없이 영어·중국어(간체)·한국어 자막과 배경음악으로 만든 강의 영상이다. 재생 설정(CC)에서 자막 언어를 바꿀 수 있다.

- [7주차 — 내 답변 예시로 배우는 LoRA 어댑터 학습 (YouTube)](https://youtu.be/A_41w2UCZcI)
- [전체 재생목록 — 오픈소스 AI 응용 (Open Source AI) 강의 (YouTube)](https://www.youtube.com/playlist?list=PLTTGRK2gBKCQ)

## 실행과 학습의 차이

| 지금까지 한 일 | 이번에 추가하는 일 |
|---|---|
| Ollama가 실행하는 모델에 질문을 보낸다 | Python에서 모델을 불러와 학습할 부분을 붙인다 |
| 프롬프트로 지시하거나 RAG로 자료를 넣는다 | 질문·답변 예시로 LoRA 어댑터를 학습한다 |
| 모델의 가중치는 바뀌지 않는다 | 학습한 어댑터를 저장하고 기본 모델과 함께 불러온다 |

Transformers는 모델과 토크나이저를 불러오고 실행하는 라이브러리다. PEFT는 기본 모델에 LoRA를 붙인다. `Trainer`는 학습 반복을 맡는다. 도구 이름을 먼저 외우지 않고, 기존 대화 예제에 학습 기능이 필요한 이유부터 확인한다. PyTorch 특강은 선수 과목이 아니다.

## 수업 흐름

각 교시는 설명·시연 20분, 직접 실습 30분, 휴식 10분이다.

| 교시 | 설명·시연 | 직접 실습 |
|---|---|---|
| 1교시 | 프롬프트·RAG·학습의 차이, Ollama와 Transformers의 역할 | `ex01` Ollama에서 형식 지시, `ex02` 작은 모델에 같은 지시 |
| 2교시 | 질문·답변 예시와 LoRA, 학습·저장 과정 | 데이터 24건의 항목 이름 바꾸기, `ex03`으로 학습·어댑터 저장 |
| 3교시 | 어댑터 다시 불러오기, 같은 조건 비교, 병합 모델 실행 | `ex04` 전후 대화 비교와 기록 작성. `ex05` 병합 → `ex06` Python 대화는 시연 또는 선택 실습, Ollama 가져오기는 별도 선택 |

## 학습 모델과 준비

첫 대화는 4·5주차의 `qwen3.5:2b`를 그대로 쓴다. 학습은 시간을 줄이기 위해 `Qwen/Qwen2.5-0.5B-Instruct`를 쓴다. 서로 다른 모델의 답변 차이를 학습 효과로 비교하지 않는다. 학습 전후 비교는 `ex04`에서 **같은 0.5B 모델의 어댑터를 끄고 켜며** 수행한다.

Python 3.12와 uv를 사용한다. 모델 다운로드와 `uv sync --locked`, `uv run prepare`는 수업 전에 마친다. GPU에서는 CUDA 또는 Apple Silicon의 MPS를 자동 선택하고, 둘 다 없으면 CPU를 쓴다. 실제 소요 시간은 기준 PC에서 먼저 확인한다. CPU가 느리면 `STEPS = 3`으로 저장·복원 경로를 확인하고, 강의자가 제공한 같은 모델의 어댑터로 비교를 이어 간다. 이 경우 직접 학습한 것과 배포본을 사용한 것을 기록에 구분한다.

병합 모델을 실행하려면 [예제 안내](examples/README.md#병합한-모델로-python에서-대화하기)에 따라 `uv run ex05` 다음에 `uv run ex06`을 실행한다. `ex06`은 모델·토크나이저가 저장된 `models/merged-run-001/`을 읽어 Python에서 대화한다. 기존 프로젝트에 새 명령을 반영한 뒤에는 `uv sync`를 다시 실행한다. 병합 모델 대화와 Ollama 가져오기는 필수 완료 조건이 아니다.

Ollama 선택 경로는 `ex05` 병합 → GGUF 변환 → 생성 파일 확인 → `ollama create` 등록 → `ollama run` 대화 순서다. 변환기는 [Ollama 연결 준비](examples/ollama_import.md)에 따라 수업 전에 준비한다. 이미 병합했다면 `ex05`를 다시 실행하지 않고 `models/merged-run-001/`을 이어 쓴다. 실제 변환 명령은 [실습지의 Ollama 선택 절](lab.md#선택--병합-모델을-ollama에서-실행)에 있다.

NVIDIA GPU로 학습하려면 CUDA를 지원하는 PyTorch 빌드를 설치해야 한다. [예제 TOML](examples/pyproject.toml)에는 CUDA 저장소와 `torch`의 출처 설정이 이미 들어 있다. [CUDA용 PyTorch 설치 설정](examples/README.md#cuda용-pytorch-설치-설정)에서 `cu128`·`explicit`·`marker`의 의미, 잠금 파일 갱신 순서, GPU 사용 확인 방법을 확인한다. [슬라이드의 수업 전 준비](slides.md#수업-전-준비--cuda용-pytorch)에서도 같은 내용을 다룬다. Ollama가 GPU를 쓰는 것만으로 Python의 CUDA 준비가 확인되지는 않는다.

## 자료

- [실습지](lab.md): 교시별 문제·시간·완료 조건
- [예제 안내](examples/README.md): 프로젝트 준비와 실행 명령
- [1교시](examples/period1/README.md) · [2교시](examples/period2/README.md) · [3교시](examples/period3/README.md): 읽을 소스와 실행 순서
- [따라하기](walkthrough.md): 실행 화면에서 확인할 내용과 오류 대응
- [슬라이드](slides.md) · [English slides](slides_en.md)
- [선택 심화](examples/advanced.md): rank·메모리·라벨 마스킹, 자료에 없는 질문의 거절과 RAG 병행 등 확장 방향

## 완료 기준과 누적 기록

- [ ] 프롬프트 변경, RAG, LoRA 중 무엇이 가중치를 바꾸는지 설명했다.
- [ ] 두 대화 예제에서 질문을 두 번 입력하고 `/bye`로 종료했다. 같은 형식 지시에 2B와 0.5B가 어떻게 답했는지 적었다.
- [ ] 학습 데이터 24건의 `기억할 점:`을 내가 정한 항목 이름으로 바꾸고 고른 이유를 적었다.
- [ ] `ex03`으로 어댑터를 저장하고, 새로 실행한 `ex04`에서 불러왔다.
- [ ] 같은 질문의 학습 전후 답변을 비교했다. 형식(새 항목 이름)과 사실의 정확성을 따로 판단했다.
- [ ] `experiments/run-001.md`에 데이터 변경, 실제 설정, loss 관찰, 전후 답변, 한계를 적었다.

loss 감소나 특정 답변 출현을 통과 조건으로 삼지 않는다. 짧은 학습에서 변화가 없거나 답변이 나빠져도 실제 관찰을 설명하면 된다. 이번 주 별도 제출은 없으며, 기록은 이후 평가·앱 실습에 이어 쓴다. 가중치와 가상환경은 개인 Git 저장소에 올리지 않는다.

## 참고 자료

- [학습 모델 카드](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct)
- [PEFT의 LoRA 학습·저장·불러오기](https://huggingface.co/docs/peft/quicktour)
- [Transformers의 채팅 입력](https://huggingface.co/docs/transformers/chat_templating)
- [Ollama 모델 가져오기](https://docs.ollama.com/import)
