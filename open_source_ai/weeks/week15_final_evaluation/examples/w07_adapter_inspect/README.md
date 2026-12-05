[문제은행 목록](../README.md) · [15주차 안내](../../README.md)

# w07_adapter_inspect — 어댑터 파일에서 r·scale·원소 수 읽기

출처: [7주차 실습](../../../week07_peft_lora/lab.md#2교시-실습--내-답변-예시로-lora-학습) · 권장 8분 · 영역 B 로컬 LLM·LangChain·RAG·LoRA

7주차 2교시에 저장한 LoRA 어댑터(`adapter_config.json`과 `adapter_model.safetensors`)를 torch 없이 읽어 본다. 연습용 어댑터는 명세 파일대로 이 폴더 안에서 만든다. 파일 헤더에서 텐서 수·원소 수를 세고, `lora_A` 텐서에서 r을 읽어 값 표의 식으로 scale을 계산한다. 7주차 심화 안내의 LoRA 식에서 BA 앞에 곱하는 수가 scale이고, 이 문제에서 쓸 식은 값 표에 있다.

## 시작 파일

| 파일 | 지금 상태 |
|---|---|
| `data/adapter_spec.json` | 어댑터 명세(r, alpha, rsLoRA 여부, 대상 모듈, 대상 층, 모듈별 입력·출력 크기)다. 고치지 않는다 |
| `src/w07_inspect/make_adapter.py` | 명세대로 `given_adapter/`에 `adapter_config.json`과 `adapter_model.safetensors`(텐서마다 F32, 값은 모두 0)를 만든다. `uv run make-adapter`가 이 파일을 실행한다. 고치지 않는다 |
| `src/w07_inspect/__init__.py` | `read_header(path)`(파일 앞 8바이트의 길이만큼 JSON 헤더를 읽어 dict로 돌려준다), `load_config(folder)`, `main()`(결과 출력)은 완성본이다. `summarize(header, config)`는 비어 있다(`NotImplementedError`) |

헤더의 키는 텐서 이름(예: `base_model.model.model.layers.0.self_attn.q_proj.lora_A.weight`)이고 값은 `dtype`·`shape`·`data_offsets`가 든 dict다. 텐서가 아닌 `__metadata__` 항목이 하나 함께 들어 있다. `given_adapter/`는 commit하지 않는다.

## 할 일

`src/w07_inspect/__init__.py`의 `summarize(header, config)`만 채운다. 돌려주는 dict의 다섯 키는 함수 설명(docstring)에 있다.

1. 헤더에서 `__metadata__` 항목을 빼고 남은 텐서만 센다. `"tensors"`는 텐서 수, `"elements"`는 모든 텐서의 원소 수 합이다. 텐서 하나의 원소 수는 `shape`의 수를 모두 곱한 값이다.
2. `"groups"`에는 값 표의 묶는 단위마다 원소 수 합을 넣는다. 모듈 이름은 텐서 이름에서 `lora_A`·`lora_B` 바로 앞 마디(예: `q_proj`)이고, 층 번호는 `layers.` 바로 뒤의 정수(예: `0`)다. 키는 모듈 이름이면 글자, 층 번호면 정수로 둔다.
3. `"r"`은 `lora_A` 텐서의 첫 차원에서 읽는다. 모든 `lora_A` 텐서의 첫 차원이 설정(`config`)의 `r`과 같아야 하고, 다르면 `ValueError`를 낸다.
4. `"scale"`은 설정의 `lora_alpha`와 3에서 읽은 r로 값 표의 scale 식을 계산한 실수다.
5. 이 폴더에서 `uv run make-adapter`, `uv run exam`을 차례로 실행하고, `uv run exam`의 터미널 출력을 그대로 `evidence/run.txt`에 붙여 넣는다.

## 확인할 것

- [ ] `uv run make-adapter` 뒤 `uv run exam`이 오류 없이 끝나고 `텐서 수: 96`, `원소 수: 540672` 줄이 나온다.
- [ ] `r: 8`, `scale: 2.0` 줄이 나온다.
- [ ] `묶음` 줄이 값 표의 묶는 단위(모듈 이름)마다 한 줄씩 있고, `묶음 q_proj: 344064`, `묶음 v_proj: 196608` 두 줄이다.
- [ ] 모양이 다른 어댑터 헤더(모듈 둘, r 3, 층마다 붙은 모듈 수가 다름)와 그 설정을 넣어도 `summarize`가 텐서 수·원소 수·묶음별 원소 수·r·scale을 맞게 돌려준다.
- [ ] 설정의 `r`이 `lora_A` 텐서의 첫 차원과 다르면 `summarize`가 `ValueError`를 낸다.
- [ ] `evidence/run.txt`에 `uv run exam` 출력이 있고, 1~3번의 줄과 값이 같다.

## 힌트

- `given_adapter/에 어댑터가 없습니다`가 나오면 `uv run make-adapter`를 먼저 실행한다.
- `KeyError: 'shape'`가 나면 `__metadata__` 항목을 텐서처럼 다룬 것이다.

## 이 문제의 값

| 값 | 이 문제에서 |
|---|---|
| r·alpha | `8·16` |
| 대상 모듈 | `q_proj` · `v_proj` |
| 대상 층 | 0~23(24개 층 모두) |
| scale 식 | alpha ÷ r |
| 묶는 단위 | 모듈 이름 |

시험에서는 같은 문제를 이 표의 값만 바꿔서 낸다. 표에는 숫자·이름과 함께 경계·순서·계산식 같은 규칙 칸이 있고 이 칸도 바뀐다. 문장 구조·할 일·확인하는 방법은 그대로다.

## 받기와 실행

- 교재 저장소를 `git pull`로 최신본으로 받은 뒤 이 폴더를 통째로(이 `README.md` 포함) 자기 연습 저장소에 복사한다(예: `osa-week15/practice/w07_adapter_inspect/`).
- 복사한 폴더 안에서 환경을 만들고 실행한다. 명령: `uv sync --locked` 다음 `uv run make-adapter; uv run exam`
- `NOTES.md`의 세 칸(바꾼 곳, 확인한 방법과 결과, 못 끝냈다면 증상·관찰·시도)을 채운다. 시험에서도 슬롯마다 같은 칸을 쓴다.
- 해답은 공개하지 않는다. 위 "확인할 것"이 모두 맞으면 된 것이다.
