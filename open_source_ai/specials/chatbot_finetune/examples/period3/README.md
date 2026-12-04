# 특강 3교시: 다시 학습하고 공개 문항으로 기록하기

실행 위치는 이 폴더가 아니라 `examples/` 루트다. 1·2교시에 등록한 모델(`wku-lora-01`, `wku-lora-02`)과 더한 학습 문항, 기록표를 그대로 이어 쓴다.

읽을 파일은 [student_bot](../src/student_bot/__init__.py), [ex03_evaluate](../src/ex03_evaluate/__init__.py), [ex04_quantize](../src/ex04_quantize/__init__.py)다. 이 교시의 명령은 세 번째 모델을 만들고, 지금까지의 모델을 14주차 공개 20문항으로 한 번에 재서 '비교 표'와 '기록할 값'을 낸다.

## 목표

- 2교시 결과를 보고 학습 문항을 더하거나 고쳐 세 번째 모델(`wku-lora-03`)을 학습한다.
- `QUESTION_SET = "public"`으로 지금까지의 모델을 14주차 공개 20문항에서 한 번에 잰다.
- 공개 문항 '비교 표'를 기록표에 옮기고 '기록할 값'의 GGUF sha256과 하네스 sha256을 남긴다.

## 준비

2교시에 `wku-lora-02`를 등록하고 세 모델의 '비교 표'를 적어 둔 상태에서 시작한다. Ollama를 켜고 `examples/`에서 `ollama list`를 실행해 `wku-base`, `wku-lora-01`, `wku-lora-02`가 있는지 확인한다.

2교시에 `wku-lora-02`를 등록하지 못했으면 이 교시에 만드는 모델의 이름을 `wku-lora-02`로 쓰고, `COMPARE_WITH`에는 `ollama list`에 있는 이름만 넣는다.

이 교시에 고치는 상수는 셋이다. `QUANTIZATION`은 고치지 않고, 선택 명령 `ex04`를 실행할 때 읽는다.

| 상수 | 기본값 | 역할 |
|---|---|---|
| `student_bot`의 `MODEL` | `"wku-lora-01"` | 지금 만들고 쓰는 모델의 이름. 2교시에 `"wku-lora-02"`로 바꿔 둔 값을 `ex02`를 실행하기 전에 `"wku-lora-03"`으로 바꾼다 |
| `ex03`의 `COMPARE_WITH` | `["wku-base"]` | 내 모델과 함께 잴 Ollama 모델. `["wku-base", "wku-lora-01", "wku-lora-02"]`로 둔다. 등록되지 않은 이름이 있으면 `ex03`이 시작하지 않는다 |
| `ex03`의 `QUESTION_SET` | `"valid"` | 잴 문항 세트. `"public"`으로 바꾸면 14주차 공개 20문항으로 잰다 |
| `ex04`의 `QUANTIZATION` | `"q8_0"` | `ex04`가 만들 GGUF의 형식. 등록 이름 끝의 `-q80`이 이 값에서 나온다 |

## 실행

```powershell
uv run ex01
uv run ex02
uv run ex03
uv run ex04  # 선택
```

