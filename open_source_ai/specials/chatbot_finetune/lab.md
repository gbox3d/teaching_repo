# 특강 실습 — 기말 챗봇 파인튜닝

과제 틀 하나에서 첫 run을 만들고, 학습 문항을 고친 run과 비교한다. 명령은 `pyproject.toml`이 있는 과제 틀의 루트에서 실행한다. 수업에서 만든 기록으로 다음 실험을 이어 간다.

## 수업 전 준비

[설치와 준비](examples/README.md#설치와-준비)에 따라 다음 명령을 미리 끝낸다.

```powershell
uv sync --locked
uv run prepare
```

`prepare`는 기본 모델과 GGUF 변환기를 받고, 학습 전 모델 `wku-base`와 기준 기록 `runs/run-00/`을 만든다. 기준 장비는 NVIDIA GPU, VRAM 8GB다. 실행 환경과 실측 시간은 [특강 안내](README.md#기준-pc-실측)에서 확인한다.

이 실습에서 새로 만드는 run 번호는 `run-01`과 `run-02`로 설명한다. 이미 실험한 폴더라면 `uv run check`가 알려 주는 다음 번호를 사용한다.

## 1. 예시 데이터로 첫 run 만들기

```powershell
uv run check
uv run train "예시 문항 그대로"
```

`check`의 오류·경고, 학습 예시 수, 제외된 문항과 이유를 읽는다. 첫 학습 예시의 `[user]`에는 질문과 검색 문서가, `[assistant]`에는 배울 정답이 있다. 근거 문서가 검색되지 않은 문항은 학습 예시에서 빠진다.

`train`은 LoRA 학습 → 병합 → GGUF 변환 → Ollama 등록 → 평가와 기록을 차례로 실행한다. 학습 중에는 [하네스](examples/src/student_bot/__init__.py)의 `retrieve()`, `messages()`, `answer()`, `postprocess()`를 읽는다. 이 실습에서 수정하는 파일은 `data/train_questions.json`과 `data/train_answers.json`이다.

끝나면 `runs/README.md`의 실험 표를 열고 `uv run compare 0 1`로 학습 전후를 비교한다. 터미널에는 public 점수 요약이, `outputs/compare/run-00-run-01.md`에는 public 문항별 차이가 나온다. valid 점수는 실험 표에서 읽는다. `run-00`은 학습 전 기준이고 `run-01`은 제공된 문항으로 학습한 결과다.

## 2. 실패 원인 하나 고르기

`runs/run-01/README.md`에서 valid 실패 종류 표와 문항별 정답·응답을 읽는다. 잃은 점수가 큰 종류 하나와 문항 하나를 고른다. 그 문항의 근거는 [참고 문서](examples/src/shared/data/corpus.json)에서 직접 확인한다.

```powershell
uv run chat 1
```

고른 질문을 `나>`에 입력하고 모델의 답을 run 기록과 비교한다. `/bye`로 종료한다. 모든 문항을 맞혔다면 문항 하나에서 사실과 출처가 정답과 일치하는 이유를 설명한다.

다음 중 관찰한 원인에 맞는 변화 하나를 정한다.

| 관찰 | 학습 문항에서 바꿔 볼 것 |
|---|---|
| `check`가 근거 문서 누락으로 학습에서 제외했다 | 참고 문서의 낱말이 질문에 더 겹치도록 문장을 고친다 |
| 답변 형식을 지키지 못했다 | 올바른 JSON 정답을 배우는 문항을 보강한다 |
| 모르는 질문에 답을 지어냈다 | 근거가 없는 질문과 `abstain: true` 정답을 보강한다 |
| 사실이나 출처를 빠뜨렸다 | 해당 사실과 근거 문서를 짝지은 학습 문항을 보강한다 |

문항 형식은 [문항 작성 규칙](examples/data/README.md)을 따른다. 질문과 정답은 같은 `id`로 짝지으며, 검증 문항과 공개 평가 문항은 학습 데이터에 넣지 않는다.

## 3. 학습 문항을 바꾸고 다시 학습하기

바꿀 문항과 예상 효과를 정한 뒤 데이터를 수정한다. 한 run에서는 한 방향만 바꾼다.

```powershell
uv run check
uv run train "학습 문항 한 방향으로 수정"
```

실제로 실행할 때는 메모를 자신이 바꾼 내용과 이유로 적는다. `check`의 마지막 run 이후 변경 내역이 의도와 같은지 확인하고 오류를 고친 뒤 학습한다. 하네스는 그대로 두고, 학습 설정(`training.toml`)은 문항과 다른 run에서 바꾼다.

## 4. 두 run의 결과 비교하기

```powershell
uv run compare 1 2
```

`runs/README.md`의 실험 표와 두 run의 기록으로 다음을 확인한다.

- 데이터 변경 내역이 의도와 일치하는가.
- 겨냥한 실패 종류의 손실과 valid·public 점수가 어떻게 달라졌는가.
- 점수가 내린 문항의 질문·정답·실제 응답은 어떻게 다른가.

예상과 관찰을 대조해 다음에 고칠 문항을 정한다. 같은 데이터로 다시 학습해도 결과가 조금 달라지므로 작은 점수 차이는 반복 실험으로 확인한다. 점수 옆의 `*`는 평가 문항이 달라 직접 비교할 수 없다는 표시다.

## 5. 제출할 run 고르기

수업 뒤에는 같은 과정을 반복하고, 실험 기록을 근거로 제출할 run을 고른다. 모델과 모델 카드를 올리는 순서는 [제출 안내](examples/submission.md)를 따른다.

1. 모델 카드 `runs/run-NN/README.md`를 `outputs/wku-run-NN/`에 복사해 학습 문항을 모은 방법을 더하고, 선택한 `outputs/wku-run-NN/wku-run-NN.gguf`와 함께 Hugging Face나 Ollama에 올린다. `runs/`의 원본은 고치지 않는다.
2. 하네스의 `MODEL`을 교수자가 내려받을 이름으로 바꾼다.
3. `ollama pull`로 모델을 받은 뒤 `uv run verify`로 GGUF sha256과 점수를 run 기록에 대조한다.
4. 학습 문항과 하네스를 자기 GitHub 저장소에 올리고 저장소 URL과 commit ID를 제출한다. `runs/`는 올리지 않고 보고서에 정리해 낸다.

실습실 PC에서 시작했다면 `data/`와 `runs/`를 가져가 자기 저장소를 clone한 폴더에 넣는다. 그 PC에서 학습한 모델을 제출하려면 `outputs/wku-run-NN/`도 가져간다. 자세한 이동 절차는 [저장소 제출 안내](examples/submission.md#5-저장소를-github에-올리기)에 있다.

## 실습 완료 기준

- 첫 run과 데이터를 바꾼 run의 기록이 남아 있다.
- 바꾼 문항과 예상 효과를 실제 점수·응답 변화로 설명할 수 있다.
- 다음 실험에서 바꿀 것과 제출 전 확인 순서를 설명할 수 있다.