`ex01`은 문항을 고칠 때마다 실행한다. `ex02`는 `MODEL`을 `"wku-lora-03"`으로 바꾼 뒤에, `ex03`은 `QUESTION_SET`과 `COMPARE_WITH`를 위 표처럼 고친 뒤에 실행한다. 문항을 고칠 때는 2교시 `ex03`의 '실패 종류 표'와 함께 `ex01`의 `[train] n문항 (fact n, composite n, unknown n) · 오류 0건, 경고 0건` 줄과 '학습 문항이 묻는 사실 수(근거 문서별)'를 본다. 범주가 한쪽으로 쏠렸는지, 문항이 적은 문서가 있는지가 여기서 보인다. 멈추면 화면에 나온 문구를 [막히는 곳](../README.md#막히는-곳)의 표에서 찾는다.

`QUESTION_SET`이 `"public"`이면 `ex03`은 `data/`의 검증 문항 대신 14주차 공개 20문항(`src/shared/data/`의 사본)으로 잰다. `COMPARE_WITH`에 적은 순서대로 재고 하네스의 `MODEL`을 마지막에 잰 뒤 '비교 표'와 '기록할 값'을 낸다. 한 번의 실행으로 재야 모든 모델을 같은 하네스와 같은 문항으로 잰 표가 나온다.

```text
비교 표 (public 20문항, 100점 만점)
| 모델 | 전체 | fact | composite | unknown | 형식 오류 문항 |
|---|---:|---:|---:|---:|---:|
| wku-base | n | n | n | n | n |
…

기록할 값
- 실행 시각: …
- 문항 세트: public
- 하네스: src/student_bot/__init__.py (sha256 …)
- wku-base: 전체 평균 n, Ollama ID …
…
- Ollama 버전: …
```

위는 출력 형식이다. '비교 표'는 모델마다 한 줄이고, '전체'와 범주별(`fact`, `composite`, `unknown`) 평균은 14주차 [보고서 양식](../../../../weeks/week14_chatbot_project/report_template.md#3-기준-구현과-개선-실험)의 실험 표 칸(공개 성능, fact, composite, unknown)에 그대로 옮길 수 있다. 예시 학습 문항은 공개 문항이 묻는 사실도 다른 문장으로 묻는다. 그래서 공개 문항 점수는 '학습한 사실을 처음 보는 문장으로 물었을 때'의 점수로 읽는다([예시 데이터를 읽을 때 알아 둘 점](../data/README.md#예시-데이터를-읽을-때-알아-둘-점)). 같은 문항과 같은 설정으로 다시 학습해도 결과가 조금 달라질 수 있으므로 작은 점수 차이를 개선으로 단정하지 않는다.

'비교 표'는 기록표에 옮기고 sha256 두 가지를 함께 남긴다. GGUF sha256은 `ex02`의 '기록할 값'에 있는 `- GGUF sha256: …` 줄이고, 하네스 sha256은 `ex02`와 `ex03`의 '기록할 값'에 있는 `- 하네스: src/student_bot/__init__.py (sha256 …)` 줄이다. 하네스 sha256은 하네스 파일 내용의 sha256 앞 12자리여서 `MODEL` 줄이나 `postprocess()`를 고치면 값이 달라진다. `ex02`는 끝날 때의 하네스 파일로 이 값을 내므로 학습이 도는 동안에는 하네스 파일을 고치지 않는다. 모델과 하네스는 한 쌍이므로 어느 모델을 어느 하네스로 학습하고 쟀는지 두 값을 함께 적는다.

하네스의 `postprocess()`만 고쳤다면 다시 학습하지 않고 `uv run ex03`만 다시 실행한다(선택). 학습 예시는 하네스의 `retrieve`와 `messages`로 만들므로, `TOP_K`나 `SYSTEM_PROMPT`를 바꾸면 모델이 받는 입력이 달라져 새 이름으로 다시 학습해야 한다([하네스와 모델](../README.md#하네스와-모델)).

`uv run ex04`는 다시 학습하지 않고 저장해 둔 어댑터(`outputs/wku-lora-03/adapter`)로 q8_0 GGUF를 하나 더 만들어 `wku-lora-03-q80`으로 등록한다(선택). `[3/5] 병합`부터 `[5/5] Ollama 등록: wku-lora-03-q80`까지 나오고 `다음: ex03의 COMPARE_WITH에 "wku-lora-03-q80" 추가 → uv run ex03.`로 끝난다. q8_0은 f16과 답이 달라지는 문항이 있을 수 있으므로 `COMPARE_WITH`에 그 이름을 더해 같은 문항으로 다시 잰다.

쓰지 않는 모델은 '기록할 값'을 옮긴 뒤 `ollama rm <이름>`으로 지우고 `outputs/<이름>` 폴더를 지운다(PowerShell에서는 `Remove-Item -Recurse -Force outputs/<이름>`). 학습 전 모델 `wku-base`는 남긴다. `ex02`는 디스크 여유가 4GB보다 적으면 시작하지 않는다. 이름 하나가 차지하는 크기는 [문항과 생성물](../README.md#문항과-생성물)에 있다.

## 30분 실습 흐름

1. 2교시의 '비교 표'와 `wku-lora-02`의 '실패 종류 표'를 보고 학습 문항을 더하거나 고친다.
2. `uv run ex01`에서 오류·경고·제외가 0건인지 확인한다.
3. `student_bot`의 `MODEL`을 `"wku-lora-03"`으로 바꾸고 `uv run ex02`를 실행한다. 도는 동안 `ex03`의 두 상수를 고쳐 둔다.
4. `QUESTION_SET = "public"`과 지금까지의 모델을 모두 넣은 `COMPARE_WITH`로 `uv run ex03`을 실행한다.
5. '비교 표'를 기록표에 옮기고 `ex02`·`ex03`의 '기록할 값'을 남긴다.
6. `postprocess()`를 고쳐 `uv run ex03`만 다시 실행하거나, `uv run ex04`로 만든 모델을 `COMPARE_WITH`에 더해 다시 잰다(선택).
7. 기록표를 마무리하고 쓰지 않는 모델을 정리한다.

번호는 [3교시 실습](../../lab.md#3교시--다시-학습하고-공개-문항으로-기록하기)의 활동 번호와 같고, 시간 배분과 예상·관찰 표는 그곳에 있다. 수업 뒤에도 같은 한 바퀴(문항 고치기 → `ex01` → `MODEL` 새 이름 → `ex02` → `ex03`)를 되풀이한다. 평가 문항(검증 문항, 공개 20문항)에서 틀린 질문을 학습 문항에 옮기지 않고, 더할 문항은 [문항 작성 규칙](../data/README.md#지킬-규칙)을 따라 새 문장으로 쓴다. 과제 규칙의 정본은 14주차 [과제 안내](../../../../weeks/week14_chatbot_project/assignment_brief.md)다. 모델은 Hugging Face나 Ollama에, 하네스는 GitHub에 올려 제출하며 순서는 [제출 준비](../README.md#제출-준비)에 있다.
